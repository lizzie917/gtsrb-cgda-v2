# Confusion-Guided Data Augmentation (CGDA) on GTSRB, version 2

Tests whether giving more augmentation to the traffic-sign classes a classifier confuses improves
recognition, compared with spreading the same amount of augmentation evenly.

## What changed from version 1
- **Out-of-fold class scores.** The baseline is trained 5 times, each time predicting one held-out
  track-aware fold, so every training image is scored once by a model that never saw its sign.
  Version 1 scored classes from one validation fold, where 10 classes had only one physical sign.
- **E0, a no-augmentation reference**, so the amount of augmentation can be compared (0% vs 50% vs E2).
- **5 seeds** instead of 3.
- **Pre-specified primary comparison:** E3 vs E2 on test macro-F1 and on test recall of the targeted classes.

## Experiments
| | Rotation and brightness/contrast | Blur and perspective |
|---|---|---|
| E0 | none | none |
| E1 | 50% for every class | 30% |
| E2 | budget-matched p for every class (same total as E3) | 30% |
| E3 | 75% for the 10 most confused classes, 50% for the rest | 30% |

Shared: ResNet18 (ImageNet weights), 64×64 input, AdamW (lr 1e-4, wd 1e-4), cosine schedule over
12 epochs, batch 64, cross-entropy, mixed precision, last-epoch evaluation on the official test set.

## Run on Kaggle
1. New Notebook > File > Import Notebook > GitHub tab > `lizzie917/gtsrb-cgda-v2` > `kaggle_run.ipynb`.
2. Settings: Accelerator **GPU T4**, Internet **On**.
3. Run the cells in order (smoke test, full study, results), or Save Version > Save & Run All.

`python run.py all` is resumable: finished runs in `results/runs/` are skipped.

## Files
- `run.py` - out-of-fold scoring and all training runs
- `analyze.py` - tables (`results/summary.md`) and figures (`results/figures/`)
- `cgda/data.py` - GTSRB loading, track-aware folds, image cache
- `cgda/augment.py` - augmentation pipelines and the CGDA probability rule
- `cgda/train.py` - one training run and its metrics
- `config.yaml` - every setting in one place
