# Confusion-Guided Data Augmentation (CGDA) for Traffic Sign Classification

**MATH 282.1 Final Project** · Atasha Garcia, Lizzie Montemayor, Emrick Panganiban

## Summary

Data augmentation is usually applied with the same strength to every class, even though its effect differs from class to class. This project tests whether giving **more augmentation to the classes a model confuses most** improves traffic sign classification on the German Traffic Sign Recognition Benchmark (GTSRB).

We call this approach **Confusion-Guided Data Augmentation (CGDA)**:
1. A baseline model is trained 5 times, each time predicting one held-out fold, so every training image is predicted once by a model that never saw that physical sign.
2. Each class is scored by how often it is missed or mistaken for another class (1 − F1), adjusted for classes with few images.
3. The 10 most confused classes are augmented 75% of the time; all other classes stay at 50%.

We compared four experiments, each with 5 random seeds:

| Experiment | Rotation and brightness/contrast probability |
|---|---|
| E0: No augmentation | None |
| E1: Baseline | 50% for every class |
| E2: Uniform augmentation | 52% for every class (same total amount as E3) |
| E3: CGDA | 75% for the 10 most confused classes, 50% for the rest |

**Main findings (test set, mean ± SD over 5 seeds):**

| Experiment | Accuracy | Macro-F1 | Recall, 5 hardest classes |
|---|---|---|---|
| E0: No augmentation | 93.84 ± 0.31 | 89.25 ± 0.60 | 78.28 ± 5.59 |
| E1: Baseline | 96.40 ± 0.24 | 93.58 ± 0.69 | 95.44 ± 2.40 |
| E2: Uniform augmentation | 96.21 ± 0.29 | 93.56 ± 0.80 | 93.72 ± 2.36 |
| E3: CGDA | 96.33 ± 0.36 | 93.51 ± 0.81 | 95.35 ± 1.52 |

- **Augmentation helps a lot, especially for the hardest classes.** Compared with no augmentation, the baseline improved macro-F1 by 4.3 points and recall on the 5 hardest classes by 17.2 points, in all 5 seeds (p ≤ 0.002).
- **Targeting the confused classes did not add a measurable benefit.** In the pre-specified comparison, CGDA vs. uniform augmentation changed macro-F1 by −0.05 points (p = 0.86) and recall on the targeted classes by +0.53 points (p = 0.43).
- **The likely reasons:** the classes that are hardest during training are not the same ones that are hardest on the test set, the targeted classes make up only about 8% of the training images, and results vary noticeably between random seeds.

## Repository contents

| File | Purpose |
|---|---|
| `run.py` | Runs the whole study: out-of-fold class scoring, then E0–E3 × all seeds. Resumable. |
| `analyze.py` | Builds the summary tables (`results/summary.md`) and figures (`results/figures/`). |
| `kaggle_run.ipynb` | Ready-to-run Kaggle notebook (smoke test, full study, results). |
| `config.yaml` | Every setting in one place (epochs, probabilities, seeds, and so on). |
| `cgda/data.py` | GTSRB download, track-aware 5-fold split, in-memory image cache. |
| `cgda/augment.py` | Augmentation pipelines and the CGDA probability rule. |
| `cgda/train.py` | One training run (ResNet18) and its metrics. |
| `cgda/class_names.py` | Names of the 43 GTSRB classes. |
| `requirements.txt` | Python packages needed. |

## How to reproduce

### Option A: Kaggle (recommended, free GPU, nothing to install)

1. Sign in at [kaggle.com](https://www.kaggle.com) and verify your phone number. Kaggle requires this for GPU and internet access.
2. Go to **Create → New Notebook → File → Import Notebook → GitHub** and enter `lizzie917/gtsrb-cgda-v2`. Select `kaggle_run.ipynb`.
3. In the right-hand **Settings** panel, set **Accelerator: GPU T4** and **Internet: On**.
4. Run the cells in order:
   - **Smoke test** (about 3 minutes): 1 epoch on a small subset, only to check that everything works. Its scores are meaningless.
   - **Full study** (about 60 minutes): 5 out-of-fold scoring runs, then 20 experiment runs.
   - **Results:** shows the tables and figures.
   - **Last cell:** packs everything into `results_v2.zip`. Download it from the **Output** panel.

   To run in the background instead, use **Save Version → Save & Run All (Commit)**.

If the session disconnects, run the "Full study" cell again. Finished runs are skipped automatically.

### Option B: Your own machine (needs an NVIDIA GPU)

```bash
git clone https://github.com/lizzie917/gtsrb-cgda-v2.git
cd gtsrb-cgda-v2
pip install -r requirements.txt

python run.py all --quick     # optional smoke test (results_quick/)
python run.py all             # full study (results/)
python analyze.py             # tables and figures
```

GTSRB (about 280 MB) is downloaded automatically on the first run.

### Running only part of the study

```bash
python run.py oof             # only the out-of-fold class scoring
python run.py exp E3 42       # one experiment (E0, E1, E2 or E3) with one seed
```

## Outputs

| Path | Contents |
|---|---|
| `results/folds.json` | Fold number (0–4) of each training image |
| `results/cgda_probs.json` | Out-of-fold confusion matrix, class scores, targeted classes, E2's probability |
| `results/runs/E*_seed*.json` | One file per run: training history, validation and test metrics, per-image test predictions |
| `results/summary.md`, `summary.json` | Mean ± SD tables, paired tests, ranking quality |
| `results/figures/` | `overview.png` and `targeted_recall.png` |

## Method details

- **Data:** GTSRB via `torchvision` (26,640 training images, 12,630 official test images, 43 classes).
- **Track-aware split:** each physical sign appears as a *track* of about 30 nearly identical frames. Whole tracks are kept together and divided into 5 folds, so the same sign never appears in two folds. Fold 0 is the validation set (21,300 training / 5,340 validation images).
- **Preprocessing:** images are resized once to 64×64 (bilinear), kept in memory, and normalized with ImageNet statistics.
- **Augmentation operators:** rotation (±10°), brightness/contrast (±20%), Gaussian blur (3×3, σ 0.1–1.0), and perspective (scale 0.1). CGDA changes only the probability of rotation and brightness/contrast; blur and perspective stay at 30%. No flips, because they change the meaning of directional signs.
- **Model and training:** ResNet18 pretrained on ImageNet, cross-entropy loss, AdamW (learning rate 1e-4, weight decay 1e-4), batch size 64, cosine schedule over 12 epochs, mixed precision. The model after the last epoch is evaluated.
- **Seeds:** 7, 42, 99, 123, 2026.
- **Primary comparison (fixed before running):** E3 vs. E2 on test macro-F1 and on recall of the targeted classes, using paired t-tests across seeds.

All settings can be changed in `config.yaml`.

## Notes on reproducibility

- Runs are seeded, but GPU training with mixed precision is not bit-for-bit deterministic, so re-running can change individual results slightly (typically 0.1 to 0.3 points). The differences between seeds (±0.3 to 1.0 points) are much larger than this.
- On a Kaggle T4, a run takes about 85 seconds without augmentation and about 160 seconds with it.

## References

1. J. Stallkamp, M. Schlipsing, J. Salmen, and C. Igel, "The German Traffic Sign Recognition Benchmark: A multi-class classification competition," *IJCNN*, 2011.
2. P. Kirichenko et al., "Understanding the detrimental class-level effects of data augmentation," *NeurIPS*, 2023.
3. J. Yoo and S. Kang, "Class-adaptive data augmentation for image classification," *IEEE Access*, vol. 11, 2023.
4. K. He, X. Zhang, S. Ren, and J. Sun, "Deep residual learning for image recognition," *CVPR*, 2016.
