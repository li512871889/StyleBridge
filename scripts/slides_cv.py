"""StyleBridge on your own slides: cross-validation with one label per slide (the setting of the gastric experiments).

    python scripts/slides_cv.py --manifest slides.csv --features feats/ --num-classes 3 --out runs/slides

manifest columns
    slide_id    features are read from <features>/<slide_id>.pt, a tensor (fields, dim)
    label       written label, 0 ... K-1
    annotator   who wrote the label (any string)
    fold        cross-validation fold; keep all slides of a case in one fold
    case        case identifier, used to group the inner folds of filter-and-retrain
    batch       optional: scan batch. With --normal-class, the fields of each batch are shifted so that the mean of the
                fields recognised as that class matches the training slides (the preprocessing step of the paper)

--eval-classes restricts training, testing and the output to some classes of a larger label set and renormalises the
probabilities. The gastric experiments use --num-classes 5 --eval-classes 0 2 4 --normal-class 0.
"""
import argparse
import os
import pickle
import sys

import numpy as np
import pandas as pd
import torch
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import GroupKFold

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from stylebridge import compatibility_weights, incompatibility, style_tables  # noqa: E402
from stylebridge.bags import (ABMIL, JointConfusion, TransformerMIL, cross_entropy, predict_bags,  # noqa: E402
                              through_joint, through_tables, train_bags)


def standardise(X, tr, dev):
    f = torch.cat([X[i] for i in tr])
    mu, sd = f.mean(0), f.std(0) + 1e-6
    return {i: ((x - mu) / sd).to(dev) for i, x in X.items()}


def shift_batches(X, tr, batch, normal, min_fields=20):
    """translate the fields of every scan batch so that the mean of its normal fields matches that of the training slides"""
    def mean(ids):
        f = [X[i][normal[i]] for i in ids if normal[i].any()]
        return (torch.cat(f).mean(0), sum(map(len, f))) if f else (None, 0)
    ref, _ = mean(tr)
    out = {}
    for b in np.unique([batch[i] for i in X]):
        ids = [i for i in X if batch[i] == b]
        m, n = mean(ids)
        for i in ids:
            out[i] = X[i] - m + ref if n >= min_fields else X[i]
    return out


def main(a):
    dev = "cuda" if torch.cuda.is_available() and not a.cpu else "cpu"
    m = pd.read_csv(a.manifest)
    K, y = a.num_classes, m.label.values.astype(int)
    keep = np.array(a.eval_classes if a.eval_classes else range(K))
    names = sorted(m.annotator.astype(str).unique())
    d = np.array([names.index(v) for v in m.annotator.astype(str)])
    D, use = len(names), np.where(np.isin(y, keep))[0]
    raw = {i: torch.load(os.path.join(a.features, f"{m.slide_id[i]}.pt")).float() for i in use}
    dim = raw[use[0]].shape[1]
    arch = ABMIL if a.model == "abmil" else TransformerMIL

    def make():
        return arch(dim, K)

    os.makedirs(a.out, exist_ok=True)
    for f in (a.folds if a.folds else sorted(m.fold.unique())):
        tr, te = use[m.fold.values[use] != f], use[m.fold.values[use] == f]
        order = np.r_[tr, te]
        X = {i: raw[i] for i in order}
        if a.normal_class is not None:                       # fields recognised as normal by a pooled model of the training slides
            yk = np.searchsorted(keep, y)
            Z = standardise(X, tr, dev)
            nets = train_bags(tr, Z, lambda: ABMIL(dim, len(keep)), cross_entropy(yk), yk, 2, a.seed)
            c = int(np.where(keep == a.normal_class)[0][0])
            with torch.no_grad():
                normal = {i: sum(n.fields(Z[i])[:, c] for n in nets).cpu() / len(nets) > 0.9 for i in order}
            X = shift_batches(X, tr, m.batch.astype(str).values, normal)
        X = standardise(X, tr, dev)

        def fit(ids, loss, nets=3, balance=y, make=make):
            return train_bags(ids, X, make, loss, balance, nets, a.seed)

        prob = {}
        if not a.method_only:
            prob["Pooling"] = predict_bags(fit(tr, cross_entropy(y)), te, X)
            prob["Joint confusion matrix"] = predict_bags(
                fit(tr, through_joint(y, d), balance=d * K + y, make=lambda: JointConfusion(make, K, D)), te, X)
            oof = np.zeros((len(y), K))
            for u, v in GroupKFold(3).split(tr, y[tr], m.case.values[tr]):
                oof[tr[v]] = predict_bags(fit(tr[u], cross_entropy(y), 1), tr[v], X)
            kept = tr[~((oof[tr].argmax(1) != y[tr]) & (oof[tr, y[tr]] < 0.25))]
            prob["Filter-and-retrain"] = predict_bags(fit(kept, cross_entropy(y)), te, X)
        readings = np.zeros((D, len(y), K))
        for k in range(D):
            others = tr[d[tr] != k]
            readings[k][others] = predict_bags(fit(tr[d[tr] == k], cross_entropy(y)), others, X)
        w = compatibility_weights(incompatibility(readings, y, d, tr))
        tables = style_tables(readings, y, d, tr, w)
        prob["StyleBridge"] = predict_bags(fit(tr, through_tables(y, d, tables, dev)), te, X)
        prob = {k: v[:, keep] / v[:, keep].sum(1, keepdims=True) for k, v in prob.items()}
        pickle.dump(dict(test=te, prob=prob, classes=keep, annotators=names, weights=w / w.sum(), tables=tables),
                    open(os.path.join(a.out, f"fold{f}_seed{a.seed}.pkl"), "wb"))
        print(f"fold {f} weights", dict(zip(names, np.round(w / w.sum(), 3))),
              {k: round(balanced_accuracy_score(y[te], keep[v.argmax(1)]), 3) for k, v in prob.items()}, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=__doc__)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--features", required=True)
    ap.add_argument("--num-classes", type=int, required=True)
    ap.add_argument("--eval-classes", type=int, nargs="+")
    ap.add_argument("--normal-class", type=int)
    ap.add_argument("--model", choices=["abmil", "transformer"], default="abmil")
    ap.add_argument("--folds", type=int, nargs="+")
    ap.add_argument("--seed", type=int, default=0, help="seed offset; the paper uses 0, 10 and 20")
    ap.add_argument("--method-only", action="store_true")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--out", default="runs/slides")
    main(ap.parse_args())
