"""GTSRB loading, track-aware folds, and an in-memory image cache."""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from sklearn.model_selection import StratifiedGroupKFold
from torch.utils.data import Dataset
from torchvision.datasets import GTSRB


def load_samples(root: str, split: str) -> list:
    """List of (image_path, class_id); split is 'train' or 'test'."""
    ds = GTSRB(root=root, split=split, download=True)
    return [(str(p), int(y)) for p, y in ds._samples]


def make_folds(samples: list, fold_file: str, n_folds: int = 5, seed: int = 42) -> np.ndarray:
    """Fold id (0..n_folds-1) per training image, split by physical-sign track."""
    fold_file = Path(fold_file)
    if fold_file.exists():
        return np.array(json.loads(fold_file.read_text())["fold"])
    labels = np.array([y for _, y in samples])
    # Filenames are <track>_<frame>.ppm and track ids restart per class, so group = class + track.
    groups = np.array([f"{y}_{Path(p).stem.split('_')[0]}" for p, y in samples])
    fold = np.full(len(samples), -1)
    sgkf = StratifiedGroupKFold(n_splits=n_folds, shuffle=True, random_state=seed)
    for k, (_, idx) in enumerate(sgkf.split(np.zeros(len(samples)), labels, groups)):
        fold[idx] = k
    for k in range(n_folds):  # no track may appear in two folds
        assert not set(groups[fold == k]) & set(groups[fold != k]), "Track leakage"
    fold_file.parent.mkdir(parents=True, exist_ok=True)
    fold_file.write_text(json.dumps({"fold": fold.tolist()}))
    return fold


def load_or_build_cache(train_samples: list, test_samples: list, cache_file: str, size: int = 64):
    """uint8 arrays (N, size, size, 3); decoded and resized once (bilinear, as T.Resize on PIL)."""
    cache_file = Path(cache_file)
    if cache_file.exists():
        d = np.load(cache_file)
        return d["train"], d["test"]
    load = lambda s: np.stack([np.asarray(Image.open(p).convert("RGB").resize((size, size), Image.BILINEAR)) for p, _ in s])
    print("Building image cache (one time only)...")
    train, test = load(train_samples), load(test_samples)
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    np.savez(cache_file, train=train, test=test)
    return train, test


class CachedDataset(Dataset):
    """Images from RAM; optional per-class transforms (used by CGDA)."""

    def __init__(self, imgs, labels, transform=None, class_transforms=None):
        self.imgs, self.labels = imgs, [int(y) for y in labels]
        self.transform, self.class_transforms = transform, class_transforms

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        img, y = Image.fromarray(self.imgs[i]), self.labels[i]
        tf = self.class_transforms[y] if self.class_transforms else self.transform
        return tf(img), y
