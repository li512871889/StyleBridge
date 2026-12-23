"""Slide-level models: a slide is a bag of field embeddings, one slide per update."""
import numpy as np
import torch
import torch.nn as nn


class ABMIL(nn.Module):
    """Gated attention MIL (Ilse et al., 2018) with a 64-unit projection."""

    def __init__(self, dim, K, hidden=64):
        super().__init__()
        self.fc = nn.Sequential(nn.Linear(dim, hidden), nn.ReLU(), nn.Dropout(0.5))
        self.a = nn.Sequential(nn.Linear(hidden, 64), nn.Tanh())
        self.b = nn.Sequential(nn.Linear(hidden, 64), nn.Sigmoid())
        self.w = nn.Linear(64, 1)
        self.cls = nn.Linear(hidden, K)

    def attend(self, x):
        h = self.fc(x)
        return h, torch.softmax(self.w(self.a(h) * self.b(h)).squeeze(-1), 0)

    def forward(self, x):
        h, a = self.attend(x)
        return self.cls((a[:, None] * h).sum(0))

    def fields(self, x):
        """class probabilities of every field"""
        return torch.softmax(self.cls(self.fc(x)), 1)


class TransformerMIL(nn.Module):
    """Two self-attention layers over the fields with a class token; at most 512 fields per slide in training."""

    def __init__(self, dim, K, hidden=64):
        super().__init__()
        self.fc = nn.Sequential(nn.Linear(dim, hidden), nn.ReLU(), nn.Dropout(0.5))
        self.tok = nn.Parameter(torch.zeros(1, hidden))
        self.enc = nn.TransformerEncoder(nn.TransformerEncoderLayer(hidden, 4, 2 * hidden, dropout=0.1, batch_first=True), 2)
        self.cls = nn.Linear(hidden, K)

    def forward(self, x):
        if self.training and len(x) > 512:
            x = x[torch.randperm(len(x))[:512]]
        return self.cls(self.enc(torch.cat([self.tok, self.fc(x)])[None])[0, 0])


class JointConfusion(nn.Module):
    """Baseline: a classifier and one confusion matrix per pathologist, learned together."""

    def __init__(self, make, K, D):
        super().__init__()
        self.net = make()
        self.tr = nn.Parameter(3.0 * torch.eye(K).repeat(D, 1, 1))

    def forward(self, x):
        return self.net(x)


def train_bags(ids, bags, make, loss_fn, balance, nets=3, seed=0, epochs=12, lr=2e-4, wd=1e-2, table_lr=3e-2):
    """Ensemble of `nets` models. loss_fn(net, logits, i) -> scalar; `balance` holds the key of the balanced sampling."""
    key = balance[ids]
    p = (1.0 / np.bincount(key).clip(1))[key]
    p /= p.sum()
    out = []
    for k in range(nets):
        torch.manual_seed(seed + k)
        np.random.seed(seed + k)
        net = make().to(bags[ids[0]].device)
        groups = [dict(params=[q for n, q in net.named_parameters() if n != "tr"], lr=lr, weight_decay=wd)]
        if hasattr(net, "tr"):
            groups.append(dict(params=[net.tr], lr=table_lr, weight_decay=0.0))
        opt = torch.optim.AdamW(groups)
        sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, epochs * len(ids))
        net.train()
        for _ in range(epochs):
            for i in np.random.choice(ids, len(ids), p=p):
                loss = loss_fn(net, net(bags[i]), i)
                opt.zero_grad()
                loss.backward()
                opt.step()
                sch.step()
        out.append(net.eval())
    return out


@torch.no_grad()
def predict_bags(nets, ids, bags):
    """mean class probabilities of the ensemble, shape (len(ids), K)"""
    return np.array([(sum(torch.softmax(n(bags[i]), 0) for n in nets) / len(nets)).cpu().numpy() for i in ids])


def cross_entropy(y):
    return lambda net, lg, i: nn.functional.cross_entropy(lg[None], torch.tensor([int(y[i])], device=lg.device))


def through_tables(y, d, T, device="cpu"):
    """forward loss with fixed tables"""
    T = torch.tensor(np.asarray(T), dtype=torch.float, device=device)
    return lambda net, lg, i: -torch.log((torch.softmax(lg, 0) @ T[d[i]])[y[i]] + 1e-8)


def through_joint(y, d):
    """forward loss with the matrices that are learned with the classifier"""
    return lambda net, lg, i: -torch.log((torch.softmax(lg, 0) @ torch.softmax(net.tr[d[i]], 1))[y[i]] + 1e-8)
