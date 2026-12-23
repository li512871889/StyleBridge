import os
import sys

import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from stylebridge import (compatibility_weights, fit_table, forward_loss, incompatibility, soft_labels,  # noqa: E402
                         style_tables)

K = 4


def simulate(n=8000, seed=0):
    """three pathologists: two write the truth in 95% of the images, the third writes one class higher in half of them"""
    rng = np.random.RandomState(seed)
    good = np.eye(K) * 0.95 + 0.05 / 3 * (1 - np.eye(K))
    high = 0.5 * np.eye(K) + 0.5 * np.eye(K)[np.minimum(np.arange(K) + 1, K - 1)]
    true = np.stack([good, good, high])
    z, d = rng.randint(K, size=n), rng.randint(3, size=n)
    y = np.array([rng.choice(K, p=true[a, b]) for a, b in zip(d, z)])
    sharp = np.eye(K)[z] * 0.9 + 0.1 / K
    readings = np.stack([sharp @ true[k] for k in range(3)])
    return true, sharp, readings, y, d


def test_em_recovers_a_known_table():
    rng = np.random.RandomState(0)
    true = simulate()[0][2]
    q = rng.dirichlet(np.full(K, 0.2), 20000)
    y = np.array([rng.choice(K, p=p) for p in q @ true])
    T = fit_table(q, y)
    assert np.allclose(T.sum(1), 1) and np.abs(T - true).max() < 0.05


def test_altered_pathologist_gets_the_smallest_weight():
    _, _, readings, y, d = simulate()
    w = compatibility_weights(incompatibility(readings, y, d, np.arange(len(y))))
    assert w.argmin() == 2 and w.max() == 1


def test_table_ignores_the_own_reader():
    _, _, readings, y, d = simulate()
    ids, w = np.arange(len(y)), np.array([1.0, 0.8, 0.1])
    T = style_tables(readings, y, d, ids, w)
    changed = readings.copy()
    changed[2] = 1.0 / K
    assert np.allclose(style_tables(changed, y, d, ids, w)[2], T[2])


def test_loss_gradient_equals_cross_entropy_with_soft_labels():
    true, _, _, y, d = simulate(64)
    lg = torch.randn(64, K, dtype=torch.double, requires_grad=True)
    T = torch.tensor(true, dtype=torch.double) * 0.98 + 0.02 / K
    forward_loss(lg, torch.tensor(y), torch.tensor(d), T).backward()
    p = torch.softmax(lg, 1).detach().numpy()
    r = soft_labels(p, y, d, T.numpy())
    assert np.allclose(lg.grad.numpy(), (p - r) / 64, atol=1e-6)
