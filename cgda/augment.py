"""Augmentation pipelines and the CGDA probability rule."""
import numpy as np
import torchvision.transforms as T

MEAN = [0.485, 0.456, 0.406]  # ImageNet statistics, for the pretrained backbone
STD = [0.229, 0.224, 0.225]


def eval_transform(size: int = 64):
    return T.Compose([T.Resize((size, size)), T.ToTensor(), T.Normalize(MEAN, STD)])


def train_transform(p, p_sec: float = 0.30, size: int = 64):
    """p = probability of rotation and of brightness/contrast; p=None gives no augmentation (E0).
    No flips: they change the meaning of directional signs."""
    if p is None:
        return eval_transform(size)
    return T.Compose([
        T.Resize((size, size)),
        T.RandomApply([T.RandomRotation(10)], p=p),
        T.RandomApply([T.ColorJitter(brightness=0.2, contrast=0.2)], p=p),
        T.RandomApply([T.GaussianBlur(3, sigma=(0.1, 1.0))], p=p_sec),
        T.RandomPerspective(distortion_scale=0.1, p=p_sec),
        T.ToTensor(),
        T.Normalize(MEAN, STD),
    ])


def confusion_scores(C: np.ndarray, k: float = 60.0):
    """Per-class 1 - F1 from a confusion matrix, then shrunk toward the mean by support.
    Returns (raw, adjusted)."""
    tp, r, p = np.diag(C), C.sum(1), C.sum(0)
    raw = 1 - 2 * tp / np.maximum(r + p, 1)
    adj = (r * raw + k * raw.mean()) / (r + k)
    return raw, adj


def cgda_probs(C: np.ndarray, top_k: int, p_base: float, p_target: float, k: float = 60.0):
    """Top-k classes by adjusted score get p_target; all others keep p_base."""
    raw, adj = confusion_scores(C, k)
    probs = np.full(len(adj), p_base)
    probs[np.argsort(-adj)[:top_k]] = p_target
    return probs, raw, adj


def budget_matched_p(probs: np.ndarray, train_labels) -> float:
    """E2's single probability: the CGDA probability averaged over training images."""
    return float(np.mean(probs[np.asarray(train_labels)]))
