# Detection_and_quantification_of_confounders_pre_deployment

Code and results for the MS thesis *Pre-deployment Detection and Quantification of Mayer-wave Reliance in CNN Predictions Using Synthetic fNIRS Data and Post Hoc DeepSHAP Analysis* (University of Georgia, 2026).

A 1D CNN is trained to detect a hemodynamic response (HRF) in synthetic fNIRS signals contaminated by Mayer waves, across a 3 × 5 grid of HRF and Mayer amplitudes and three training seeds (42, 43, 44). DeepSHAP attributions are scored against the known HRF/Mayer decomposition of every window.

## Pipeline (run in this order)

| Step | Notebook | Output |
|---|---|---|
| 1. Unit HRF kernel | `HRF.ipynb` | `hrf/` |
| 2. Unit Mayer-wave bank | `mayer_waves.ipynb` | `mayer/` |
| 3. Amplitude scaling | `HRF_amplitude.ipynb`, `myer_waves_amp.ipynb` | `hrf_amplitude/`, `mayer_amplitude/` |
| 4. Compose HRF + Mayer | `compose_mayer_HRF.ipynb` | `composed/` |
| 5. Window extraction and labels | `trainable_data_no_noise.ipynb` | `trainable_data/` |
| 6. Training (seeds 42 / 43 / 44) | `train_1_2_HRF_0.2_1_mayer.ipynb`, `train_det_2.ipynb`, `train_det_3.ipynb` | `splits/`, `results_det*/`, `analysis_det*/` |
| 7. Performance across seeds | `analysis_det/NN_metrics.ipynb` | `performance_across_seeds.csv` |
| 8. DeepSHAP (Mayer-only baseline) | `SHAP_HRF.ipynb`, `SHAP_HRF_2.ipynb`, `SHAP_HRF_3.ipynb` | `SHAP_MAYER_BASE_LINE_det*/` |
| 9. Per-window attribution metrics | `metrics.ipynb`, `metrics_det_2.ipynb`, `metrics_det_3.ipynb` | `localization_metrics_det_{1,2,3}/` |
| 10. Cell-level aggregation, AUC correlations | `aggregation_metrics.ipynb` | `aggregated_model_summary_det_*.csv`, `auc_correlations.csv` |
| 11. True-negative control and AL+ over all HRF-present windows | `gap_analysis.ipynb` | `gap_analysis/` |
| 12. Segment deletion (faithfulness) | `ablation.ipynb` | `gap_analysis/ablation/` |

`res.ipynb`, `verification_dump.txt` and `number_checklist.md` cross-check the numbers reported in the thesis.

## Not included in this repository

These files are excluded by `.gitignore` because of their size. Re-running the pipeline above rebuilds them.

- Synthetic data tensors: `hrf/`, `mayer/`, `hrf_amplitude/`, `mayer_amplitude/`, `composed/`, `trainable_data/` (about 4 GB)
- Trained weights (`results_det*/*/best_model.pt`) and DeepSHAP maps (`SHAP_MAYER_BASE_LINE_det*/*/shap_results.pt`)
- Cached arrays from the deletion tests (`*.npz`)

The recording-level splits (`splits/`), the test predictions (`test_results.pt`) and the training logs (`training_log.pt`) for all 45 models are included.
