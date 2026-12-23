"""UNI2-h embeddings of the CrowdGleason patches.

The weights are gated: request access at https://huggingface.co/MahmoodLab/UNI2-h and log in with `hf auth login`.
Patches are resized to 224 x 224 pixels and normalised with the ImageNet mean and SD.

    python scripts/extract_patch_features.py --root data/crowdgleason
reads  <root>/Patches/**/*.jpg|png|tif   and writes  <root>/feats.pt = {names, X (float16)}
"""
import argparse
import glob
import os

import cv2
import timm
import torch

ap = argparse.ArgumentParser()
ap.add_argument("--root", required=True)
ap.add_argument("--batch", type=int, default=128)
ap.add_argument("--workers", type=int, default=4)
a = ap.parse_args()

files = sorted(f for f in glob.glob(os.path.join(a.root, "Patches", "**", "*"), recursive=True)
               if f.lower().endswith((".jpg", ".jpeg", ".png", ".tif", ".tiff")))
names = [os.path.splitext(os.path.basename(f))[0] for f in files]
assert files and len(set(names)) == len(names), "no patches found, or duplicate patch names"


class Patches(torch.utils.data.Dataset):
    def __len__(self):
        return len(files)

    def __getitem__(self, i):
        im = cv2.cvtColor(cv2.imread(files[i]), cv2.COLOR_BGR2RGB)
        return torch.from_numpy(cv2.resize(im, (224, 224), interpolation=cv2.INTER_AREA)), i


enc = timm.create_model("hf-hub:MahmoodLab/UNI2-h", pretrained=True, img_size=224, patch_size=14, depth=24, num_heads=24,
                        init_values=1e-5, embed_dim=1536, mlp_ratio=2.66667 * 2, num_classes=0, no_embed_class=True,
                        mlp_layer=timm.layers.SwiGLUPacked, act_layer=torch.nn.SiLU, reg_tokens=8, dynamic_img_size=True).eval().cuda()
mean = torch.tensor((0.485, 0.456, 0.406), device="cuda").view(1, 3, 1, 1)
std = torch.tensor((0.229, 0.224, 0.225), device="cuda").view(1, 3, 1, 1)
X = torch.zeros(len(files), 1536, dtype=torch.float16)
with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
    for im, i in torch.utils.data.DataLoader(Patches(), batch_size=a.batch, num_workers=a.workers):
        X[i] = enc((im.cuda().permute(0, 3, 1, 2).float() / 255 - mean) / std).float().cpu().half()
torch.save(dict(names=names, X=X), os.path.join(a.root, "feats.pt"))
print("saved", tuple(X.shape))
