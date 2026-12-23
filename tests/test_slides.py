"""runs scripts/slides_cv.py on a small random data set"""
import os
import pickle
import subprocess
import sys

import numpy as np
import pandas as pd
import torch

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def test_slides_cv(tmp_path):
    rng = np.random.RandomState(0)
    centre = rng.randn(3, 16) * 1.5
    rows = []
    for i in range(90):
        z, a = i % 3, (i // 3) % 3
        x = rng.randn(12, 16) + np.where(rng.rand(12, 1) < 0.7, centre[z], centre[0])
        torch.save(torch.tensor(x, dtype=torch.float16), tmp_path / f"s{i}.pt")
        rows.append((f"s{i}", min(z + (a == 2 and rng.rand() < 0.5), 2), f"reader{a}", (i // 9) % 5, i, f"b{a}"))
    pd.DataFrame(rows, columns="slide_id label annotator fold case batch".split()).to_csv(tmp_path / "m.csv", index=False)
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "slides_cv.py"), "--manifest", str(tmp_path / "m.csv"),
                    "--features", str(tmp_path), "--num-classes", "3", "--normal-class", "0", "--folds", "0", "--cpu",
                    "--out", str(tmp_path / "out")], check=True)
    r = pickle.load(open(tmp_path / "out" / "fold0_seed0.pkl", "rb"))
    assert set(r["prob"]) == {"Pooling", "Joint confusion matrix", "Filter-and-retrain", "StyleBridge"}
    assert np.allclose(r["prob"]["StyleBridge"].sum(1), 1) and np.allclose(r["tables"].sum(2), 1)
