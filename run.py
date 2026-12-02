"""Runs the full study, or one step of it. Finished runs are skipped, so it can be resumed.

  python run.py all            # out-of-fold scoring, then E0-E3 x all seeds
  python run.py oof            # only the out-of-fold CGDA scoring
  python run.py exp E3 42      # one experiment and seed
  add --quick for a 1-epoch smoke test on a small subset (writes to results_quick/)
"""
import json
import sys
from pathlib import Path

import numpy as np
import yaml

from cgda.augment import budget_matched_p, cgda_probs, eval_transform, train_transform
from cgda.class_names import GTSRB_CLASSES
from cgda.data import CachedDataset, load_or_build_cache, load_samples, make_folds
from cgda.train import train_and_eval

QUICK = "--quick" in sys.argv
args = [a for a in sys.argv[1:] if a != "--quick"]
cfg = yaml.safe_load(open("config.yaml"))
RES = Path(cfg["results_dir"] + ("_quick" if QUICK else ""))
EPOCHS = 1 if QUICK else cfg["epochs"]


def load_data():
    train_s, test_s = load_samples(cfg["data_root"], "train"), load_samples(cfg["data_root"], "test")
    fold = make_folds(train_s, cfg["fold_file"], cfg["n_folds"], cfg["split_seed"])
    train_imgs, test_imgs = load_or_build_cache(train_s, test_s, cfg["cache_file"], cfg["img_size"])
    y_train = np.array([y for _, y in train_s]); y_test = np.array([y for _, y in test_s])
    if QUICK:  # small random subset, enough to check that everything runs
        keep = np.random.default_rng(0).permutation(len(y_train))[:4000]
        train_imgs, y_train, fold = train_imgs[keep], y_train[keep], fold[keep]
        test_imgs, y_test = test_imgs[:1000], y_test[:1000]
    return train_imgs, y_train, fold, test_imgs, y_test


def save(obj, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj))


def run_oof(data):
    """Train the baseline on 4 folds, predict the 5th, for every fold -> one confusion matrix
    in which every training image is predicted exactly once by a model that never saw its track."""
    out = RES / "cgda_probs.json"
    if out.exists():
        return json.loads(out.read_text())
    train_imgs, y, fold, _, _ = data
    C = np.zeros((cfg["num_classes"],) * 2, dtype=int)
    per_fold = []
    for k in range(cfg["n_folds"]):
        print(f"[OOF] fold {k + 1}/{cfg['n_folds']}", flush=True)
        tr, ho = fold != k, fold == k
        r = train_and_eval(cfg, CachedDataset(train_imgs[tr], y[tr], train_transform(cfg["p_base"], cfg["p_secondary"], cfg["img_size"])),
                           {"heldout": CachedDataset(train_imgs[ho], y[ho], eval_transform(cfg["img_size"]))},
                           cfg["oof_seed"], EPOCHS)
        C += np.array(r["heldout"]["confusion_matrix"])
        per_fold.append({"fold": k, "accuracy": r["heldout"]["accuracy"], "macro_f1": r["heldout"]["macro_f1"]})
    probs, raw, adj = cgda_probs(C, cfg["top_k"], cfg["p_base"], cfg["p_target"], cfg["shrink_k"])
    targeted = [int(c) for c in np.argsort(-adj)[:cfg["top_k"]]]
    result = {
        "oof_confusion_matrix": C.tolist(), "per_fold": per_fold,
        "raw_score": raw.tolist(), "adjusted_score": adj.tolist(), "probs": probs.tolist(),
        "targeted_classes": targeted, "targeted_names": [GTSRB_CLASSES[c] for c in targeted],
        "budget_matched_p": budget_matched_p(probs, y[fold != 0]),  # experiments train on folds 1-4
    }
    save(result, out)
    print("[OOF] targeted classes:", result["targeted_names"])
    print(f"[OOF] budget-matched p for E2 = {result['budget_matched_p']:.4f}")
    return result


def run_exp(data, guide, exp: str, seed: int):
    out = RES / "runs" / f"{exp}_seed{seed}.json"
    if out.exists():
        print(f"[skip] {out.name} exists")
        return
    train_imgs, y, fold, test_imgs, y_test = data
    size, ps = cfg["img_size"], cfg["p_secondary"]
    tf, ctf, extra = None, None, {}
    if exp == "E0":
        tf = train_transform(None, size=size)
    elif exp == "E1":
        tf = train_transform(cfg["p_base"], ps, size)
    elif exp == "E2":
        extra["uniform_p"] = guide["budget_matched_p"]
        tf = train_transform(guide["budget_matched_p"], ps, size)
    elif exp == "E3":
        ctf = {c: train_transform(p, ps, size) for c, p in enumerate(guide["probs"])}
    else:
        raise ValueError(exp)
    tr, va = fold != 0, fold == 0
    print(f"[{exp}] seed {seed}", flush=True)
    r = train_and_eval(cfg, CachedDataset(train_imgs[tr], y[tr], tf, ctf),
                       {"val": CachedDataset(train_imgs[va], y[va], eval_transform(size)),
                        "test": CachedDataset(test_imgs, y_test, eval_transform(size))},
                       seed, EPOCHS)
    save({"experiment": exp, "seed": seed, "epochs": EPOCHS, **extra, **r}, out)
    print(f"[{exp}] seed {seed}: test acc={r['test']['accuracy']:.4f}  macro-F1={r['test']['macro_f1']:.4f}  ({r['train_time_sec']:.0f}s)")


if __name__ == "__main__":
    cmd = args[0] if args else "all"
    data = load_data()
    guide = run_oof(data)
    if cmd == "exp":
        run_exp(data, guide, args[1], int(args[2]))
    elif cmd == "all":
        seeds = cfg["seeds"][:1] if QUICK else cfg["seeds"]
        for s in seeds:  # seed by seed, so finished seeds can already be compared in pairs
            for exp in cfg["experiments"]:
                run_exp(data, guide, exp, s)
