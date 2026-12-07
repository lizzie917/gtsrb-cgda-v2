# Confusion-Guided Data Augmentation for Traffic Sign Classification

MATH 282.1 final project by Atasha Adrienne Garcia, Lizzie Annika Montemayor, and Emrick James Panganiban (Ateneo de Manila University).

## What this project is about

Most training setups apply data augmentation with the same probability to every class, even though augmentation is known to help some classes more than others. We wanted to know whether a model would do better if the classes it finds hardest were augmented more often. We call this idea Confusion-Guided Data Augmentation, or CGDA, and we tested it on the German Traffic Sign Recognition Benchmark (GTSRB).

The idea works in three steps. First, we train a baseline model five times, and each time it predicts the one fold of training images it did not see. This way, every training image gets a prediction from a model that never saw that physical sign. Second, we score each class by one minus its F1-score, which goes up when a class is missed and also when other classes are mistaken for it, and we adjust the score slightly for classes with few images. Third, the ten classes with the highest scores get rotated and brightness/contrast-adjusted 75% of the time, while every other class stays at 50%.

To check whether the targeting itself matters, we compared four setups, each trained with five seeds (7, 42, 99, 123, and 2026):

- **E0** uses no augmentation at all.
- **E1** is the usual baseline, with 50% for every class.
- **E2** uses 52% for every class. This gives the same total amount of augmentation as CGDA, just spread evenly. The number is close to 50% because the ten targeted classes are only about 8% of the training images.
- **E3** is CGDA.

The comparison we cared about most, and fixed before running anything, was E3 against E2. Since they use the same total amount of augmentation, any difference between them comes from *where* it is placed.

## What we found

Here are the test results (mean ± standard deviation over five seeds):

| | Accuracy | Macro-F1 | Recall, 10 targeted classes | Recall, 5 hardest classes |
|---|---|---|---|---|
| E0: No augmentation | 93.84 ± 0.31 | 89.25 ± 0.60 | 79.98 ± 1.54 | 78.28 ± 5.59 |
| E1: Baseline | 96.40 ± 0.24 | 93.58 ± 0.69 | 90.45 ± 2.47 | 95.44 ± 2.40 |
| E2: Uniform | 96.21 ± 0.29 | 93.56 ± 0.80 | 89.74 ± 1.70 | 93.72 ± 2.36 |
| E3: CGDA | 96.33 ± 0.36 | 93.51 ± 0.81 | 90.27 ± 2.69 | 95.35 ± 1.52 |

Augmentation itself helped a lot. Compared with no augmentation, the baseline raised macro-F1 by 4.3 points and recall on the five hardest classes by 17.2 points, and this happened in all five seeds (p ≤ 0.002). It also helped 39 of the 43 classes, and the classes that were hardest without augmentation gained the most. For example, *Dangerous curve left* went from 50% to 99% recall.

Targeting, on the other hand, did not add anything we could measure. Against the matched uniform setup, CGDA changed macro-F1 by −0.05 points (p = 0.86) and recall on its targeted classes by +0.53 points (p = 0.43). It was slightly ahead on the five hardest classes (+1.6 points, in four of five seeds), but that was not significant (p = 0.15), and the plain baseline reached the same level anyway.

We think there are three main reasons for this. The first is that the classes that are hardest during training are not the same ones that are hardest on the test set. The out-of-fold ranking only had a Spearman correlation of 0.57 with test difficulty, and *Pedestrians*, the hardest test class at about 52% recall, was never targeted. The second is that the targeted classes make up only about 8% of the training images, so the change is small to begin with. The third is that results move around a lot between seeds. Two augmented models trained with the same seed disagree on 350 to 453 test images, which is about as many as each one gets wrong.

## What's in the repo

The main script is `run.py`. It does the out-of-fold class scoring first and then trains all four setups with every seed, and it skips runs that are already finished, so you can restart it if it gets cut off. `analyze.py` writes a quick summary (`results/summary.md`) and two overview charts. `paper_figures_tables.ipynb` makes every figure and table that appears in the paper. `kaggle_run.ipynb` is the notebook we actually used on Kaggle. All the settings (epochs, probabilities, seeds, and so on) are in `config.yaml`.

The code itself lives in the `cgda/` folder. `data.py` downloads GTSRB, builds the track-aware split, and keeps the resized images in memory. `augment.py` has the augmentation pipelines and the CGDA probability rule. `train.py` handles one training run, and `class_names.py` just lists the 43 sign names.

## Running it yourself

The easiest way is Kaggle, since it gives you a free GPU and you don't have to install anything. Sign in and verify your phone number, which Kaggle needs before it turns on GPU and internet access. Then go to **Create → New Notebook → File → Import Notebook → GitHub**, type `lizzie917/gtsrb-cgda-v2`, and pick `kaggle_run.ipynb`. In the settings panel on the right, set the accelerator to **GPU T4** and turn **Internet** on.

After that, run the cells in order. The smoke test only takes about 3 minutes and just checks that everything works, so don't read anything into its scores. The full study takes about an hour (5 scoring runs plus 20 experiment runs). The last cell zips everything into `results_v2.zip`, which you can download from the Output panel. If the session disconnects, just run the full study cell again and it will pick up where it stopped.

If you have your own NVIDIA GPU, you can run it locally instead:

```bash
git clone https://github.com/lizzie917/gtsrb-cgda-v2.git
cd gtsrb-cgda-v2
pip install -r requirements.txt

python run.py all --quick     # optional smoke test, saved to results_quick/
python run.py all             # full study, saved to results/
python analyze.py             # quick summary tables and charts
```

GTSRB (about 280 MB) downloads automatically the first time. You can also run pieces on their own, such as `python run.py oof` for just the class scoring or `python run.py exp E3 42` for one setup with one seed.

To get the paper's figures and tables, open `paper_figures_tables.ipynb` (in Jupyter, Colab, or Kaggle) from the repo folder after the results are in, and run all the cells. It only needs the `results/` folder and `config.yaml`.

## Where the results go

Everything ends up in `results/`. `folds.json` records which of the five folds each training image belongs to. `cgda_probs.json` has the out-of-fold confusion matrix, the class scores, the ten targeted classes, and E2's matched probability. Each run gets its own file in `runs/` with its training history, validation and test scores, and every test prediction.

The `figures/` folder has the charts from the paper plus the same chart for every other comparison. `targeted_recall.png` shows recall on the ten targeted classes for all four setups. The `gain_vs_difficulty_*.png` files show how much each class changed between two setups, and `oof_vs_test_*.png` compares out-of-fold and test recall for the twelve most confused classes. The `tables/` folder has every table as a CSV file, plus `all_tables.md`, which puts them all on one page.

## A few details

We used the GTSRB version that comes with `torchvision`, which has 26,640 training images and the official 12,630 test images across 43 classes. Each physical sign shows up as a track of about 30 nearly identical frames, so we kept whole tracks together when making the five folds. Otherwise, the same sign could end up in both training and validation. Fold 0 is used for validation (21,300 training and 5,340 validation images).

Images are resized once to 64×64 and normalized with ImageNet statistics. The augmentations are rotation (±10°), brightness and contrast (±20%), Gaussian blur (3×3, σ from 0.1 to 1.0), and perspective (distortion 0.1). CGDA only changes how often rotation and brightness/contrast are applied. Blur and perspective stay at 30% everywhere so the small numbers on speed limit signs stay readable, and we skip flips because they turn *Keep left* into *Keep right*.

The model is a ResNet18 pretrained on ImageNet. It's trained with cross-entropy loss, AdamW (learning rate 1e-4, weight decay 1e-4), a batch size of 64, and a cosine learning rate schedule over 12 epochs with mixed precision, and we evaluate the model from the last epoch. On a Kaggle T4, a run takes about 85 seconds without augmentation and about 160 seconds with it.

One thing to keep in mind is that GPU training with mixed precision is not perfectly repeatable, so rerunning can shift individual numbers by around 0.1 to 0.3 points. That's still much smaller than the differences between seeds.

## References

- J. Stallkamp, M. Schlipsing, J. Salmen, and C. Igel, "The German Traffic Sign Recognition Benchmark: A multi-class classification competition," *IJCNN*, 2011.
- C. Shorten and T. M. Khoshgoftaar, "A survey on image data augmentation for deep learning," *Journal of Big Data*, 2019.
- R. Balestriero, L. Bottou, and Y. LeCun, "The effects of regularization and data augmentation are class dependent," *NeurIPS*, 2022.
- P. Kirichenko et al., "Understanding the detrimental class-level effects of data augmentation," *NeurIPS*, 2023.
- J. Yoo and S. Kang, "Class-adaptive data augmentation for image classification," *IEEE Access*, 2023.
- K. He, X. Zhang, S. Ren, and J. Sun, "Deep residual learning for image recognition," *CVPR*, 2016.

The full reference list is in the paper.
