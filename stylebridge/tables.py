"""Style tables and compatibility weights (Sections III-D to III-F of the paper).

Notation
    K                 number of classes
    D                 number of pathologists
    readings[e][i]    class probabilities that the reader of pathologist e gives to image i, shape (D, N, K)
    y[i], d[i]        written label and pathologist of image i
    T[z, y]           probability that a pathologist writes y for class z under the common standard
"""
import itertools

import numpy as np
import torch


def fit_table(q, y, alpha=0.5, iters=300, init=None):
    """EM for T in P(y | x) = sum_z q_z(x) T[z, y], with q kept fixed (Eq. 2).

    q: (n, K) readings, y: (n,) written labels, alpha: Dirichlet smoothing added to every expected count.
    """
    K = q.shape[1]
    T = np.eye(K) * 0.6 + 0.4 / K if init is None else np.array(init, float)
    T = T / T.sum(1, keepdims=True)
    for _ in range(iters):
        r = q * T[:, y].T                                   # E-step: class under the common standard, given reading and label
        r = r / (r.sum(1, keepdims=True) + 1e-12)
        counts = np.zeros((K, K))
        np.add.at(counts.T, y, r)                           # M-step: expected counts per written label
        T = (counts + alpha) / (counts + alpha).sum(1, keepdims=True)
    return T


def conditional_entropy(T, q):
    """Uncertainty about the written label that remains after the reading (Eq. 3)."""
    return float(-(q.mean(0)[:, None] * T * np.log(T + 1e-12)).sum())


def incompatibility(readings, y, d, train):
    """s_e: mean symmetric conditional entropy of pathologist e with every other pathologist."""
    D = len(readings)
    H = np.zeros((D, D))
    for a, b in itertools.permutations(range(D), 2):
        ids = train[d[train] == b]
        H[a, b] = conditional_entropy(fit_table(readings[a][ids], y[ids]), readings[a][ids])
    S = (H + H.T) / 2
    return np.array([np.mean([S[e, f] for f in range(D) if f != e]) for e in range(D)])


def compatibility_weights(s):
    """w_e = exp(-(s_e - min s) / sd(s)) (Eq. 4), not normalised."""
    s = np.asarray(s, float)
    return np.exp(-(s - s.min()) / (s.std() + 1e-6))


def style_tables(readings, y, d, train, weights):
    """One table per pathologist, estimated only from the readers of the other pathologists. Shape (D, K, K)."""
    D, K = len(readings), readings[0].shape[1]
    T = np.zeros((D, K, K))
    for k in range(D):
        others = [e for e in range(D) if e != k]
        w = np.array([weights[e] for e in others], float)
        w = w / w.sum()
        ids = train[d[train] == k]
        T[k] = fit_table(sum(u * readings[e][ids] for u, e in zip(w, others)), y[ids])
    return T


def forward_loss(logits, y, d, tables):
    """Cross-entropy after the style table of each image's pathologist (Eq. 5).

    logits: (B, K), y and d: (B,) long tensors, tables: (D, K, K) tensor.
    """
    p = torch.softmax(logits, 1)
    written = torch.bmm(p[:, None, :], tables[d]).squeeze(1)
    return -torch.log(written.gather(1, y[:, None]) + 1e-8).mean()


def soft_labels(p, y, d, tables):
    """r_i[z] proportional to p_z(x_i) T_d[z, y_i]: the soft label that the loss corresponds to (Section III-F)."""
    r = np.asarray(p) * np.stack([tables[k][:, c] for k, c in zip(d, y)])
    return r / r.sum(1, keepdims=True)
