"""PANDA with simulated pathologists: six ISUP grades, known truth and known styles (Table I).

    python scripts/panda_simulation.py prepare --features <dir with <image_id>.h5> --labels <train.csv> --ids <isup_grade/k=all.tsv> --cache data/panda.pt
    python scripts/panda_simulation.py list
    python scripts/panda_simulation.py run --cache data/panda.pt --design 0 --rep 0 --out runs/panda
    python scripts/panda_simulation.py summary --out runs/panda

Features: UNI2-h embeddings of PANDA released by the Mahmood Lab (https://huggingface.co/datasets/MahmoodLab/UNI2-h-features).
Labels: train.csv of the PANDA challenge. Ids: the slides of the PANDA ISUP task of Patho-Bench (column slide_id).
A design is drawn six times with three pathologists (designs 0-9) and three times with five or eight (designs 10-18).
"""
import argparse
import glob
import os
import pickle
import sys

import numpy as np
import pandas as pd
import torch
from sklearn.metrics import balanced_accuracy_score, cohen_kappa_score
from sklearn.model_selection import KFold

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from stylebridge import compatibility_weights, incompatibility, style_tables  # noqa: E402
from stylebridge.bags import (ABMIL, JointConfusion, cross_entropy, predict_bags, through_joint,  # noqa: E402
                              through_tables, train_bags)

K = 6
# stability: probability of writing a neighbouring grade, probability of writing an arbitrary grade
STABILITY = {"high": (0.05, 0.01), "medium": (0.20, 0.02), "low": (0.35, 0.05)}
THIRD = 1 / 3
# three pathologists: name, style of each (+s over-grades, -s under-grades), stability of each, tie rho to one provider, share of the third
THREE = [("over-grader, medium stability, tied", (0, 0, .5), ("high", "high", "medium"), 1.0, THIRD),
         ("over-grader, medium stability, not tied", (0, 0, .5), ("high", "high", "medium"), 0.0, THIRD),
         ("over-grader, high stability, tied", (0, 0, .5), ("high", "high", "high"), 1.0, THIRD),
         ("low stability only, tied", (0, 0, 0), ("high", "high", "low"), 1.0, THIRD),
         ("no altered pathologist", (0, 0, 0), ("high", "high", "high"), 1.0, THIRD),
         ("under-grader, medium stability, tied", (0, 0, -.5), ("high", "high", "medium"), 1.0, THIRD),
         ("over-grader, medium stability, tied, half of the slides", (0, 0, .5), ("high", "high", "medium"), 1.0, 0.5),
         ("over-grader, high stability, tied, half of the slides", (0, 0, .5), ("high", "high", "high"), 1.0, 0.5),
         ("strong over-grader, tied, half of the slides", (0, 0, .8), ("high", "high", "high"), 1.0, 0.5),
         ("two of three share the style (limit case)", (.5, 0, .5), ("high", "high", "high"), 1.0, THIRD)]
# more pathologists: name, D, {altered pathologist: (style, stability)}; the others have no style and high stability
MORE = [("one over-grader", 5, {4: (.5, "medium")}),
        ("two over-graders", 5, {3: (.5, "medium"), 4: (.5, "medium")}),
        ("one over- and one under-grader", 5, {3: (-.5, "medium"), 4: (.5, "medium")}),
        ("one strong over-grader", 5, {4: (.8, "high")}),
        ("no altered pathologist", 5, {}),
        ("one over-grader", 8, {7: (.5, "medium")}),
        ("three over-graders", 8, {5: (.5, "medium"), 6: (.5, "medium"), 7: (.5, "medium")}),
        ("two over-graders and one under-grader", 8, {5: (-.5, "medium"), 6: (.5, "medium"), 7: (.5, "medium")}),
        ("three of five share the style (limit case)", 5, {2: (.5, "high"), 3: (.5, "high"), 4: (.5, "high")})]
DESIGNS = [(f"D=3: {t[0]}", 3) for t in THREE] + [(f"D={t[1]}: {t[0]}", t[1]) for t in MORE]
NOT_IN_TABLE = {4, 9, 14, 18}                       # no altered pathologist, or a majority shares the style


def prepare(a):
    """2,975 slides, at most 250 per provider and grade; at most 256 fields per slide, drawn at random."""
    import h5py
    t, ids = pd.read_csv(a.labels), pd.read_csv(a.ids, sep="\t")
    t = t[t.image_id.isin(ids.slide_id)].copy()
    rng, keep = np.random.RandomState(0), []
    for _, g in t.groupby(["data_provider", "isup_grade"]):
        keep += list(rng.choice(g.image_id.values, min(250, len(g)), replace=False))
    t = t[t.image_id.isin(keep)].reset_index(drop=True)
    X = {}
    for s in t.image_id:
        with h5py.File(os.path.join(a.features, s + ".h5")) as h:
            f = h["features"][0]
        if len(f) > 256:
            f = f[np.sort(rng.choice(len(f), 256, replace=False))]
        X[s] = torch.tensor(f, dtype=torch.float16)
    torch.save(dict(meta=t, X=X), a.cache)
    print(len(t), "slides written to", a.cache)


def draw(design, rep, prov, z):
    """assignment d, written grades y and test mask of one setting (prov: 0 Karolinska, 1 Radboud; z: dataset grade)"""
    n, three = len(z), design < len(THREE)
    d = np.full(n, -1)
    if three:
        _, style, stab, rho, share = THREE[design]
        alt = {k: (style[k], stab[k]) for k in range(3)}
        rng = np.random.RandomState(100 + rep)
        m = int(n * share)
        first = min(int(round(m * (1 + rho) / 2)), int((prov == 0).sum()))
        a, b = rng.permutation(np.where(prov == 0)[0]), rng.permutation(np.where(prov == 1)[0])
        d[np.r_[a[:first], b[:m - first]]] = 2
        rest = rng.permutation(np.where(d < 0)[0])
        d[rest[::2]], d[rest[1::2]] = 0, 1
    else:
        _, D, alt = MORE[design - len(THREE)]
        rng = np.random.RandomState(300 + rep)
        per, pools = n // D, [list(rng.permutation(np.where(prov == p)[0])) for p in (0, 1)]
        for k in range(D):                          # 80% of the slides of pathologist k come from provider k mod 2
            p = k % 2
            m = int(round(0.8 * per))
            take, pools[p] = pools[p][:m], pools[p][m:]
            r = per - len(take)
            rest, pools[1 - p] = pools[1 - p][:r], pools[1 - p][r:]
            d[np.array(take + rest, int)] = k
        left = np.where(d < 0)[0]
        d[left] = rng.randint(D, size=len(left))
    test = np.zeros(n, bool)
    for p in (0, 1):
        for c in range(K):
            w = np.where((prov == p) & (z == c))[0]
            test[rng.choice(w, int(0.3 * len(w)), replace=False)] = True
    y = z.copy()
    for i in range(n):
        s, stab = alt.get(d[i], (0, "high"))
        near, far = STABILITY[stab]
        g = z[i]
        if s > 0 and g < K - 1 and rng.rand() < (s / 2 if g == 0 else s):
            g += 1
        if s < 0 and g > 0 and rng.rand() < (-s / 2 if g == 1 else -s):
            g -= 1
        u = rng.rand()
        if u < near:
            g = int(np.clip(g + rng.choice([-1, 1]), 0, K - 1))
        elif u < near + far:
            g = int(rng.randint(K))
        y[i] = g
    return d, y, test


def run(a):
    path = os.path.join(a.out, f"design{a.design}_rep{a.rep}.pkl")
    if os.path.exists(path):
        return print(path, "exists")
    blob = torch.load(a.cache, weights_only=False)
    t = blob["meta"]
    prov, z = (t.data_provider.values == "radboud").astype(int), t.isup_grade.values.astype(int)
    d, y, test = draw(a.design, a.rep, prov, z)
    D, idx = DESIGNS[a.design][1], np.arange(len(z))
    tr, te = idx[~test], idx[test]
    X = [blob["X"][s].float() for s in t.image_id]
    f = torch.cat([X[i] for i in tr[::4]])
    mu, sd = f.mean(0), f.std(0) + 1e-6
    X = [(x - mu) / sd for x in X]
    dim = X[0].shape[1]

    def make():
        return ABMIL(dim, K)

    def fit(ids, loss, nets=3, balance=y, make=make):
        return train_bags(ids, X, make, loss, balance, nets)

    pred = {}
    if not a.method_only:
        pred["Trained on the true grade"] = predict_bags(fit(tr, cross_entropy(z), balance=z), te, X)
        pred["Pooling"] = predict_bags(fit(tr, cross_entropy(y)), te, X)
        pred["Joint confusion matrix"] = predict_bags(
            fit(tr, through_joint(y, d), balance=d * K + y, make=lambda: JointConfusion(make, K, D)), te, X)
        oof = np.zeros((len(z), K))
        for u, v in KFold(3, shuffle=True, random_state=0).split(tr):
            oof[tr[v]] = predict_bags(fit(tr[u], cross_entropy(y), 1), tr[v], X)
        kept = tr[np.abs(oof[tr] @ np.arange(K) - y[tr]) <= 1.5]
        pred["Filter-and-retrain"] = predict_bags(fit(kept, cross_entropy(y)), te, X)
    readings = np.zeros((D, len(z), K))
    for k in range(D):
        others = tr[d[tr] != k]
        readings[k][others] = predict_bags(fit(tr[d[tr] == k], cross_entropy(y), 2), others, X)
    w = compatibility_weights(incompatibility(readings, y, d, tr))
    tables = style_tables(readings, y, d, tr, w)
    pred["StyleBridge"] = predict_bags(fit(tr, through_tables(y, d, tables)), te, X)
    res = dict(design=a.design, rep=a.rep, truth=z[te], pred={k: v.argmax(1) for k, v in pred.items()}, weights=w / w.sum(), tables=tables)
    os.makedirs(a.out, exist_ok=True)
    pickle.dump(res, open(path, "wb"))
    print(DESIGNS[a.design][0], "rep", a.rep, "weights", np.round(res["weights"], 3),
          {k: round(balanced_accuracy_score(res["truth"], v), 3) for k, v in res["pred"].items()})


def summary(a):
    R = [pickle.load(open(f, "rb")) for f in sorted(glob.glob(os.path.join(a.out, "design*_rep*.pkl")))]
    for D in (3, 5, 8):
        S = [r for r in R if DESIGNS[r["design"]][1] == D and r["design"] not in NOT_IN_TABLE]
        if S:
            print(f"{D} pathologists, {len(S)} settings: balanced accuracy, QWK")
            for k in S[0]["pred"]:
                print(f"  {k:28s}{np.mean([balanced_accuracy_score(r['truth'], r['pred'][k]) for r in S]):.3f}  "
                      f"{np.mean([cohen_kappa_score(r['truth'], r['pred'][k], weights='quadratic') for r in S]):.3f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    for n in ("--features", "--labels", "--ids"):
        p.add_argument(n, required=True)
    p.add_argument("--cache", default="data/panda.pt")
    sub.add_parser("list")
    p = sub.add_parser("run")
    p.add_argument("--cache", default="data/panda.pt")
    p.add_argument("--design", type=int, required=True)
    p.add_argument("--rep", type=int, default=0)
    p.add_argument("--out", default="runs/panda")
    p.add_argument("--method-only", action="store_true", help="StyleBridge without the baselines")
    p = sub.add_parser("summary")
    p.add_argument("--out", default="runs/panda")
    args = ap.parse_args()
    if args.cmd == "list":
        for i, (name, D) in enumerate(DESIGNS):
            print(i, name, "| draws:", 6 if D == 3 else 3, "| not in Table I" if i in NOT_IN_TABLE else "")
    else:
        dict(prepare=prepare, run=run, summary=summary)[args.cmd](args)
