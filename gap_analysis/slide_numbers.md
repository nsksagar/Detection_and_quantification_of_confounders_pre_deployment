# Slide numbers

All values are read directly from the CSVs named under each table. Rounded to 3 decimals, except the very small p-values in table 2a, which use scientific notation.

## 1. Coupling by HRF row

Source: `gap_analysis/coupling_by_row.csv`. Window-level Mayer-coupling ρ, averaged over the 5 Mayer cells of each row, then over the 3 seeds. Brackets show the min–max across seeds.

| HRF row | TN mean ρ [min, max] | FP mean ρ [min, max] | FP − TN [min, max] | Cells FP > TN, seed 42 / 43 / 44 (of 5) |
|---|---|---|---|---|
| Weak [0.1,1.0] | +0.354 [+0.229, +0.419] | +0.403 [+0.249, +0.510] | +0.049 [+0.020, +0.091] | 3 / 5 / 5 |
| Moderate [1.0,2.0] | +0.022 [+0.016, +0.028] | +0.143 [+0.121, +0.165] | +0.121 [+0.099, +0.138] | 5 / 5 / 5 |
| Strong [2.0,3.0] | -0.026 [-0.028, -0.023] | +0.038 [+0.033, +0.042] | +0.064 [+0.060, +0.070] | 4 / 4 / 4 |

## 2. AL+ on all HRF windows: Spearman correlation with AUC

Source: `gap_analysis/alplus_auc_correlations.csv`.

### 2a. Across all 15 cells (scipy p-values)

| Seed | Mean AL+, TP-only | Mean AL+, TP+FN | Below-chance fraction, TP-only | Below-chance fraction, TP+FN |
|---|---|---|---|---|
| 42 | +0.982 (p = 8.2e-11) | +0.993 (p = 2.2e-13) | -0.971 (p = 1.7e-09) | -0.996 (p = 2.4e-15) |
| 43 | +0.964 (p = 7.1e-09) | +0.982 (p = 8.2e-11) | -0.971 (p = 1.7e-09) | -0.982 (p = 8.2e-11) |
| 44 | +0.979 (p = 2.6e-10) | +0.996 (p = 2.4e-15) | -0.971 (p = 1.7e-09) | -0.989 (p = 3.0e-12) |

### 2b. Within each HRF row (5 cells; exact permutation p, smallest possible 2/120 = 0.017)

| Seed | HRF row | Mean AL+, TP-only | Mean AL+, TP+FN | Below-chance fraction, TP-only | Below-chance fraction, TP+FN |
|---|---|---|---|---|---|
| 42 | Weak [0.1,1.0] | +0.900 (p = 0.083) | +0.900 (p = 0.083) | -0.900 (p = 0.083) | -0.900 (p = 0.083) |
| 42 | Moderate [1.0,2.0] | +1.000 (p = 0.017) | +1.000 (p = 0.017) | -1.000 (p = 0.017) | -1.000 (p = 0.017) |
| 42 | Strong [2.0,3.0] | +0.900 (p = 0.083) | +1.000 (p = 0.017) | -0.900 (p = 0.083) | -1.000 (p = 0.017) |
| 43 | Weak [0.1,1.0] | +0.900 (p = 0.083) | +0.900 (p = 0.083) | -0.900 (p = 0.083) | -0.900 (p = 0.083) |
| 43 | Moderate [1.0,2.0] | +1.000 (p = 0.017) | +0.900 (p = 0.083) | -1.000 (p = 0.017) | -1.000 (p = 0.017) |
| 43 | Strong [2.0,3.0] | +0.900 (p = 0.083) | +1.000 (p = 0.017) | -0.900 (p = 0.083) | -0.900 (p = 0.083) |
| 44 | Weak [0.1,1.0] | +1.000 (p = 0.017) | +1.000 (p = 0.017) | -1.000 (p = 0.017) | -1.000 (p = 0.017) |
| 44 | Moderate [1.0,2.0] | +1.000 (p = 0.017) | +1.000 (p = 0.017) | -1.000 (p = 0.017) | -0.900 (p = 0.083) |
| 44 | Strong [2.0,3.0] | +0.900 (p = 0.083) | +1.000 (p = 0.017) | -0.900 (p = 0.083) | -1.000 (p = 0.017) |

## 3. Headline cells

Source: `gap_analysis/headline_cells.csv`.

| Cell | Seed | Below-chance fraction, TP-only (n) | Below-chance fraction, TP+FN (n) | Mean AL+, TP-only | Mean AL+, TP+FN |
|---|---|---|---|---|---|
| HRF[0.1,1.0] × M[3.0,4.0] | 42 | 0.424 (1709) | 0.414 (2633) | 0.996 | 1.011 |
| HRF[0.1,1.0] × M[3.0,4.0] | 43 | 0.333 (1663) | 0.371 (2633) | 1.038 | 1.030 |
| HRF[0.1,1.0] × M[3.0,4.0] | 44 | 0.352 (1678) | 0.367 (2633) | 1.032 | 1.033 |
| HRF[0.1,1.0] × M[4.0,4.3] | 42 | 0.385 (1422) | 0.398 (2646) | 1.001 | 1.019 |
| HRF[0.1,1.0] × M[4.0,4.3] | 43 | 0.332 (1793) | 0.351 (2646) | 1.039 | 1.042 |
| HRF[0.1,1.0] × M[4.0,4.3] | 44 | 0.319 (1648) | 0.350 (2646) | 1.040 | 1.044 |

## 4. TP coupling by localization (within-cell values)

Source: `gap_analysis/tp_coupling_by_localization.csv`, `cellavg_*` and `n_cells_*` columns. Mean Mayer-coupling ρ with each cell weighted equally. (a) = TP with AL+ < 1; (b) = TP with AL+ ≥ 1. TP ρ uses outside-mask samples; TN ρ uses all 300.

| HRF row | Seeds | (a) AL+ < 1 | (b) AL+ ≥ 1 | TN | Cells (a) > (b) |
|---|---|---|---|---|---|
| Weak [0.1,1.0] | all 3 | +0.396 | +0.340 | +0.354 | 15/15 |
| Moderate [1.0,2.0] | all 3 | +0.136 | +0.149 | +0.022 | 4/15 |
| Strong [2.0,3.0] | all 3 | +0.052 | +0.047 | -0.026 | 10/15 |
| Weak [0.1,1.0] | 42 | +0.250 | +0.213 | +0.229 | 5/5 |
| Weak [0.1,1.0] | 43 | +0.493 | +0.429 | +0.419 | 5/5 |
| Weak [0.1,1.0] | 44 | +0.445 | +0.377 | +0.414 | 5/5 |
| Moderate [1.0,2.0] | 42 | +0.121 | +0.136 | +0.021 | 2/5 |
| Moderate [1.0,2.0] | 43 | +0.133 | +0.142 | +0.016 | 1/5 |
| Moderate [1.0,2.0] | 44 | +0.153 | +0.169 | +0.028 | 1/5 |
| Strong [2.0,3.0] | 42 | +0.048 | +0.046 | -0.028 | 3/5 |
| Strong [2.0,3.0] | 43 | +0.054 | +0.051 | -0.023 | 3/5 |
| Strong [2.0,3.0] | 44 | +0.055 | +0.044 | -0.027 | 4/5 |

## 5. Segment deletion (real Mayer background fill)

Sources: `gap_analysis/ablation/segment/segment_summary.csv` and `sanity_by_shap_sign.csv`. k = segments removed out of 10. Linear interpolation failed the sanity check and is excluded.

### 5a. True positives flipped to HRF-absent (median across 45 models)

| k | TOP | RANDOM | BOTTOM |
|---|---|---|---|
| 1 | 0.199 | 0.087 | 0.014 |
| 2 | 0.546 | 0.115 | 0.017 |
| 3 | 0.706 | 0.174 | 0.021 |

### 5b. Models where TOP beats RANDOM

One-sided Wilcoxon on per-window logit change, p < 0.05, with a negative median TOP − RANDOM difference.

| Windows | k | All (of 45) | Weak (of 15) | Moderate (of 15) | Strong (of 15) |
|---|---|---|---|---|---|
| TP | 1 | 31 | 12 | 10 | 9 |
| TP | 2 | 45 | 15 | 15 | 15 |
| TP | 3 | 45 | 15 | 15 | 15 |
| FP | 1 | 28 | 12 | 10 | 6 |
| FP | 2 | 41 | 15 | 12 | 14 |
| FP | 3 | 44 | 15 | 15 | 14 |

### 5c. False positives flipped to HRF-absent at k = 3 (median across the row's 15 models)

| HRF row | TOP | RANDOM |
|---|---|---|
| Weak [0.1,1.0] | 0.778 | 0.216 |
| Moderate [1.0,2.0] | 0.818 | 0.291 |
| Strong [2.0,3.0] | 0.717 | 0.283 |

### 5d. Sanity-check rates: fraction of logits that go up (k = 1 RANDOM, TP windows)

Median [min, max] across models. The positive-SHAP column is the off-distribution rate.

| HRF row | Models | Share +SHAP segments | Share −SHAP segments | Up when +SHAP removed | Up when −SHAP removed | All segments |
|---|---|---|---|---|---|---|
| Weak [0.1,1.0] | 15 | 0.614 | 0.386 | 0.124 [0.036, 0.312] | 0.293 [0.140, 0.436] | 0.211 |
| Moderate [1.0,2.0] | 15 | 0.663 | 0.337 | 0.117 [0.059, 0.372] | 0.244 [0.129, 0.447] | 0.157 |
| Strong [2.0,3.0] | 15 | 0.635 | 0.365 | 0.257 [0.109, 0.449] | 0.347 [0.214, 0.470] | 0.296 |
| Overall | 45 | 0.642 | 0.358 | 0.140 [0.036, 0.449] | 0.293 [0.129, 0.470] | 0.218 |
