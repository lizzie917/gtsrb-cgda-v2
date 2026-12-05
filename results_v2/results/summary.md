# Results (5 seeds: [7, 42, 99, 123, 2026])

E2 uses p = 0.5194. Targeted classes (E3): End of no passing (>3.5t), Speed limit (20km/h), End of no passing, Dangerous curve left, Turn left ahead, Beware of ice/snow, Roundabout mandatory, Vehicles >3.5t prohibited, Go straight or left, End of all speed/passing limits.
Hardest 5 classes (lowest out-of-fold recall): Speed limit (20km/h), End of no passing (>3.5t), Dangerous curve left, Turn left ahead, Vehicles >3.5t prohibited.

## Mean ± SD over seeds (%)

| Experiment | Test accuracy | Test macro-F1 | Test macro-recall | Recall, 10 targeted classes | Recall, 5 hardest classes |
|---|---|---|---|---|---|
| E0 - No augmentation | 93.84 ± 0.31 | 89.25 ± 0.60 | 88.74 ± 0.69 | 79.98 ± 1.54 | 78.28 ± 5.59 |
| E1 - Baseline | 96.40 ± 0.24 | 93.58 ± 0.69 | 93.86 ± 0.73 | 90.45 ± 2.47 | 95.44 ± 2.40 |
| E2 - Uniform augmentation | 96.21 ± 0.29 | 93.56 ± 0.80 | 93.82 ± 0.93 | 89.74 ± 1.70 | 93.72 ± 2.36 |
| E3 - CGDA | 96.33 ± 0.36 | 93.51 ± 0.81 | 93.71 ± 1.06 | 90.27 ± 2.69 | 95.35 ± 1.52 |

## Paired differences across seeds (B − A, points)

| Comparison | Type | Metric | Mean Δ | Seeds where B > A | p (paired t) |
|---|---|---|---|---|---|
| E3 − E2 | secondary | Test accuracy | +0.12 | 3/5 | 0.477 |
| E3 − E2 | primary | Test macro-F1 | -0.05 | 2/5 | 0.856 |
| E3 − E2 | secondary | Test macro-recall | -0.12 | 2/5 | 0.686 |
| E3 − E2 | primary | Recall, 10 targeted classes | +0.53 | 2/5 | 0.434 |
| E3 − E2 | secondary | Recall, 5 hardest classes | +1.63 | 4/5 | 0.146 |
| E3 − E1 | secondary | Test accuracy | -0.07 | 2/5 | 0.408 |
| E3 − E1 | secondary | Test macro-F1 | -0.07 | 1/5 | 0.736 |
| E3 − E1 | secondary | Test macro-recall | -0.16 | 1/5 | 0.452 |
| E3 − E1 | secondary | Recall, 10 targeted classes | -0.17 | 2/5 | 0.804 |
| E3 − E1 | secondary | Recall, 5 hardest classes | -0.08 | 3/5 | 0.888 |
| E2 − E1 | secondary | Test accuracy | -0.19 | 1/5 | 0.093 |
| E2 − E1 | secondary | Test macro-F1 | -0.02 | 3/5 | 0.886 |
| E2 − E1 | secondary | Test macro-recall | -0.04 | 2/5 | 0.865 |
| E2 − E1 | secondary | Recall, 10 targeted classes | -0.70 | 1/5 | 0.404 |
| E2 − E1 | secondary | Recall, 5 hardest classes | -1.72 | 2/5 | 0.207 |
| E1 − E0 | secondary | Test accuracy | +2.56 | 5/5 | 0.000 |
| E1 − E0 | secondary | Test macro-F1 | +4.33 | 5/5 | 0.000 |
| E1 − E0 | secondary | Test macro-recall | +5.12 | 5/5 | 0.000 |
| E1 − E0 | secondary | Recall, 10 targeted classes | +10.47 | 5/5 | 0.001 |
| E1 − E0 | secondary | Recall, 5 hardest classes | +17.15 | 5/5 | 0.002 |
| E2 − E0 | secondary | Test accuracy | +2.37 | 5/5 | 0.000 |
| E2 − E0 | secondary | Test macro-F1 | +4.31 | 5/5 | 0.000 |
| E2 − E0 | secondary | Test macro-recall | +5.08 | 5/5 | 0.000 |
| E2 − E0 | secondary | Recall, 10 targeted classes | +9.77 | 5/5 | 0.000 |
| E2 − E0 | secondary | Recall, 5 hardest classes | +15.44 | 5/5 | 0.001 |
| E3 − E0 | secondary | Test accuracy | +2.49 | 5/5 | 0.001 |
| E3 − E0 | secondary | Test macro-F1 | +4.26 | 5/5 | 0.000 |
| E3 − E0 | secondary | Test macro-recall | +4.97 | 5/5 | 0.000 |
| E3 − E0 | secondary | Recall, 10 targeted classes | +10.30 | 5/5 | 0.000 |
| E3 − E0 | secondary | Recall, 5 hardest classes | +17.07 | 5/5 | 0.001 |

## How well does each difficulty ranking predict test difficulty? (Spearman ρ with E1 test 1 − F1)

- Out-of-fold (used by CGDA): mean 0.57 (per seed [0.59, 0.54, 0.62, 0.58, 0.52])
- Single validation fold: mean 0.54 (per seed [0.57, 0.52, 0.52, 0.61, 0.48])

## Test recall per targeted class (mean over seeds, %)

| Class | E0 | E1 | E2 | E3 |
|---|---|---|---|---|
| End of no passing (>3.5t) | 83.8 | 88.4 | 88.7 | 90.2 |
| Speed limit (20km/h) | 74.3 | 94.0 | 89.0 | 91.0 |
| End of no passing | 67.0 | 74.3 | 69.7 | 76.3 |
| Dangerous curve left | 50.0 | 99.0 | 96.0 | 99.7 |
| Turn left ahead | 91.8 | 98.7 | 99.3 | 99.3 |
| Beware of ice/snow | 65.5 | 69.7 | 72.9 | 69.2 |
| Roundabout mandatory | 82.2 | 86.9 | 88.2 | 85.1 |
| Vehicles >3.5t prohibited | 91.5 | 97.1 | 95.6 | 96.5 |
| Go straight or left | 96.0 | 98.7 | 98.3 | 96.7 |
| End of all speed/passing limits | 97.7 | 97.7 | 99.7 | 98.7 |
