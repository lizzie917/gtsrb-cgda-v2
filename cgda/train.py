"""One training run: ResNet18, AdamW, cosine schedule, mixed precision, last-epoch evaluation."""
import random
import time

import numpy as np
import torch
import torch.nn as nn
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, recall_score
from torch.utils.data import DataLoader
from torchvision.models import ResNet18_Weights, resnet18


def set_seed(seed: int):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)


def metrics(y, p, num_classes: int = 43) -> dict:
    labels = list(range(num_classes))
    rec = recall_score(y, p, labels=labels, average=None, zero_division=0)
    return {
        "accuracy": float(accuracy_score(y, p)),
        "macro_f1": float(f1_score(y, p, labels=labels, average="macro", zero_division=0)),
        "macro_recall": float(rec.mean()),
        "per_class_recall": rec.tolist(),
        "confusion_matrix": confusion_matrix(y, p, labels=labels).tolist(),
        "pred": [int(v) for v in p],
    }


@torch.no_grad()
def predict(model, loader, device):
    model.eval()
    ys, ps = [], []
    for x, y in loader:
        with torch.autocast("cuda", dtype=torch.float16):
            ps.append(model(x.to(device, non_blocking=True)).argmax(1).cpu().numpy())
        ys.append(y.numpy())
    return np.concatenate(ys), np.concatenate(ps)


def train_and_eval(cfg: dict, train_ds, eval_sets: dict, seed: int, epochs: int) -> dict:
    """Trains on train_ds and evaluates the final model on each dataset in eval_sets."""
    assert torch.cuda.is_available(), "No GPU found: turn on a GPU accelerator"
    device = torch.device("cuda")
    torch.backends.cudnn.benchmark = True
    set_seed(seed)

    kw = dict(batch_size=cfg["batch_size"], num_workers=cfg["num_workers"], pin_memory=True, persistent_workers=True)
    train_loader = DataLoader(train_ds, shuffle=True, generator=torch.Generator().manual_seed(seed), **kw)
    model = resnet18(weights=ResNet18_Weights.DEFAULT)
    model.fc = nn.Linear(model.fc.in_features, cfg["num_classes"])
    model = model.to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
    scaler = torch.amp.GradScaler("cuda")
    loss_fn = nn.CrossEntropyLoss()

    history, t0 = [], time.time()
    for epoch in range(1, epochs + 1):
        model.train()
        total = 0.0
        for x, y in train_loader:
            x, y = x.to(device, non_blocking=True), y.to(device, non_blocking=True)
            opt.zero_grad(set_to_none=True)
            with torch.autocast("cuda", dtype=torch.float16):
                loss = loss_fn(model(x), y)
            scaler.scale(loss).backward()
            scaler.step(opt)
            scaler.update()
            total += loss.item() * x.size(0)
        sched.step()
        history.append({"epoch": epoch, "train_loss": total / len(train_ds)})
        print(f"  epoch {epoch}/{epochs}  loss={history[-1]['train_loss']:.4f}  ({time.time() - t0:.0f}s)", flush=True)

    out = {"train_time_sec": time.time() - t0, "history": history}
    for name, ds in eval_sets.items():
        loader = DataLoader(ds, shuffle=False, **kw)
        out[name] = metrics(*predict(model, loader, device), cfg["num_classes"])
    return out
