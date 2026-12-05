# Tables

Generated from `results/` by `paper_figures_tables.ipynb` (5 seeds: [7, 42, 99, 123, 2026]).

## table1_augmentations

| Transformation | Setting | Probability |
|---|---|---|
| Rotation | ±10° | 50%, or 75% for targeted classes |
| Brightness/contrast | ±20% each | 50%, or 75% for targeted classes |
| Gaussian blur | 3×3, sigma 0.1 to 1.0 | 30% for all classes |
| Perspective | distortion 0.1 | 30% for all classes |

## table2_experiments

| Experiment | Augmentation probability |
|---|---|
| E0: No augmentation | None (resizing and normalization only) |
| E1: Baseline | 50% for every class |
| E2: Uniform | 51.9% for every class (p = 0.5194) |
| E3: CGDA | 75% for 10 targeted classes, 50% for the rest |

## table3_overall

| Experiment | Accuracy | Macro-F1 | Macro-recall | Recall, 10 targeted | Recall, 5 hardest |
|---|---|---|---|---|---|
| E0: No augmentation | 93.84 ± 0.31 | 89.25 ± 0.60 | 88.74 ± 0.69 | 79.98 ± 1.54 | 78.28 ± 5.59 |
| E1: Baseline | 96.40 ± 0.24 | 93.58 ± 0.69 | 93.86 ± 0.73 | 90.45 ± 2.47 | 95.44 ± 2.40 |
| E2: Uniform (matched) | 96.21 ± 0.29 | 93.56 ± 0.80 | 93.82 ± 0.93 | 89.74 ± 1.70 | 93.72 ± 2.36 |
| E3: CGDA | 96.33 ± 0.36 | 93.51 ± 0.81 | 93.71 ± 1.06 | 90.27 ± 2.69 | 95.35 ± 1.52 |

## table4_paired_tests

| Comparison | Metric | Type | Mean difference | Seeds where B higher | p (paired t) |
|---|---|---|---|---|---|
| E3 − E2 | Accuracy | secondary | 0.12 | 3/5 | 0.477 |
| E3 − E2 | Macro-F1 | main | -0.05 | 2/5 | 0.856 |
| E3 − E2 | Macro-recall | secondary | -0.12 | 2/5 | 0.686 |
| E3 − E2 | Recall, 10 targeted | main | 0.53 | 2/5 | 0.434 |
| E3 − E2 | Recall, 5 hardest | secondary | 1.63 | 4/5 | 0.146 |
| E3 − E1 | Accuracy | secondary | -0.07 | 2/5 | 0.408 |
| E3 − E1 | Macro-F1 | secondary | -0.07 | 1/5 | 0.736 |
| E3 − E1 | Macro-recall | secondary | -0.16 | 1/5 | 0.452 |
| E3 − E1 | Recall, 10 targeted | secondary | -0.17 | 2/5 | 0.804 |
| E3 − E1 | Recall, 5 hardest | secondary | -0.08 | 3/5 | 0.888 |
| E2 − E1 | Accuracy | secondary | -0.19 | 1/5 | 0.093 |
| E2 − E1 | Macro-F1 | secondary | -0.02 | 3/5 | 0.886 |
| E2 − E1 | Macro-recall | secondary | -0.04 | 2/5 | 0.865 |
| E2 − E1 | Recall, 10 targeted | secondary | -0.7 | 1/5 | 0.404 |
| E2 − E1 | Recall, 5 hardest | secondary | -1.72 | 2/5 | 0.207 |
| E3 − E0 | Accuracy | secondary | 2.49 | 5/5 | 0.001 |
| E3 − E0 | Macro-F1 | secondary | 4.26 | 5/5 | 0.0 |
| E3 − E0 | Macro-recall | secondary | 4.97 | 5/5 | 0.0 |
| E3 − E0 | Recall, 10 targeted | secondary | 10.3 | 5/5 | 0.0 |
| E3 − E0 | Recall, 5 hardest | secondary | 17.07 | 5/5 | 0.001 |
| E2 − E0 | Accuracy | secondary | 2.37 | 5/5 | 0.0 |
| E2 − E0 | Macro-F1 | secondary | 4.31 | 5/5 | 0.0 |
| E2 − E0 | Macro-recall | secondary | 5.08 | 5/5 | 0.0 |
| E2 − E0 | Recall, 10 targeted | secondary | 9.77 | 5/5 | 0.0 |
| E2 − E0 | Recall, 5 hardest | secondary | 15.44 | 5/5 | 0.001 |
| E1 − E0 | Accuracy | secondary | 2.56 | 5/5 | 0.0 |
| E1 − E0 | Macro-F1 | secondary | 4.33 | 5/5 | 0.0 |
| E1 − E0 | Macro-recall | secondary | 5.12 | 5/5 | 0.0 |
| E1 − E0 | Recall, 10 targeted | secondary | 10.47 | 5/5 | 0.001 |
| E1 − E0 | Recall, 5 hardest | secondary | 17.15 | 5/5 | 0.002 |

## table5_hardest5

| Class | Out-of-fold | E0 | E1 | E2 | E3 |
|---|---|---|---|---|---|
| Speed limit (20km/h) | 59.3 | 74.3 | 94.0 | 89.0 | 91.0 |
| End of no passing (>3.5t) | 60.6 | 83.8 | 88.4 | 88.7 | 90.2 |
| Dangerous curve left | 71.3 | 50.0 | 99.0 | 96.0 | 99.7 |
| Turn left ahead | 80.0 | 91.8 | 98.7 | 99.3 | 99.3 |
| Vehicles >3.5t prohibited | 82.0 | 91.5 | 97.1 | 95.6 | 96.5 |
| Mean | 70.6 | 78.28 | 95.44 | 93.72 | 95.35 |

## tableA1_per_seed

| Experiment | Seed | Test accuracy | Test macro-F1 | Test macro-recall | Val accuracy | Val macro-F1 | Val macro-recall |
|---|---|---|---|---|---|---|---|
| E0 | 7 | 93.66 | 88.46 | 87.87 | 92.6 | 81.79 | 81.53 |
| E0 | 42 | 93.67 | 89.15 | 88.42 | 91.99 | 80.72 | 79.91 |
| E0 | 99 | 94.38 | 89.76 | 89.5 | 90.96 | 78.4 | 78.04 |
| E0 | 123 | 93.66 | 88.94 | 88.51 | 92.68 | 81.51 | 80.89 |
| E0 | 2026 | 93.83 | 89.94 | 89.4 | 92.32 | 81.66 | 81.13 |
| E1 | 7 | 96.05 | 92.79 | 92.87 | 95.37 | 85.34 | 84.72 |
| E1 | 42 | 96.63 | 94.52 | 94.56 | 95.92 | 85.48 | 84.93 |
| E1 | 99 | 96.29 | 93.03 | 93.34 | 96.18 | 85.19 | 84.71 |
| E1 | 123 | 96.57 | 93.86 | 94.07 | 95.77 | 85.28 | 84.65 |
| E1 | 2026 | 96.47 | 93.71 | 94.47 | 96.65 | 86.53 | 86.1 |
| E2 | 7 | 95.87 | 92.51 | 92.43 | 95.58 | 85.87 | 85.23 |
| E2 | 42 | 96.67 | 94.72 | 94.94 | 96.12 | 86.04 | 85.9 |
| E2 | 99 | 96.2 | 93.4 | 93.82 | 95.32 | 84.52 | 84.07 |
| E2 | 123 | 96.09 | 93.38 | 93.64 | 95.62 | 84.61 | 84.15 |
| E2 | 2026 | 96.25 | 93.79 | 94.29 | 96.46 | 86.19 | 85.86 |
| E3 | 7 | 95.87 | 92.43 | 92.22 | 95.26 | 85.16 | 84.8 |
| E3 | 42 | 96.52 | 94.03 | 94.26 | 96.29 | 86.62 | 86.13 |
| E3 | 99 | 96.0 | 92.91 | 93.12 | 96.16 | 85.1 | 84.45 |
| E3 | 123 | 96.64 | 93.83 | 93.97 | 96.78 | 86.73 | 86.26 |
| E3 | 2026 | 96.61 | 94.36 | 94.96 | 96.14 | 85.74 | 85.29 |

## tableA2_targeted_recall

| Class | E0 | E1 | E2 | E3 | Best augmented |
|---|---|---|---|---|---|
| End of no passing (>3.5t) | 83.8 | 88.4 | 88.7 | 90.2 | E3 |
| Speed limit (20km/h) | 74.3 | 94.0 | 89.0 | 91.0 | E1 |
| End of no passing | 67.0 | 74.3 | 69.7 | 76.3 | E3 |
| Dangerous curve left | 50.0 | 99.0 | 96.0 | 99.7 | E3 |
| Turn left ahead | 91.8 | 98.7 | 99.3 | 99.3 | E2/E3 |
| Beware of ice/snow | 65.5 | 69.7 | 72.9 | 69.2 | E2 |
| Roundabout mandatory | 82.2 | 86.9 | 88.2 | 85.1 | E2 |
| Vehicles >3.5t prohibited | 91.5 | 97.1 | 95.6 | 96.5 | E1 |
| Go straight or left | 96.0 | 98.7 | 98.3 | 96.7 | E1 |
| End of all speed/passing limits | 97.7 | 97.7 | 99.7 | 98.7 | E2 |
| Mean | 79.98 | 90.45 | 89.74 | 90.27 |  |

## tableA3_confusion_scores

| Rank | Class | Images R_c | Out-of-fold recall | Score s_c | Adjusted score | Rank by raw score | Probability |
|---|---|---|---|---|---|---|---|
| 1 | End of no passing (>3.5t) | 180 | 60.6 | 0.359 | 0.286 | 1 | 0.75 |
| 2 | Speed limit (20km/h) | 150 | 59.3 | 0.27 | 0.212 | 2 | 0.75 |
| 3 | End of no passing | 180 | 85.6 | 0.222 | 0.183 | 3 | 0.75 |
| 4 | Dangerous curve left | 150 | 71.3 | 0.207 | 0.167 | 4 | 0.75 |
| 5 | Turn left ahead | 300 | 80.0 | 0.13 | 0.12 | 5 | 0.75 |
| 6 | Beware of ice/snow | 300 | 85.3 | 0.12 | 0.111 | 6 | 0.75 |
| 7 | Roundabout mandatory | 240 | 86.2 | 0.117 | 0.107 | 7 | 0.75 |
| 8 | Vehicles >3.5t prohibited | 300 | 82.0 | 0.107 | 0.1 | 9 | 0.75 |
| 9 | Go straight or left | 150 | 90.0 | 0.109 | 0.097 | 8 | 0.75 |
| 10 | End of all speed/passing limits | 180 | 86.1 | 0.096 | 0.089 | 10 | 0.75 |
| 11 | Dangerous curve right | 240 | 91.2 | 0.088 | 0.083 | 11 | 0.5 |
| 12 | Slippery road | 360 | 91.7 | 0.083 | 0.081 | 12 | 0.5 |
| 13 | Pedestrians | 180 | 89.4 | 0.08 | 0.076 | 13 | 0.5 |
| 14 | Road narrows on right | 180 | 90.0 | 0.072 | 0.07 | 14 | 0.5 |
| 15 | Bicycles crossing | 180 | 90.6 | 0.063 | 0.064 | 15 | 0.5 |
| 16 | Children crossing | 360 | 95.0 | 0.062 | 0.062 | 16 | 0.5 |
| 17 | Speed limit (80km/h) | 1260 | 97.8 | 0.062 | 0.062 | 17 | 0.5 |
| 18 | Right-of-way at intersection | 900 | 93.4 | 0.056 | 0.056 | 18 | 0.5 |
| 19 | Speed limit (30km/h) | 1500 | 94.6 | 0.052 | 0.052 | 19 | 0.5 |
| 20 | Speed limit (60km/h) | 960 | 92.4 | 0.051 | 0.052 | 20 | 0.5 |
| 21 | Traffic signals | 420 | 94.3 | 0.048 | 0.05 | 21 | 0.5 |
| 22 | Speed limit (50km/h) | 1500 | 96.4 | 0.045 | 0.045 | 22 | 0.5 |
| 23 | Double curve | 240 | 97.9 | 0.029 | 0.036 | 26 | 0.5 |
| 24 | Go straight or right | 270 | 97.8 | 0.029 | 0.036 | 25 | 0.5 |
| 25 | Speed limit (120km/h) | 960 | 95.7 | 0.034 | 0.036 | 23 | 0.5 |
| 26 | General caution | 810 | 99.1 | 0.032 | 0.034 | 24 | 0.5 |
| 27 | Wild animals crossing | 540 | 99.3 | 0.025 | 0.029 | 28 | 0.5 |
| 28 | Speed limit (100km/h) | 960 | 98.3 | 0.025 | 0.027 | 27 | 0.5 |
| 29 | Speed limit (70km/h) | 1320 | 98.5 | 0.024 | 0.026 | 29 | 0.5 |
| 30 | Road work | 1020 | 99.4 | 0.023 | 0.025 | 30 | 0.5 |
| 31 | Turn right ahead | 480 | 97.9 | 0.018 | 0.023 | 32 | 0.5 |
| 32 | No passing | 990 | 97.9 | 0.02 | 0.022 | 31 | 0.5 |
| 33 | Keep left | 210 | 99.0 | 0.01 | 0.022 | 36 | 0.5 |
| 34 | No passing (>3.5t) | 1350 | 99.5 | 0.014 | 0.016 | 33 | 0.5 |
| 35 | Ahead only | 810 | 99.9 | 0.012 | 0.015 | 34 | 0.5 |
| 36 | End of speed limit (80km/h) | 300 | 99.0 | 0.005 | 0.015 | 37 | 0.5 |
| 37 | Bumpy road | 270 | 100.0 | 0.004 | 0.015 | 38 | 0.5 |
| 38 | Keep right | 1380 | 99.9 | 0.01 | 0.013 | 35 | 0.5 |
| 39 | No vehicles | 420 | 99.8 | 0.001 | 0.009 | 41 | 0.5 |
| 40 | Stop | 540 | 100.0 | 0.0 | 0.007 | 43 | 0.5 |
| 41 | No entry | 750 | 99.9 | 0.001 | 0.005 | 42 | 0.5 |
| 42 | Priority road | 1410 | 99.8 | 0.003 | 0.005 | 39 | 0.5 |
| 43 | Yield | 1440 | 99.8 | 0.003 | 0.005 | 40 | 0.5 |

## tableA4_settings

| Setting | Value |
|---|---|
| Network | ResNet18, ImageNet-1K weights, new 512 -> 43 output layer |
| Input resolution | 64x64, ImageNet normalization |
| Split | Track-aware StratifiedGroupKFold, 5 folds, seed 42; fold 0 for validation |
| Out-of-fold scoring | E1 settings, seed 42, one run per held-out fold |
| CGDA | 1 - F1, adjustment k = 60, top 10 classes at 0.75, others at 0.5 |
| Blur and perspective | 0.3 in all augmented configurations |
| Loss | Unweighted cross-entropy |
| Optimizer | AdamW, learning rate 0.0001, weight decay 0.0001 |
| Schedule | Cosine decrease to 0 over 12 epochs |
| Batch size | 64 |
| Model selection | Last epoch |
| Seeds | 7, 42, 99, 123, 2026 |
| Time per run (s) | E0: 85, E1: 161, E2: 163, E3: 163 |

## class_changes_all_pairs

| Comparison | Class id | Class | Recall A | Recall B | Change |
|---|---|---|---|---|---|
| E1 − E0 | 0 | Speed limit (20km/h) | 74.3 | 94.0 | 19.67 |
| E1 − E0 | 1 | Speed limit (30km/h) | 96.2 | 98.6 | 2.39 |
| E1 − E0 | 2 | Speed limit (50km/h) | 97.4 | 98.9 | 1.52 |
| E1 − E0 | 3 | Speed limit (60km/h) | 90.4 | 95.4 | 4.98 |
| E1 − E0 | 4 | Speed limit (70km/h) | 95.2 | 96.1 | 0.94 |
| E1 − E0 | 5 | Speed limit (80km/h) | 91.0 | 94.4 | 3.43 |
| E1 − E0 | 6 | End of speed limit (80km/h) | 98.0 | 99.5 | 1.47 |
| E1 − E0 | 7 | Speed limit (100km/h) | 97.4 | 98.8 | 1.42 |
| E1 − E0 | 8 | Speed limit (120km/h) | 90.1 | 95.8 | 5.69 |
| E1 − E0 | 9 | No passing | 97.5 | 97.7 | 0.25 |
| E1 − E0 | 10 | No passing (>3.5t) | 99.6 | 99.7 | 0.15 |
| E1 − E0 | 11 | Right-of-way at intersection | 96.0 | 99.2 | 3.24 |
| E1 − E0 | 12 | Priority road | 99.5 | 99.7 | 0.23 |
| E1 − E0 | 13 | Yield | 99.7 | 99.7 | -0.03 |
| E1 − E0 | 14 | Stop | 97.9 | 98.6 | 0.74 |
| E1 − E0 | 15 | No vehicles | 99.4 | 99.5 | 0.1 |
| E1 − E0 | 16 | Vehicles >3.5t prohibited | 91.5 | 97.1 | 5.6 |
| E1 − E0 | 17 | No entry | 96.4 | 97.9 | 1.5 |
| E1 − E0 | 18 | General caution | 88.6 | 89.9 | 1.28 |
| E1 − E0 | 19 | Dangerous curve left | 50.0 | 99.0 | 49.0 |
| E1 − E0 | 20 | Dangerous curve right | 88.2 | 92.9 | 4.67 |
| E1 − E0 | 21 | Double curve | 72.2 | 77.8 | 5.56 |
| E1 − E0 | 22 | Bumpy road | 81.2 | 87.5 | 6.33 |
| E1 − E0 | 23 | Slippery road | 73.2 | 94.0 | 20.8 |
| E1 − E0 | 24 | Road narrows on right | 90.4 | 95.8 | 5.33 |
| E1 − E0 | 25 | Road work | 98.2 | 97.8 | -0.38 |
| E1 − E0 | 26 | Traffic signals | 92.6 | 96.3 | 3.78 |
| E1 − E0 | 27 | Pedestrians | 39.3 | 51.7 | 12.33 |
| E1 − E0 | 28 | Children crossing | 88.7 | 97.5 | 8.8 |
| E1 − E0 | 29 | Bicycles crossing | 92.7 | 98.4 | 5.78 |
| E1 − E0 | 30 | Beware of ice/snow | 65.5 | 69.7 | 4.27 |
| E1 − E0 | 31 | Wild animals crossing | 97.6 | 98.7 | 1.11 |
| E1 − E0 | 32 | End of all speed/passing limits | 97.7 | 97.7 | 0.0 |
| E1 − E0 | 33 | Turn right ahead | 94.8 | 96.9 | 2.1 |
| E1 − E0 | 34 | Turn left ahead | 91.8 | 98.7 | 6.83 |
| E1 − E0 | 35 | Ahead only | 93.3 | 95.6 | 2.31 |
| E1 − E0 | 36 | Go straight or right | 99.3 | 99.8 | 0.5 |
| E1 − E0 | 37 | Go straight or left | 96.0 | 98.7 | 2.67 |
| E1 − E0 | 38 | Keep right | 97.3 | 96.5 | -0.81 |
| E1 − E0 | 39 | Keep left | 86.9 | 94.9 | 8.0 |
| E1 − E0 | 40 | Roundabout mandatory | 82.2 | 86.9 | 4.67 |
| E1 − E0 | 41 | End of no passing | 67.0 | 74.3 | 7.33 |
| E1 − E0 | 42 | End of no passing (>3.5t) | 83.8 | 88.4 | 4.67 |
| E2 − E0 | 0 | Speed limit (20km/h) | 74.3 | 89.0 | 14.67 |
| E2 − E0 | 1 | Speed limit (30km/h) | 96.2 | 97.8 | 1.56 |
| E2 − E0 | 2 | Speed limit (50km/h) | 97.4 | 98.5 | 1.17 |
| E2 − E0 | 3 | Speed limit (60km/h) | 90.4 | 94.4 | 4.0 |
| E2 − E0 | 4 | Speed limit (70km/h) | 95.2 | 96.1 | 0.97 |
| E2 − E0 | 5 | Speed limit (80km/h) | 91.0 | 94.0 | 3.05 |
| E2 − E0 | 6 | End of speed limit (80km/h) | 98.0 | 99.9 | 1.87 |
| E2 − E0 | 7 | Speed limit (100km/h) | 97.4 | 99.0 | 1.6 |
| E2 − E0 | 8 | Speed limit (120km/h) | 90.1 | 96.1 | 6.0 |
| E2 − E0 | 9 | No passing | 97.5 | 97.7 | 0.21 |
| E2 − E0 | 10 | No passing (>3.5t) | 99.6 | 99.7 | 0.15 |
| E2 − E0 | 11 | Right-of-way at intersection | 96.0 | 99.1 | 3.1 |
| E2 − E0 | 12 | Priority road | 99.5 | 99.7 | 0.17 |
| E2 − E0 | 13 | Yield | 99.7 | 99.8 | 0.03 |
| E2 − E0 | 14 | Stop | 97.9 | 97.9 | -0.0 |
| E2 − E0 | 15 | No vehicles | 99.4 | 99.5 | 0.1 |
| E2 − E0 | 16 | Vehicles >3.5t prohibited | 91.5 | 95.6 | 4.13 |
| E2 − E0 | 17 | No entry | 96.4 | 97.8 | 1.33 |
| E2 − E0 | 18 | General caution | 88.6 | 87.3 | -1.28 |
| E2 − E0 | 19 | Dangerous curve left | 50.0 | 96.0 | 46.0 |
| E2 − E0 | 20 | Dangerous curve right | 88.2 | 94.9 | 6.67 |
| E2 − E0 | 21 | Double curve | 72.2 | 86.9 | 14.67 |
| E2 − E0 | 22 | Bumpy road | 81.2 | 88.5 | 7.33 |
| E2 − E0 | 23 | Slippery road | 73.2 | 93.1 | 19.87 |
| E2 − E0 | 24 | Road narrows on right | 90.4 | 92.0 | 1.56 |
| E2 − E0 | 25 | Road work | 98.2 | 96.5 | -1.71 |
| E2 − E0 | 26 | Traffic signals | 92.6 | 96.1 | 3.56 |
| E2 − E0 | 27 | Pedestrians | 39.3 | 63.0 | 23.67 |
| E2 − E0 | 28 | Children crossing | 88.7 | 94.0 | 5.33 |
| E2 − E0 | 29 | Bicycles crossing | 92.7 | 97.3 | 4.67 |
| E2 − E0 | 30 | Beware of ice/snow | 65.5 | 72.9 | 7.47 |
| E2 − E0 | 31 | Wild animals crossing | 97.6 | 98.5 | 0.89 |
| E2 − E0 | 32 | End of all speed/passing limits | 97.7 | 99.7 | 2.0 |
| E2 − E0 | 33 | Turn right ahead | 94.8 | 97.5 | 2.76 |
| E2 − E0 | 34 | Turn left ahead | 91.8 | 99.3 | 7.5 |
| E2 − E0 | 35 | Ahead only | 93.3 | 95.1 | 1.79 |
| E2 − E0 | 36 | Go straight or right | 99.3 | 99.7 | 0.33 |
| E2 − E0 | 37 | Go straight or left | 96.0 | 98.3 | 2.33 |
| E2 − E0 | 38 | Keep right | 97.3 | 97.6 | 0.26 |
| E2 − E0 | 39 | Keep left | 86.9 | 92.2 | 5.33 |
| E2 − E0 | 40 | Roundabout mandatory | 82.2 | 88.2 | 6.0 |
| E2 − E0 | 41 | End of no passing | 67.0 | 69.7 | 2.67 |
| E2 − E0 | 42 | End of no passing (>3.5t) | 83.8 | 88.7 | 4.89 |
| E3 − E0 | 0 | Speed limit (20km/h) | 74.3 | 91.0 | 16.67 |
| E3 − E0 | 1 | Speed limit (30km/h) | 96.2 | 98.6 | 2.39 |
| E3 − E0 | 2 | Speed limit (50km/h) | 97.4 | 98.3 | 0.93 |
| E3 − E0 | 3 | Speed limit (60km/h) | 90.4 | 94.8 | 4.4 |
| E3 − E0 | 4 | Speed limit (70km/h) | 95.2 | 96.7 | 1.55 |
| E3 − E0 | 5 | Speed limit (80km/h) | 91.0 | 93.8 | 2.89 |
| E3 − E0 | 6 | End of speed limit (80km/h) | 98.0 | 99.6 | 1.6 |
| E3 − E0 | 7 | Speed limit (100km/h) | 97.4 | 99.0 | 1.64 |
| E3 − E0 | 8 | Speed limit (120km/h) | 90.1 | 96.9 | 6.84 |
| E3 − E0 | 9 | No passing | 97.5 | 97.7 | 0.21 |
| E3 − E0 | 10 | No passing (>3.5t) | 99.6 | 99.8 | 0.27 |
| E3 − E0 | 11 | Right-of-way at intersection | 96.0 | 98.9 | 2.86 |
| E3 − E0 | 12 | Priority road | 99.5 | 99.7 | 0.23 |
| E3 − E0 | 13 | Yield | 99.7 | 99.6 | -0.08 |
| E3 − E0 | 14 | Stop | 97.9 | 98.6 | 0.74 |
| E3 − E0 | 15 | No vehicles | 99.4 | 98.7 | -0.76 |
| E3 − E0 | 16 | Vehicles >3.5t prohibited | 91.5 | 96.5 | 5.07 |
| E3 − E0 | 17 | No entry | 96.4 | 98.2 | 1.72 |
| E3 − E0 | 18 | General caution | 88.6 | 88.4 | -0.26 |
| E3 − E0 | 19 | Dangerous curve left | 50.0 | 99.7 | 49.67 |
| E3 − E0 | 20 | Dangerous curve right | 88.2 | 93.1 | 4.89 |
| E3 − E0 | 21 | Double curve | 72.2 | 86.0 | 13.78 |
| E3 − E0 | 22 | Bumpy road | 81.2 | 81.8 | 0.67 |
| E3 − E0 | 23 | Slippery road | 73.2 | 94.5 | 21.33 |
| E3 − E0 | 24 | Road narrows on right | 90.4 | 95.8 | 5.33 |
| E3 − E0 | 25 | Road work | 98.2 | 98.1 | -0.12 |
| E3 − E0 | 26 | Traffic signals | 92.6 | 96.4 | 3.89 |
| E3 − E0 | 27 | Pedestrians | 39.3 | 48.7 | 9.33 |
| E3 − E0 | 28 | Children crossing | 88.7 | 96.3 | 7.6 |
| E3 − E0 | 29 | Bicycles crossing | 92.7 | 98.9 | 6.22 |
| E3 − E0 | 30 | Beware of ice/snow | 65.5 | 69.2 | 3.73 |
| E3 − E0 | 31 | Wild animals crossing | 97.6 | 98.1 | 0.44 |
| E3 − E0 | 32 | End of all speed/passing limits | 97.7 | 98.7 | 1.0 |
| E3 − E0 | 33 | Turn right ahead | 94.8 | 97.8 | 3.05 |
| E3 − E0 | 34 | Turn left ahead | 91.8 | 99.3 | 7.5 |
| E3 − E0 | 35 | Ahead only | 93.3 | 95.0 | 1.64 |
| E3 − E0 | 36 | Go straight or right | 99.3 | 99.7 | 0.33 |
| E3 − E0 | 37 | Go straight or left | 96.0 | 96.7 | 0.67 |
| E3 − E0 | 38 | Keep right | 97.3 | 97.4 | 0.12 |
| E3 − E0 | 39 | Keep left | 86.9 | 91.8 | 4.89 |
| E3 − E0 | 40 | Roundabout mandatory | 82.2 | 85.1 | 2.89 |
| E3 − E0 | 41 | End of no passing | 67.0 | 76.3 | 9.33 |
| E3 − E0 | 42 | End of no passing (>3.5t) | 83.8 | 90.2 | 6.44 |
| E2 − E1 | 0 | Speed limit (20km/h) | 94.0 | 89.0 | -5.0 |
| E2 − E1 | 1 | Speed limit (30km/h) | 98.6 | 97.8 | -0.83 |
| E2 − E1 | 2 | Speed limit (50km/h) | 98.9 | 98.5 | -0.35 |
| E2 − E1 | 3 | Speed limit (60km/h) | 95.4 | 94.4 | -0.98 |
| E2 − E1 | 4 | Speed limit (70km/h) | 96.1 | 96.1 | 0.03 |
| E2 − E1 | 5 | Speed limit (80km/h) | 94.4 | 94.0 | -0.38 |
| E2 − E1 | 6 | End of speed limit (80km/h) | 99.5 | 99.9 | 0.4 |
| E2 − E1 | 7 | Speed limit (100km/h) | 98.8 | 99.0 | 0.18 |
| E2 − E1 | 8 | Speed limit (120km/h) | 95.8 | 96.1 | 0.31 |
| E2 − E1 | 9 | No passing | 97.7 | 97.7 | -0.04 |
| E2 − E1 | 10 | No passing (>3.5t) | 99.7 | 99.7 | -0.0 |
| E2 − E1 | 11 | Right-of-way at intersection | 99.2 | 99.1 | -0.14 |
| E2 − E1 | 12 | Priority road | 99.7 | 99.7 | -0.06 |
| E2 − E1 | 13 | Yield | 99.7 | 99.8 | 0.06 |
| E2 − E1 | 14 | Stop | 98.6 | 97.9 | -0.74 |
| E2 − E1 | 15 | No vehicles | 99.5 | 99.5 | 0.0 |
| E2 − E1 | 16 | Vehicles >3.5t prohibited | 97.1 | 95.6 | -1.47 |
| E2 − E1 | 17 | No entry | 97.9 | 97.8 | -0.17 |
| E2 − E1 | 18 | General caution | 89.9 | 87.3 | -2.56 |
| E2 − E1 | 19 | Dangerous curve left | 99.0 | 96.0 | -3.0 |
| E2 − E1 | 20 | Dangerous curve right | 92.9 | 94.9 | 2.0 |
| E2 − E1 | 21 | Double curve | 77.8 | 86.9 | 9.11 |
| E2 − E1 | 22 | Bumpy road | 87.5 | 88.5 | 1.0 |
| E2 − E1 | 23 | Slippery road | 94.0 | 93.1 | -0.93 |
| E2 − E1 | 24 | Road narrows on right | 95.8 | 92.0 | -3.78 |
| E2 − E1 | 25 | Road work | 97.8 | 96.5 | -1.33 |
| E2 − E1 | 26 | Traffic signals | 96.3 | 96.1 | -0.22 |
| E2 − E1 | 27 | Pedestrians | 51.7 | 63.0 | 11.33 |
| E2 − E1 | 28 | Children crossing | 97.5 | 94.0 | -3.47 |
| E2 − E1 | 29 | Bicycles crossing | 98.4 | 97.3 | -1.11 |
| E2 − E1 | 30 | Beware of ice/snow | 69.7 | 72.9 | 3.2 |
| E2 − E1 | 31 | Wild animals crossing | 98.7 | 98.5 | -0.22 |
| E2 − E1 | 32 | End of all speed/passing limits | 97.7 | 99.7 | 2.0 |
| E2 − E1 | 33 | Turn right ahead | 96.9 | 97.5 | 0.67 |
| E2 − E1 | 34 | Turn left ahead | 98.7 | 99.3 | 0.67 |
| E2 − E1 | 35 | Ahead only | 95.6 | 95.1 | -0.51 |
| E2 − E1 | 36 | Go straight or right | 99.8 | 99.7 | -0.17 |
| E2 − E1 | 37 | Go straight or left | 98.7 | 98.3 | -0.33 |
| E2 − E1 | 38 | Keep right | 96.5 | 97.6 | 1.07 |
| E2 − E1 | 39 | Keep left | 94.9 | 92.2 | -2.67 |
| E2 − E1 | 40 | Roundabout mandatory | 86.9 | 88.2 | 1.33 |
| E2 − E1 | 41 | End of no passing | 74.3 | 69.7 | -4.67 |
| E2 − E1 | 42 | End of no passing (>3.5t) | 88.4 | 88.7 | 0.22 |
| E3 − E1 | 0 | Speed limit (20km/h) | 94.0 | 91.0 | -3.0 |
| E3 − E1 | 1 | Speed limit (30km/h) | 98.6 | 98.6 | 0.0 |
| E3 − E1 | 2 | Speed limit (50km/h) | 98.9 | 98.3 | -0.59 |
| E3 − E1 | 3 | Speed limit (60km/h) | 95.4 | 94.8 | -0.58 |
| E3 − E1 | 4 | Speed limit (70km/h) | 96.1 | 96.7 | 0.61 |
| E3 − E1 | 5 | Speed limit (80km/h) | 94.4 | 93.8 | -0.54 |
| E3 − E1 | 6 | End of speed limit (80km/h) | 99.5 | 99.6 | 0.13 |
| E3 − E1 | 7 | Speed limit (100km/h) | 98.8 | 99.0 | 0.22 |
| E3 − E1 | 8 | Speed limit (120km/h) | 95.8 | 96.9 | 1.16 |
| E3 − E1 | 9 | No passing | 97.7 | 97.7 | -0.04 |
| E3 − E1 | 10 | No passing (>3.5t) | 99.7 | 99.8 | 0.12 |
| E3 − E1 | 11 | Right-of-way at intersection | 99.2 | 98.9 | -0.38 |
| E3 − E1 | 12 | Priority road | 99.7 | 99.7 | 0.0 |
| E3 − E1 | 13 | Yield | 99.7 | 99.6 | -0.06 |
| E3 − E1 | 14 | Stop | 98.6 | 98.6 | -0.0 |
| E3 − E1 | 15 | No vehicles | 99.5 | 98.7 | -0.86 |
| E3 − E1 | 16 | Vehicles >3.5t prohibited | 97.1 | 96.5 | -0.53 |
| E3 − E1 | 17 | No entry | 97.9 | 98.2 | 0.22 |
| E3 − E1 | 18 | General caution | 89.9 | 88.4 | -1.54 |
| E3 − E1 | 19 | Dangerous curve left | 99.0 | 99.7 | 0.67 |
| E3 − E1 | 20 | Dangerous curve right | 92.9 | 93.1 | 0.22 |
| E3 − E1 | 21 | Double curve | 77.8 | 86.0 | 8.22 |
| E3 − E1 | 22 | Bumpy road | 87.5 | 81.8 | -5.67 |
| E3 − E1 | 23 | Slippery road | 94.0 | 94.5 | 0.53 |
| E3 − E1 | 24 | Road narrows on right | 95.8 | 95.8 | 0.0 |
| E3 − E1 | 25 | Road work | 97.8 | 98.1 | 0.25 |
| E3 − E1 | 26 | Traffic signals | 96.3 | 96.4 | 0.11 |
| E3 − E1 | 27 | Pedestrians | 51.7 | 48.7 | -3.0 |
| E3 − E1 | 28 | Children crossing | 97.5 | 96.3 | -1.2 |
| E3 − E1 | 29 | Bicycles crossing | 98.4 | 98.9 | 0.44 |
| E3 − E1 | 30 | Beware of ice/snow | 69.7 | 69.2 | -0.53 |
| E3 − E1 | 31 | Wild animals crossing | 98.7 | 98.1 | -0.67 |
| E3 − E1 | 32 | End of all speed/passing limits | 97.7 | 98.7 | 1.0 |
| E3 − E1 | 33 | Turn right ahead | 96.9 | 97.8 | 0.95 |
| E3 − E1 | 34 | Turn left ahead | 98.7 | 99.3 | 0.67 |
| E3 − E1 | 35 | Ahead only | 95.6 | 95.0 | -0.67 |
| E3 − E1 | 36 | Go straight or right | 99.8 | 99.7 | -0.17 |
| E3 − E1 | 37 | Go straight or left | 98.7 | 96.7 | -2.0 |
| E3 − E1 | 38 | Keep right | 96.5 | 97.4 | 0.93 |
| E3 − E1 | 39 | Keep left | 94.9 | 91.8 | -3.11 |
| E3 − E1 | 40 | Roundabout mandatory | 86.9 | 85.1 | -1.78 |
| E3 − E1 | 41 | End of no passing | 74.3 | 76.3 | 2.0 |
| E3 − E1 | 42 | End of no passing (>3.5t) | 88.4 | 90.2 | 1.78 |
| E3 − E2 | 0 | Speed limit (20km/h) | 89.0 | 91.0 | 2.0 |
| E3 − E2 | 1 | Speed limit (30km/h) | 97.8 | 98.6 | 0.83 |
| E3 − E2 | 2 | Speed limit (50km/h) | 98.5 | 98.3 | -0.24 |
| E3 − E2 | 3 | Speed limit (60km/h) | 94.4 | 94.8 | 0.4 |
| E3 − E2 | 4 | Speed limit (70km/h) | 96.1 | 96.7 | 0.58 |
| E3 − E2 | 5 | Speed limit (80km/h) | 94.0 | 93.8 | -0.16 |
| E3 − E2 | 6 | End of speed limit (80km/h) | 99.9 | 99.6 | -0.27 |
| E3 − E2 | 7 | Speed limit (100km/h) | 99.0 | 99.0 | 0.04 |
| E3 − E2 | 8 | Speed limit (120km/h) | 96.1 | 96.9 | 0.84 |
| E3 − E2 | 9 | No passing | 97.7 | 97.7 | 0.0 |
| E3 − E2 | 10 | No passing (>3.5t) | 99.7 | 99.8 | 0.12 |
| E3 − E2 | 11 | Right-of-way at intersection | 99.1 | 98.9 | -0.24 |
| E3 − E2 | 12 | Priority road | 99.7 | 99.7 | 0.06 |
| E3 − E2 | 13 | Yield | 99.8 | 99.6 | -0.11 |
| E3 − E2 | 14 | Stop | 97.9 | 98.6 | 0.74 |
| E3 − E2 | 15 | No vehicles | 99.5 | 98.7 | -0.86 |
| E3 − E2 | 16 | Vehicles >3.5t prohibited | 95.6 | 96.5 | 0.93 |
| E3 − E2 | 17 | No entry | 97.8 | 98.2 | 0.39 |
| E3 − E2 | 18 | General caution | 87.3 | 88.4 | 1.03 |
| E3 − E2 | 19 | Dangerous curve left | 96.0 | 99.7 | 3.67 |
| E3 − E2 | 20 | Dangerous curve right | 94.9 | 93.1 | -1.78 |
| E3 − E2 | 21 | Double curve | 86.9 | 86.0 | -0.89 |
| E3 − E2 | 22 | Bumpy road | 88.5 | 81.8 | -6.67 |
| E3 − E2 | 23 | Slippery road | 93.1 | 94.5 | 1.47 |
| E3 − E2 | 24 | Road narrows on right | 92.0 | 95.8 | 3.78 |
| E3 − E2 | 25 | Road work | 96.5 | 98.1 | 1.58 |
| E3 − E2 | 26 | Traffic signals | 96.1 | 96.4 | 0.33 |
| E3 − E2 | 27 | Pedestrians | 63.0 | 48.7 | -14.33 |
| E3 − E2 | 28 | Children crossing | 94.0 | 96.3 | 2.27 |
| E3 − E2 | 29 | Bicycles crossing | 97.3 | 98.9 | 1.56 |
| E3 − E2 | 30 | Beware of ice/snow | 72.9 | 69.2 | -3.73 |
| E3 − E2 | 31 | Wild animals crossing | 98.5 | 98.1 | -0.44 |
| E3 − E2 | 32 | End of all speed/passing limits | 99.7 | 98.7 | -1.0 |
| E3 − E2 | 33 | Turn right ahead | 97.5 | 97.8 | 0.29 |
| E3 − E2 | 34 | Turn left ahead | 99.3 | 99.3 | -0.0 |
| E3 − E2 | 35 | Ahead only | 95.1 | 95.0 | -0.15 |
| E3 − E2 | 36 | Go straight or right | 99.7 | 99.7 | 0.0 |
| E3 − E2 | 37 | Go straight or left | 98.3 | 96.7 | -1.67 |
| E3 − E2 | 38 | Keep right | 97.6 | 97.4 | -0.14 |
| E3 − E2 | 39 | Keep left | 92.2 | 91.8 | -0.44 |
| E3 − E2 | 40 | Roundabout mandatory | 88.2 | 85.1 | -3.11 |
| E3 − E2 | 41 | End of no passing | 69.7 | 76.3 | 6.67 |
| E3 − E2 | 42 | End of no passing (>3.5t) | 88.7 | 90.2 | 1.56 |

## class_changes_summary

| Comparison | Classes improved | Classes worse | Spearman (recall A, change) | Largest gain | Gain | Largest loss | Loss | Recall A of largest loss |
|---|---|---|---|---|---|---|---|---|
| E1 − E0 | 39 | 3 | -0.86 | Dangerous curve left | 49.0 | Keep right | -0.81 | 97.3 |
| E2 − E0 | 40 | 3 | -0.83 | Dangerous curve left | 46.0 | Road work | -1.71 | 98.2 |
| E3 − E0 | 39 | 4 | -0.78 | Dangerous curve left | 49.67 | No vehicles | -0.76 | 99.4 |
| E2 − E1 | 17 | 26 | -0.09 | Pedestrians | 11.33 | Speed limit (20km/h) | -5.0 | 94.0 |
| E3 − E1 | 21 | 21 | 0.06 | Double curve | 8.22 | Bumpy road | -5.67 | 87.5 |
| E3 − E2 | 23 | 19 | -0.12 | End of no passing | 6.67 | Pedestrians | -14.33 | 63.0 |

## disagreements

| Pair | Seed | Test images with different predictions |
|---|---|---|
| E1 vs E0 | 7 | 699 |
| E1 vs E0 | 42 | 681 |
| E1 vs E0 | 99 | 601 |
| E1 vs E0 | 123 | 677 |
| E1 vs E0 | 2026 | 704 |
| E2 vs E0 | 7 | 683 |
| E2 vs E0 | 42 | 704 |
| E2 vs E0 | 99 | 620 |
| E2 vs E0 | 123 | 688 |
| E2 vs E0 | 2026 | 720 |
| E3 vs E0 | 7 | 685 |
| E3 vs E0 | 42 | 697 |
| E3 vs E0 | 99 | 615 |
| E3 vs E0 | 123 | 683 |
| E3 vs E0 | 2026 | 683 |
| E2 vs E1 | 7 | 409 |
| E2 vs E1 | 42 | 373 |
| E2 vs E1 | 99 | 430 |
| E2 vs E1 | 123 | 437 |
| E2 vs E1 | 2026 | 436 |
| E3 vs E1 | 7 | 406 |
| E3 vs E1 | 42 | 391 |
| E3 vs E1 | 99 | 368 |
| E3 vs E1 | 123 | 350 |
| E3 vs E1 | 2026 | 392 |
| E3 vs E2 | 7 | 429 |
| E3 vs E2 | 42 | 388 |
| E3 vs E2 | 99 | 426 |
| E3 vs E2 | 123 | 453 |
| E3 vs E2 | 2026 | 396 |

## oof_fold_models

| Held-out fold | Accuracy | Macro-F1 |
|---|---|---|
| 0 | 95.92 | 85.48 |
| 1 | 97.12 | 93.54 |
| 2 | 96.48 | 91.75 |
| 3 | 96.12 | 86.55 |
| 4 | 94.97 | 85.37 |

## seed_spread

| Experiment | SD, 10 targeted | SD, 5 hardest |
|---|---|---|
| E0: No augmentation | 1.54 | 5.59 |
| E1: Baseline | 2.47 | 2.4 |
| E2: Uniform (matched) | 1.7 | 2.36 |
| E3: CGDA | 2.69 | 1.52 |

## spearman_difficulty

| Experiment | Seed | rho, out-of-fold | rho, single validation fold |
|---|---|---|---|
| E0 | 7 | 0.698 | 0.55 |
| E0 | 42 | 0.733 | 0.631 |
| E0 | 99 | 0.706 | 0.663 |
| E0 | 123 | 0.64 | 0.627 |
| E0 | 2026 | 0.66 | 0.509 |
| E1 | 7 | 0.59 | 0.571 |
| E1 | 42 | 0.543 | 0.517 |
| E1 | 99 | 0.621 | 0.524 |
| E1 | 123 | 0.577 | 0.613 |
| E1 | 2026 | 0.52 | 0.479 |
| E2 | 7 | 0.622 | 0.471 |
| E2 | 42 | 0.636 | 0.592 |
| E2 | 99 | 0.756 | 0.424 |
| E2 | 123 | 0.601 | 0.59 |
| E2 | 2026 | 0.554 | 0.508 |
| E3 | 7 | 0.598 | 0.418 |
| E3 | 42 | 0.59 | 0.496 |
| E3 | 99 | 0.683 | 0.598 |
| E3 | 123 | 0.523 | 0.543 |
| E3 | 2026 | 0.6 | 0.592 |

## test_errors

| Experiment | Seed | Test errors |
|---|---|---|
| E0 | 7 | 801 |
| E0 | 42 | 799 |
| E0 | 99 | 710 |
| E0 | 123 | 801 |
| E0 | 2026 | 779 |
| E1 | 7 | 499 |
| E1 | 42 | 425 |
| E1 | 99 | 469 |
| E1 | 123 | 433 |
| E1 | 2026 | 446 |
| E2 | 7 | 522 |
| E2 | 42 | 421 |
| E2 | 99 | 480 |
| E2 | 123 | 494 |
| E2 | 2026 | 474 |
| E3 | 7 | 521 |
| E3 | 42 | 440 |
| E3 | 99 | 505 |
| E3 | 123 | 424 |
| E3 | 2026 | 428 |

## test_hardest5

| Experiment | Rank | Class | Test recall | Out-of-fold recall | In OOF hardest 5 | Targeted |
|---|---|---|---|---|---|---|
| E0 | 1 | Pedestrians | 39.3 | 89.4 | False | False |
| E0 | 2 | Dangerous curve left | 50.0 | 71.3 | True | True |
| E0 | 3 | Beware of ice/snow | 65.5 | 85.3 | False | True |
| E0 | 4 | End of no passing | 67.0 | 85.6 | False | True |
| E0 | 5 | Double curve | 72.2 | 97.9 | False | False |
| E1 | 1 | Pedestrians | 51.7 | 89.4 | False | False |
| E1 | 2 | Beware of ice/snow | 69.7 | 85.3 | False | True |
| E1 | 3 | End of no passing | 74.3 | 85.6 | False | True |
| E1 | 4 | Double curve | 77.8 | 97.9 | False | False |
| E1 | 5 | Roundabout mandatory | 86.9 | 86.2 | False | True |
| E2 | 1 | Pedestrians | 63.0 | 89.4 | False | False |
| E2 | 2 | End of no passing | 69.7 | 85.6 | False | True |
| E2 | 3 | Beware of ice/snow | 72.9 | 85.3 | False | True |
| E2 | 4 | Double curve | 86.9 | 97.9 | False | False |
| E2 | 5 | General caution | 87.3 | 99.1 | False | False |
| E3 | 1 | Pedestrians | 48.7 | 89.4 | False | False |
| E3 | 2 | Beware of ice/snow | 69.2 | 85.3 | False | True |
| E3 | 3 | End of no passing | 76.3 | 85.6 | False | True |
| E3 | 4 | Bumpy road | 81.8 | 100.0 | False | False |
| E3 | 5 | Roundabout mandatory | 85.1 | 86.2 | False | True |
