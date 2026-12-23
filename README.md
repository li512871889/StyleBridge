# StyleBridge

Code of the paper *StyleBridge: Learning From Heterogeneous Annotations for Histopathological Grading*.

Several pathologists grade **different** images, and every image has **one** label. StyleBridge trains one classifier under one common standard from such labels:

1. **Readers.** One classifier is trained on the labels of each pathologist.
2. **Cross-reading.** Every reader reads the images of the other pathologists. Pathologists whose labels fit the readings of the others get a high compatibility weight.
3. **Style tables.** For each pathologist, a table `T[z, y]` gives the probability that this pathologist writes `y` for class `z`. It is estimated by EM from the readers of the *other* pathologists.
4. **Unified classifier.** One classifier is trained on all labels through these fixed tables. At test time only this classifier is used.

## Install

```bash
pip install -r requirements.txt
python -m pytest tests
```

## Use the method in your own code

```python
import numpy as np
import torch
from stylebridge import incompatibility, compatibility_weights, style_tables, forward_loss

# readings[e, i]: class probabilities that the reader of pathologist e gives to image i, shape (D, N, K)
# y[i], d[i]: written label and pathologist of image i;  train: indices of the training images
w = compatibility_weights(incompatibility(readings, y, d, train))
T = torch.tensor(style_tables(readings, y, d, train, w), dtype=torch.float)

loss = forward_loss(logits, y_batch, d_batch, T)      # in place of cross-entropy
```

The reader of a pathologist is never asked about that pathologist's own images, so those entries of `readings` can stay 0.

## Experiments

| Script | Experiment | Data |
|---|---|---|
| `scripts/crowdgleason.py` | seven real pathologists, prostate patches | [CrowdGleason](https://zenodo.org/records/14178894), CC BY 4.0 |
| `scripts/panda_simulation.py` | three, five or eight simulated pathologists, prostate biopsies | [UNI2-h features of PANDA](https://huggingface.co/datasets/MahmoodLab/UNI2-h-features) and the labels of the [PANDA challenge](https://www.kaggle.com/c/prostate-cancer-grade-assessment) |
| `scripts/slides_cv.py` | cross-validation on your own slides (the setting of the gastric experiments) | a table of slides and one feature file per slide |

**CrowdGleason.** Unpack the data set to `data/crowdgleason` (`Patches/`, `annotations/`). The UNI2-h encoder needs an access request on Hugging Face.

```bash
python scripts/extract_patch_features.py --root data/crowdgleason
for s in 0 10 20; do python scripts/crowdgleason.py --root data/crowdgleason --seed $s --out runs/cg_$s.pkl; done
python scripts/crowdgleason.py --summary runs/cg_0.pkl runs/cg_10.pkl runs/cg_20.pkl
```

Mean of the three runs against the expert reference:

| Method | Accuracy | Balanced accuracy | Macro-F1 | Kappa | QWK |
|---|---|---|---|---|---|
| Pooling | 0.754 | 0.702 | 0.575 | 0.519 | 0.494 |
| Joint confusion matrix | 0.872 | 0.753 | 0.669 | 0.702 | 0.719 |
| Filter-and-retrain | 0.811 | 0.737 | 0.639 | 0.605 | 0.591 |
| StyleBridge | 0.883 | 0.793 | 0.694 | 0.736 | 0.724 |

**PANDA with simulated pathologists.** `python scripts/panda_simulation.py list` prints the 19 designs. Three-pathologist designs are drawn six times (`--rep 0` to `5`), the others three times.

```bash
python scripts/panda_simulation.py prepare --features <features> --labels train.csv --ids k=all.tsv --cache data/panda.pt
python scripts/panda_simulation.py run --cache data/panda.pt --design 0 --rep 0 --out runs/panda
python scripts/panda_simulation.py summary --out runs/panda
```

**Your own slides.** The columns of the manifest are described at the top of the script.

```bash
python scripts/slides_cv.py --manifest slides.csv --features feats/ --num-classes 3 --out runs/slides
```

## Settings and full results

[docs/results.md](docs/results.md) has every table of the paper, the settings, and the results that did not fit in the paper, including those with transformer MIL.

The scripts contain StyleBridge, pooling, the joint confusion matrix and filter-and-retrain. The other compared methods use the losses and default settings of their public implementations; the settings are listed in `docs/results.md`.

## Data

The gastric slides and their features are not part of this repository. Please cite the CrowdGleason and PANDA articles when you use those data.

## Licence

The code is released under the [MIT licence](LICENSE). The data sets and the UNI2-h encoder have their own licences.
