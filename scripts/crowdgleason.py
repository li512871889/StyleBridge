"""CrowdGleason: seven real pathologists, one label per training patch, expert reference on the test patches (Table II).

    for s in 0 10 20; do python scripts/crowdgleason.py --root data/crowdgleason --seed $s --out runs/cg_$s.pkl; done
    python scripts/crowdgleason.py --summary runs/cg_0.pkl runs/cg_10.pkl runs/cg_20.pkl
expects <root>/feats.pt (extract_patch_features.py) and <root>/annotations/{train,val,test}.csv from the dataset
"""
import argparse
import os
import pickle
import sys

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.metrics import balanced_accuracy_score, cohen_kappa_score, f1_score
from sklearn.model_selection import GroupKFold

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from stylebridge import compatibility_weights, forward_loss, incompatibility, style_tables  # noqa: E402

K, D = 4, 7
MARKERS = [f"marker{i}" for i in range(1, D + 1)]
EPOCHS, BATCH, LR, WD = 15, 64, 1e-3, 1e-2


def slide_of(names):
    return names.str.replace(r"_row_\d+_column_\d+$", "", regex=True)


def metrics(y, p):
    return [np.mean(y == p), balanced_accuracy_score(y, p), f1_score(y, p, average="macro"),
            cohen_kappa_score(y, p), cohen_kappa_score(y, p, weights="quadratic")]


def summary(files):
    runs = [pickle.load(open(f, "rb")) for f in files]
    print(f"{'mean of ' + str(len(runs)) + ' runs':30s}accuracy  bal.acc  macro-F1  kappa    QWK")
    for k in runs[0]["prob"]:
        m = np.mean([metrics(r["reference"], r["prob"][k].argmax(1)) for r in runs], 0)
        print(f"{k:30s}" + "    ".join(f"{v:.3f}" for v in m))
    print("weights", np.round(np.mean([r["weights"] / r["weights"].sum() for r in runs], 0), 3))


def main(a):
    dev = "cuda" if torch.cuda.is_available() and not a.cpu else "cpu"
    F = torch.load(os.path.join(a.root, "feats.pt"))
    pos = {n: i for i, n in enumerate(F["names"])}
    ann = os.path.join(a.root, "annotations")
    A = pd.concat([pd.read_csv(f"{ann}/train.csv"), pd.read_csv(f"{ann}/val.csv")], ignore_index=True)
    T = pd.read_csv(f"{ann}/test.csv")
    A["wsi"], T["wsi"] = slide_of(A["Patch filename"]), slide_of(T["Patch filename"])
    A = A[~A.wsi.isin(set(T.wsi))].reset_index(drop=True)

    # one label per patch: a slide goes to the pathologist who labelled most of its patches (ties at random)
    L = A[MARKERS].values
    rng = np.random.RandomState(1000 + a.seed)
    who = np.full(len(A), -1)
    for _, ix in A.groupby("wsi").indices.items():
        c = (L[ix] >= 0).sum(0)
        b = rng.choice(np.where(c == c.max())[0])
        who[ix[L[ix, b] >= 0]] = b
    keep = who >= 0
    A, d, y = A[keep].reset_index(drop=True), who[keep], L[keep][np.arange(keep.sum()), who[keep]]
    slides = A.wsi.values
    X = F["X"].float()
    Xtr, Xte = X[[pos[n] for n in A["Patch filename"]]], X[[pos[n] for n in T["Patch filename"]]]
    mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-6
    Xtr, Xte = ((Xtr - mu) / sd).to(dev), ((Xte - mu) / sd).to(dev)
    N, idx = len(y), np.arange(len(y))
    yt, dt = torch.tensor(y, device=dev), torch.tensor(d, device=dev)
    print(f"{N} training patches, per pathologist {np.bincount(d, minlength=D)}; {len(T)} test patches", flush=True)

    class Net(nn.Module):
        def __init__(self, joint):
            super().__init__()
            self.f = nn.Sequential(nn.Linear(Xtr.shape[1], 64), nn.ReLU(), nn.Dropout(0.5), nn.Linear(64, K))
            self.tr = nn.Parameter(3.0 * torch.eye(K).repeat(D, 1, 1)) if joint else None

        def forward(self, x):
            return self.f(x)

    def fit(ids, loss_fn, nets=3, joint=False):
        p = (1.0 / np.bincount(y[ids], minlength=K).clip(1))[y[ids]]
        p /= p.sum()
        steps, out = EPOCHS * int(np.ceil(len(ids) / BATCH)), []
        for k in range(nets):
            torch.manual_seed(a.seed + k)
            np.random.seed(a.seed + k)
            net = Net(joint).to(dev)
            groups = [dict(params=net.f.parameters(), lr=LR, weight_decay=WD)]
            if joint:
                groups.append(dict(params=[net.tr], lr=3e-2, weight_decay=0.0))
            opt = torch.optim.AdamW(groups)
            sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
            net.train()
            for _ in range(steps):
                b = np.random.choice(ids, BATCH, p=p)
                loss = loss_fn(net, net(Xtr[b]), b)
                opt.zero_grad()
                loss.backward()
                opt.step()
                sch.step()
            out.append(net.eval())
        return out

    @torch.no_grad()
    def predict(nets, X):
        return np.mean([torch.softmax(n(X), 1).cpu().numpy() for n in nets], 0)

    def ce(net, lg, b):
        return nn.functional.cross_entropy(lg, yt[b])

    def fixed(tables):
        tt = torch.tensor(tables, dtype=torch.float, device=dev)
        return lambda net, lg, b: forward_loss(lg, yt[b], dt[b], tt)

    def joint(net, lg, b):
        return forward_loss(lg, yt[b], dt[b], torch.softmax(net.tr, 2))

    prob = {"Pooling": predict(fit(idx, ce), Xte), "Joint confusion matrix": predict(fit(idx, joint, joint=True), Xte)}
    oof = np.zeros((N, K))
    for tr, va in GroupKFold(3).split(idx, y, slides):
        oof[va] = predict(fit(tr, ce, 1), Xtr[va])
    kept = idx[~((oof.argmax(1) != y) & (oof[idx, y] < 0.25))]
    prob["Filter-and-retrain"] = predict(fit(kept, ce), Xte)

    # StyleBridge: one reader per pathologist, cross-reading, tables from the other readers, one classifier
    readings = np.zeros((D, N, K))
    for k in range(D):
        others = idx[d != k]
        readings[k][others] = predict(fit(idx[d == k], ce), Xtr[others])
    w = compatibility_weights(incompatibility(readings, y, d, idx))
    tables = style_tables(readings, y, d, idx, w)
    prob["StyleBridge"] = predict(fit(idx, fixed(tables)), Xte)
    prob["StyleBridge, uniform weights"] = predict(fit(idx, fixed(style_tables(readings, y, d, idx, np.ones(D)))), Xte)

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    pickle.dump(dict(prob=prob, weights=w, tables=tables, reference=T["ground truth"].values), open(a.out, "wb"))
    summary([a.out])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="data/crowdgleason")
    ap.add_argument("--seed", type=int, default=0, help="seed offset; the paper uses 0, 10 and 20")
    ap.add_argument("--out", default="runs/crowdgleason.pkl")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--summary", nargs="+", help="print the mean metrics of finished runs and exit")
    args = ap.parse_args()
    summary(args.summary) if args.summary else main(args)
