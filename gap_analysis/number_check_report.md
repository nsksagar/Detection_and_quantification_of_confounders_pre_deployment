# Number check: Part A of number_checklist.md

Every Part A line, checked against the data. Values were recomputed from the files by a script, not copied by hand. Rounding counts as MATCH only when the slide value is the correct rounding of the data value.

Status key: **MATCH** · **MISMATCH** · **NOT FOUND** · **LIT** (cites a paper; skipped) · **N/A** (no data result on the line: date, outline item, caption, label, definition, reasoning or future work).

Counts: MATCH 183 · MISMATCH 0 · NOT FOUND 0 · LIT 38 · N/A 30 (total 251 lines).

## MISMATCH and NOT FOUND

None remain after the deck corrections below. Lines 70/79, 154 and 168 were the earlier NOT FOUND and MISMATCH lines.


## Corrections applied in the deck

Speaker-note corrections for slides 9, 10, 11, 13, 16, 18, 21 confirmed present in the .pptx on 2026-11-02 (checked outside the PDF).

| Slide | Line as checked | Earlier finding | Correction | Status now |
|---|---|---|---|---|
| 9 | (notes) HRF windows are phase-balanced (7,000 per phase) because an earlier version had 47% tail windows and only 6% peak windows. | NOT FOUND: 47% / 6% is not in any data file. | now 'about 48% / 6%'. | **MATCH** |
| 10 | (notes) HRF windows are phase-balanced, 7,000 per phase, because uniform offsets gave 47% weak tail windows and only 6% peak windows. | NOT FOUND: 47% / 6% is not in any data file. | now 'about 48% / 6%'. | **MATCH** |
| 11 | (notes) Loss is BCE with logits, Adam at 1e-3 with weight decay 1e-3, LR halved on plateau, up to 50 epochs, early stop after 10. | MATCH with caveat: early stopping never triggered. | notes now say 50 epochs and that early stopping never triggered. | **MATCH** |
| 13 | (slide) All 5,600 test windows of all 45 models. Additivity checked: median residual ≤ 0.16%. | MATCH with caveat: the built-in additivity check raised in 2 of 3 cells. | notes now mention that SHAP's built-in additivity check raised in 2 of 3 cells. | **MATCH** |
| 16 | (notes) Even at the strongest HRF row, false positives rise from about 55 to about 480–505. | MISMATCH: seed 44 is 460, not 480–505. | now 460–505. | **MATCH** |
| 18 | (notes) Mean AL+ in that cell is close to chance (0.996–1.038), but the mean hides the spread, because AL is right-skewed. | MISMATCH: AL+ is not right-skewed in this cell. | skew wording fixed. | **MATCH** |
| 18 | (notes) Counting windows: under clean conditions fewer than 1 in 100 correct hits are below-chance localized (minimum 0.003–0.007). | MATCH with caveat: the cleanest cell is 1–2 in 100. | 'fewer than 1 in 100' now refers to the best cells. | **MATCH** |
| 21 | (slide, PDF) TN at weak HRF: Mayer followed in every Mayer-only window | MISMATCH: not every window (see Deck PDF check) | 'every' → 'most Mayer-only windows'; notes now give 76–99% positive coupling per cell | **MATCH** |

## verification_dump.txt

verification_dump.txt regenerated 2026-11-02 from res.ipynb (unchanged); old version kept as verification_dump_OLD_2026-11-02.txt.

## Checked against files outside the folders you named (marked †)

These values are not in verification_dump.txt or the listed CSV folders, so they were checked against the generating files (hrf/, mayer/, hrf_amplitude/, mayer_amplitude/, trainable_data/, splits/, SHAP_MAYER_BASE_LINE_det*/) or a notebook's saved output (aggregation_metrics.ipynb). Lines: S7·L44, S8·L48, S8·L49, S8·L50, S8·L51, S9·L62, S9·L63, S9·L64, S9·L65, S9·L70, S10·L73, S10·L75, S10·L76, S10·L77, S10·L79, S10·L80, S11·L98, S11·L101, S12·L107, S13·L113, S13·L114, S13·L115, S13·L116, S13·L117, S13·L118, S13·L119, S13·L120, S14·L128, S17·L157, S17·L158, S17·L159, S17·L160, S17·L161, S17·L162, S26·L247, S26·L248, S26·L249.

## All lines

| Slide | Number as written | Value in data | Source file | Status | Note |
|---|---|---|---|---|---|
| 1 | (slide) Master of Science Thesis Defense · November 9, 2026 |  |  | **N/A** | Date or outline item; no data result. |
| 2 | (slide) 1   Why Mayer waves are a risk |  |  | **N/A** | Date or outline item; no data result. |
| 2 | (slide) 2   Synthetic data, classifier and DeepSHAP |  |  | **N/A** | Date or outline item; no data result. |
| 2 | (slide) 3   Results: performance and attribution |  |  | **N/A** | Date or outline item; no data result. |
| 2 | (slide) 4   Confusion or difficulty? Controls |  |  | **N/A** | Date or outline item; no data result. |
| 2 | (slide) 5   Limitations, future work, conclusions |  |  | **N/A** | Date or outline item; no data result. |
| 3 | (slide) Sources: Eastmond et al. (2022); Kirilina et al. (2013) |  |  | **LIT** |  |
| 3 | (slide) 81% |  |  | **LIT** |  |
| 3 | (slide) of 32 head-to-head comparisons favored deep learning (DL) over classic machine learning. |  |  | **LIT** |  |
| 3 | (slide) •  Respiration (~0.33 Hz) |  |  | **LIT** |  |
| 3 | (slide) •  Mayer waves (~0.1 Hz) |  |  | **LIT** |  |
| 3 | (notes) A systematic review of 63 studies found DL beat classic ML in 81% of 32 direct comparisons, and CNNs are among the most common models. |  |  | **LIT** |  |
| 4 | (slide) Source: Yücel et al. (2016) |  |  | **LIT** |  |
| 4 | (slide) Mayer waves are spontaneous ~0.1 Hz blood-pressure oscillations. |  |  | **LIT** |  |
| 4 | (slide) The HRF also lives near 0.1 Hz, so a band-pass filter cannot pull them apart. |  |  | **LIT** |  |
| 4 | (slide) 3× |  |  | **LIT** |  |
| 4 | (slide) more HRF-estimation error when Mayer amplitude exceeds ~1 µM, for a ~1 µM response |  |  | **LIT** |  |
| 4 | (slide) 0.93 → 0.78 |  |  | **LIT** |  |
| 4 | (notes) Yücel showed that for a ~1 µM HbO response, Mayer amplitudes above ~1 µM tripled the HRF-estimation error, and R² dropped from 0.93 ± 0.05 to 0.78 ± 0.15. |  |  | **LIT** |  |
| 5 | (slide) Sources: Geirhos et al. (2020); DeGrave et al. (2021); Zech et al. (2018); Shibu et al. (2023) |  |  | **LIT** |  |
| 5 | (slide) COVID-19 chest X-ray CNNs |  |  | **LIT** |  |
| 5 | (slide) Above 97% within subjects, about 50% across subjects (3 classes, chance 33%). The cause was never identified. |  |  | **LIT** |  |
| 5 | (notes) DeGrave: COVID-19 X-ray models used dataset-source cues and lost about half their performance externally. |  |  | **LIT** |  |
| 6 | (slide) Sources: Shibu et al. (2023); Lapuschkin et al. (2019); Sujatha Ravindran & Contreras-Vidal (2023) |  |  | **LIT** |  |
| 6 | (notes) (2019) cluster explanation maps to flag suspicious strategies. |  |  | **LIT** |  |
| 7 | (slide) 1D CNN on 15 conditions × 3 seeds = 45 models | 45 best_model.pt files (15 per results folder) | results_det*/<combo>/ | **MATCH** |  |
| 7 | (slide) DeepSHAP score for each of the 300 time points | SHAP map shape (5600, 300) | SHAP_MAYER_BASE_LINE_det*/<combo>/shap_results.pt † | **MATCH** |  |
| 8 | (slide) Sources: Glover (1999); Ghorbani et al. (2020); Luke et al. (2021) |  |  | **LIT** |  |
| 8 | (slide) Glover double-gamma kernel. 14 events per 30-min recording, 120 s apart; amplitude drawn per event. | 14 onsets, 120 s apart; 30-min signal; amplitudes shape (2000, 14) (one per event) | hrf/hrf_unit.pt, hrf_amplitude/*.pt † | **MATCH** |  |
| 8 | (slide) Gaussian spectrum near 0.1 Hz, random phase, inverse Fourier transform; scaled by its 99th percentile. | normalisation 'p99' (percentile 0.99); mean centre frequency f1 = 0.108 Hz | mayer/mayer_waves_unit.pt † | **MATCH** |  |
| 8 | (notes) HRF: Glover sensorimotor double-gamma, 38 s support, peaks at 5.3 s; | kernel 380 samples = 38 s; peak at sample 53 = 5.3 s | hrf/hrf_unit.pt † | **MATCH** |  |
| 8 | (notes) I normalize by the 99th percentile instead of variance, because unit-variance scaling produced ~21 µM spikes that saturated the contamination gradient. | unit-variance peaks × 4.3 µM: max 21.5 µM (median 15.0) | mayer/mayer_waves_unit.pt † | **MATCH** | The ~21 µM is the largest spike at the top Mayer amplitude; the typical spike was ~15 µM. |
| 9 | (slide) A 3 × 5 grid from clean to contaminated | 3 HRF bins × 5 Mayer bins = 15 cells | localization_metrics_det_*/*.csv | **MATCH** |  |
| 9 | (slide) Ranges: Causse et al. (2017) for HRF; Yücel et al. (2016) for Mayer waves |  |  | **LIT** |  |
| 9 | (slide) 0.2–1.0 | Mayer bins 0.2–1.0, 1.0–2.0, 2.0–3.0, 3.0–4.0, 4.0–4.3 | localization_metrics_det_*/*.csv (file names) | **MATCH** |  |
| 9 | (slide) 1.0–2.0 | Mayer bins 0.2–1.0, 1.0–2.0, 2.0–3.0, 3.0–4.0, 4.0–4.3 | localization_metrics_det_*/*.csv (file names) | **MATCH** |  |
| 9 | (slide) 2.0–3.0 | Mayer bins 0.2–1.0, 1.0–2.0, 2.0–3.0, 3.0–4.0, 4.0–4.3 | localization_metrics_det_*/*.csv (file names) | **MATCH** |  |
| 9 | (slide) 3.0–4.0 | Mayer bins 0.2–1.0, 1.0–2.0, 2.0–3.0, 3.0–4.0, 4.0–4.3 | localization_metrics_det_*/*.csv (file names) | **MATCH** |  |
| 9 | (slide) 4.0–4.3 | Mayer bins 0.2–1.0, 1.0–2.0, 2.0–3.0, 3.0–4.0, 4.0–4.3 | localization_metrics_det_*/*.csv (file names) | **MATCH** |  |
| 9 | (slide) 0.1–1.0 | HRF bins 0.1–1.0, 1.0–2.0, 2.0–3.0 | localization_metrics_det_*/*.csv (file names) | **MATCH** |  |
| 9 | (slide) 2,000 | 2000 recordings per cell; split 1600+200+200 | splits/<combo>/train_val_test_split.pt † | **MATCH** |  |
| 9 | (slide) 30-min recordings per condition, sampled at 10 Hz | 18000 samples per recording at 10 Hz = 30 min | hrf/hrf_unit.pt † | **MATCH** |  |
| 9 | (slide) 840,000 | 840,000 windows over 15 cells | trainable_data/*/dataset.pt † | **MATCH** |  |
| 9 | (slide) 30-s windows (300 samples), half HRF-present, half HRF-absent | window length 300; labels 28,000 present / 28,000 absent per cell | trainable_data/*/dataset.pt † | **MATCH** |  |
| 9 | (slide) ≥ 40% | minimum overlap of HRF-present test windows with the kernel: 120 of 300 samples = 40.0% | localization_metrics_det_*/*.csv (window_start) | **MATCH** |  |
| 9 | (notes) Three HRF bins times five Mayer bins gives 15 conditions. | 3 HRF bins × 5 Mayer bins = 15 cells | localization_metrics_det_*/*.csv | **MATCH** |  |
| 9 | (notes) HRF range 0.1–3.0 µM covers the HbO responses Causse reported; |  |  | **LIT** |  |
| 9 | (notes) Mayer range 0.2–4.3 µM is Yücel’s measured range. |  |  | **LIT** |  |
| 9 | (notes) HRF windows are phase-balanced (7,000 per phase) because an earlier version had 47% tail windows and only 6% peak windows. | 7,000 per phase ({'tail': 7000, 'undershoot': 7000, 'peak': 7000, 'rise': 7000}); uniform offsets over the phase ranges give tail 47.8%, peak 5.7% → about 48% / 6% | trainable_data/*/dataset.pt † | **MATCH** | The earlier, unbalanced dataset was overwritten. The 47%/6% comes from the docstring in trainable_data_no_noise.ipynb (~47%, ~6%). Uniform offsets over the current phase ranges give tail 47.8%, peak 5.7%. The value is derived from the phase ranges, not read from a stored dataset. Corrected in deck: now 'about 48% / 6%'. Confirmed present in the .pptx (see the confirmation line under 'Corrections applied in the deck'). |
| 10 | (slide) 30-s windows (300 samples): 14 HRF-present and 14 HRF-absent per recording | per-recording counts: [14] HRF-present and HRF-absent windows | trainable_data/*/dataset.pt † | **MATCH** |  |
| 10 | (slide) 1 = overlaps an HRF by at least 40%. 0 = no overlap at all: pure Mayer | 40.0% minimum overlap for label 1; 0 label-0 windows overlap any kernel | localization_metrics_det_*/*.csv (window_start) | **MATCH** |  |
| 10 | (slide) By recording: 1,600 / 200 / 200. No window leaks across sets | 1600 / 200 / 200 recordings; sets disjoint in all 15 cells: True | splits/<combo>/train_val_test_split.pt † | **MATCH** |  |
| 10 | (notes) How the 30-minute recordings become training data. | 18000 samples per recording at 10 Hz = 30 min | hrf/hrf_unit.pt † | **MATCH** |  |
| 10 | (notes) Each window is 30 s, the classifier's input length. | 300 samples at 10 Hz = 30 s | trainable_data/*/dataset.pt † | **MATCH** |  |
| 10 | (notes) A window is labelled HRF-present only if at least 40% of it overlaps a response, so no label rests on a sliver of the kernel; | minimum overlap of HRF-present test windows with the kernel: 120 of 300 samples = 40.0% | localization_metrics_det_*/*.csv (window_start) | **MATCH** |  |
| 10 | (notes) HRF windows are phase-balanced, 7,000 per phase, because uniform offsets gave 47% weak tail windows and only 6% peak windows. | 7,000 per phase ({'tail': 7000, 'undershoot': 7000, 'peak': 7000, 'rise': 7000}); uniform offsets over the phase ranges give tail 47.8%, peak 5.7% → about 48% / 6% | trainable_data/*/dataset.pt † | **MATCH** | The earlier, unbalanced dataset was overwritten. The 47%/6% comes from the docstring in trainable_data_no_noise.ipynb (~47%, ~6%). Uniform offsets over the current phase ranges give tail 47.8%, peak 5.7%. The value is derived from the phase ranges, not read from a stored dataset. Corrected in deck: now 'about 48% / 6%'. Confirmed present in the .pptx (see the confirmation line under 'Corrections applied in the deck'). |
| 10 | (notes) 56,000 windows per condition, 840,000 in total. | 56,000 per cell; 840,000 total | trainable_data/*/dataset.pt † | **MATCH** |  |
| 11 | (slide) A small 1D CNN, trained 45 times | 45 trained models | results_det*/<combo>/ | **MATCH** |  |
| 11 | (slide) 300 samples | input length 300 (first conv weight (32, 1, 7)) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (slide) Conv 1 |  |  | **N/A** | Layer label. |
| 11 | (slide) 32 ch, k = 7 | conv1 weight (32, 1, 7) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (slide) Conv 2 |  |  | **N/A** | Layer label. |
| 11 | (slide) 64 ch, k = 7 | conv2 weight (64, 32, 7) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (slide) Conv 3 |  |  | **N/A** | Layer label. |
| 11 | (slide) 128 ch, k = 5 | conv3 weight (128, 64, 5) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (slide) FC 256 | fc1 weight (256, 4736) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (slide) dropout 0.7 | dropout1 = ['0.7'] | results_det*/<combo>/training_log.pt | **MATCH** |  |
| 11 | (slide) FC 64 | fc2 weight (64, 256) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (slide) dropout 0.5 | dropout2 = ['0.5'] | results_det*/<combo>/training_log.pt | **MATCH** |  |
| 11 | (slide) Each conv block: convolution → batch norm → ReLU → max-pool (halves length). FC = fully connected. 1,285,377 parameters. | 1,285,377 trainable parameters (BN running statistics excluded) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (slide) 45 | 45 trained models | results_det*/<combo>/ | **MATCH** |  |
| 11 | (slide) models: 15 conditions × 3 run seeds (42, 43, 44) | run seeds ['42', '43', '44'] | results_det*/<combo>/training_log.pt | **MATCH** |  |
| 11 | (slide) 80 / 10 / 10. No window leaks across splits; every seed sees the same test set. | split 1600/200/200 = 80/10/10, disjoint by recording: True; test recordings identical across seeds in all 15 cells: True | results_det*/<combo>/test_results.pt; splits/ † | **MATCH** |  |
| 11 | (notes) Length goes 300 → 150 → 75 → 37; | 300 → 150 → 75 → 37 (three max-pools of 2) | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (notes) flattened to 4,736 features. | fc1 input 4,736 = 128 × 37 | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 11 | (notes) Loss is BCE with logits, Adam at 1e-3 with weight decay 1e-3, LR halved on plateau, up to 50 epochs, early stop after 10. | lr ['0.001'], weight decay ['0.001']; every run lasted [50] epochs | results_det*/<combo>/training_log.pt; BCE / LR halving / patience 10 only in train_det*.ipynb † | **MATCH** | Early stopping never triggered: all 45 runs ran 50 epochs (at most 8 epochs after the best one). Corrected in deck: notes now say 50 epochs and that early stopping never triggered. Confirmed present in the .pptx (see the confirmation line under 'Corrections applied in the deck'). |
| 11 | (notes) The split seed is fixed at 42; | split_seed ['42'] | results_det*/<combo>/training_log.pt | **MATCH** |  |
| 11 | (notes) run seeds 42/43/44 only change initialization and shuffling. | hyperparameters identical across runs except run_seed | results_det*/<combo>/training_log.pt | **MATCH** |  |
| 12 | (slide) SHAP = SHapley Additive exPlanations; Lundberg & Lee (2017) |  |  | **LIT** |  |
| 12 | (slide) How much did each of the 300 time points push this prediction toward “HRF present”? | SHAP map shape (5600, 300) (signed values) | SHAP_MAYER_BASE_LINE_det*/ † | **MATCH** |  |
| 12 | (slide) The 300 scores sum to the model’s output minus its average output on the baseline: Σ φ = f(x) − E[f(baseline)]. |  |  | **LIT** |  |
| 12 | (notes) Exact Shapley values are too expensive for 300 inputs, so DeepSHAP approximates them for deep networks by propagating contributions backward with DeepLIFT rules, averaged over a background set. |  |  | **LIT** |  |
| 13 | (slide) SHAP = SHapley Additive exPlanations; Lundberg & Lee (2017) |  |  | **LIT** |  |
| 13 | (slide) Each of the 300 samples gets a signed value. Positive pushes toward “HRF present”; negative toward “HRF absent”. | SHAP map shape (5600, 300) (signed values) | SHAP_MAYER_BASE_LINE_det*/ † | **MATCH** |  |
| 13 | (slide) Baseline: 100 Mayer-only segments | background shape (100, 300) | SHAP_MAYER_BASE_LINE_det*/<combo>/shap_results.pt † | **MATCH** |  |
| 13 | (slide) All 5,600 test windows of all 45 models. Additivity checked: median residual ≤ 0.16%. | 5600–5600 windows per model in all 45 per-window files; median relative residuals 0.0294%, 0.0871%, 0.1634% | localization_metrics_det_*/*.csv; aggregation_metrics.ipynb output † | **MATCH** | Medians are small, but SHAP's own additivity check raised in 2 of 3 cells and the maximum relative residual reached 50.5%. Corrected in deck: notes now mention that SHAP's built-in additivity check raised in 2 of 3 cells. Confirmed present in the .pptx (see the confirmation line under 'Corrections applied in the deck'). |
| 13 | (notes) I chose a Mayer-only reference built from 100 HRF-free windows of the training split, recovered at their exact offsets. | baseline tag 'real_mayer_only_n100_from_train_split_label0' | SHAP_MAYER_BASE_LINE_det*/ † | **MATCH** |  |
| 13 | (notes) Because Mayer phase is random, these 100 segments differ, so the reference is a band, not a constant. | background tensor (100, 300): 100 different segments | SHAP_MAYER_BASE_LINE_det*/ † | **MATCH** |  |
| 13 | (notes) Additivity — attributions sum to output minus expected baseline output — was verified on 256-window subsamples from three cells; | 256 windows; 3 cells | aggregation_metrics.ipynb output † | **MATCH** |  |
| 13 | (notes) relative residuals had medians of 0.03%, 0.09% and 0.16%. | 0.0294%, 0.0871%, 0.1634% | aggregation_metrics.ipynb output † | **MATCH** |  |
| 13 | (notes) DeepExplainer ran for all 45 models; | SHAP_MAYER_BASE_LINE_det: DeepExplainer ×15; SHAP_MAYER_BASE_LINE_det_2: DeepExplainer ×15; SHAP_MAYER_BASE_LINE_det_3: DeepExplainer ×15 | aggregation_metrics.ipynb output † | **MATCH** |  |
| 14 | (slide) AL = share of attribution inside the HRF region ÷ share of window it covers (Kohlbrenner et al., 2020) |  |  | **LIT** |  |
| 14 | (table) True positive (TP) \| Attribution Localization (AL⁺) \| Is evidence for “HRF” concentrated on the real response? \| 1.0 |  |  | **N/A** | Chance/reference value of a metric (a definition, not a result). |
| 14 | (table) TP \| Outside Cancellation (OC) \| Outside the response, does positive evidence go unopposed? \| 0.5 |  |  | **N/A** | Chance/reference value of a metric (a definition, not a result). |
| 14 | (table) False negative (FN) \| AL⁻ and fraction above chance \| Was the missed response actively pushed down? \| 1.0 |  |  | **N/A** | Chance/reference value of a metric (a definition, not a result). |
| 14 | (table) False positive (FP) \| Mayer coupling (Spearman ρ) and fraction p < 0.05 \| In an HRF-free window, does attribution follow the Mayer wave? \| 0 |  |  | **N/A** | Chance/reference value of a metric (a definition, not a result). |
| 14 | (notes) The HRF region is defined by time since stimulus onset: 25.5 s, derived from where the Glover kernel falls below 0.1% of its peak — it needs only onset times, so it transfers to real data. | cut-off 255 samples = 25.5 s (\|kernel\| > 0.1% of peak) | computed from the Glover kernel (as in metrics*.ipynb) † | **MATCH** |  |
| 14 | (notes) AL divides Relevance Mass Accuracy by the region’s size, so uniform attribution scores exactly 1 in every window; |  |  | **N/A** | Definition. |
| 14 | (notes) windows with less than 15% HRF coverage are excluded. | smallest mask fraction among windows with an AL value: 0.150 | localization_metrics_det_*/*.csv | **MATCH** |  |
| 14 | (notes) 0.5 is the reference for a well-localized positive prediction, by additivity. |  |  | **N/A** | Definition. |
| 15 | (slide) Area under the receiver operating characteristic curve (AUC), seed 43 shown |  |  | **N/A** | Figure caption. |
| 15 | (slide) 0.949 | strong HRF + Mayer 0.2–1.0: 0.9494, 0.9491, 0.9491 | verification_dump.txt A. AUC | **MATCH** |  |
| 15 | (slide) best: strong HRF, minimal Mayer, all 3 seeds | that cell is the maximum in every seed (0.9494, 0.9491, 0.9491) | verification_dump.txt A. AUC | **MATCH** |  |
| 15 | (slide) 0.649–0.663 | per-seed minimum AUC 0.6486, 0.6629, 0.6613 | verification_dump.txt A. AUC | **MATCH** | If the slide labels this range as the weak-HRF + Mayer 4.0–4.3 cell, that cell gives 0.649–0.664 (seed 44: 0.6639); seed 44's minimum is Mayer 3.0–4.0. |
| 15 | (slide) ~2× | per-step AUC effect: HRF 0.085–0.087 vs Mayer 0.039–0.041 per bin (ratio 2.15) | verification_dump.txt A. AUC (per-row drop / 4, per-col rise / 2) | **MATCH** |  |
| 15 | (slide) Seeds agree closely: median per-cell AUC spread 0.003 | median cross-seed AUC spread 0.0029 | verification_dump.txt A. AUC | **MATCH** |  |
| 15 | (notes) AUC is monotonic in both directions in seeds 42 and 43; | Mayer violations: 42 none; 43 none; HRF violations none | verification_dump.txt A. AUC | **MATCH** |  |
| 15 | (notes) seed 44 has one tiny 0.003 reversal in the weakest row. | seed 44: ['row0 col3->4 (+0.0026)'] | verification_dump.txt A. AUC | **MATCH** |  |
| 15 | (notes) Per step, about 0.040 AUC per Mayer bin vs 0.085 per HRF bin. | Mayer per bin 0.0389–0.0405; HRF per bin 0.0847–0.0872 | verification_dump.txt A. AUC | **MATCH** |  |
| 15 | (notes) Threshold metrics tell the same story but are less stable: median cross-seed spread goes 0.003 (AUC), 0.004 (accuracy), 0.017 (precision), 0.025 (recall). | median spreads: AUC 0.0029, accuracy 0.0039, precision 0.0172, recall 0.0250 | verification_dump.txt A. | **MATCH** |  |
| 15 | (notes) Recall is the least stable because in weak-HRF cells many windows sit right on the 0.5 threshold. | recall has the largest median spread (0.0250; F1 0.0109) | verification_dump.txt A. | **MATCH** | The explanation (windows near the 0.5 threshold) is not tested in the data. |
| 15 | (notes) Precision falls most steeply — about 0.22 per row — and in the worst cell nearly two-fifths of positive predictions are false alarms. | precision drop along a row 0.2124–0.2222 (F1 0.1730–0.1938, accuracy 0.1768–0.1835); worst-cell precision 0.6135, 0.6022, 0.6094 → false-alarm share 0.386–0.398 | verification_dump.txt A. PRECISION | **MATCH** |  |
| 16 | (slide) Ranges are across seeds 42, 43 and 44 |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 16 | (slide) 322–425 → 919–1,224 | weak HRF FP, Mayer 0.2–1.0: 322, 425, 415; Mayer 4.0–4.3: 919, 1224, 1086 | verification_dump.txt B. CONFUSION: FP | **MATCH** | The CPU-recomputed counts in coupling_fp_vs_tn.csv give 322, 424, 415 for Mayer 0.2–1.0 (seed 43: 424 vs 425, a threshold-edge window). |
| 16 | (slide) false alarms out of 2,800 HRF-free test windows (weak-HRF row) as Mayer grows from 0.2–1.0 to 4.0–4.3 µM | 2,800 HRF-free test windows per cell | verification_dump.txt G. | **MATCH** |  |
| 16 | (slide) Reading 1: confusion |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 16 | (slide) Reading 2: difficulty |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 16 | (notes) Instead, true negatives fall with Mayer amplitude in every row of every seed (one exception in seed 42). | TN Mayer violations: 42 ['row0 col3->4 (+127.0000)']; 43 none; 44 none | verification_dump.txt B. CONFUSION: TN | **MATCH** |  |
| 16 | (notes) Even at the strongest HRF row, false positives rise from about 55 to about 480–505. | strong HRF FP, Mayer 0.2–1.0: 55, 56, 53; Mayer 4.0–4.3: 480, 505, 460 | verification_dump.txt B. CONFUSION: FP | **MATCH** | The top end is 460–505 (seed 44 = 460); the original note said 480–505. Corrected in deck: now 460–505. Confirmed present in the .pptx (see the confirmation line under 'Corrections applied in the deck'). |
| 17 | (slide) Seed 42; strong-HRF row. Left: input signal. Right: SHAP per time point. | both windows come from seed-42 SHAP files of strong-HRF cells (rows 3612 and 2817) | SHAP_MAYER_BASE_LINE_det/ † | **MATCH** |  |
| 17 | (slide) True positive · P(HRF) = 1.000 | label 1, P(HRF) = 1.0000 | SHAP_MAYER_BASE_LINE_det/hrf_2.0_3.0_mayer_0.2_1.0/shap_results.pt (row 3612) † | **MATCH** |  |
| 17 | (slide) False positive · P(HRF) = 0.866 | label 0, P(HRF) = 0.8660 | SHAP_MAYER_BASE_LINE_det/hrf_2.0_3.0_mayer_4.0_4.3/shap_results.pt (row 2817) † | **MATCH** |  |
| 17 | (notes) Top: HRF 2.0–3.0 with Mayer 0.2–1.0. | window from hrf_2.0_3.0_mayer_0.2_1.0 | SHAP_MAYER_BASE_LINE_det/ † | **MATCH** |  |
| 17 | (notes) The response peaks at 2.53 µM, about six times the Mayer excursion, and attribution is concentrated on the ascending limb and peak. | HRF peak 2.5309 µM; largest \|Mayer\| 0.396 µM → 6.4× | SHAP_MAYER_BASE_LINE_det/ + hrf_amplitude/, mayer_amplitude/ † | **MATCH** | Against the Mayer peak-to-peak range (0.667 µM) the ratio is 3.8×. The ascending-limb/peak attribution is a visual reading, not checked. |
| 17 | (notes) Bottom: HRF-absent window from Mayer 4.0–4.3 — the HRF component is exactly zero, yet P(HRF) = 0.866 and the strongest positive attribution falls on the rising part of the dominant Mayer cycle. | HRF component max \|0.0\|; P(HRF) = 0.8660; Mayer slope at the top-SHAP sample = +0.080 (rising) | SHAP_MAYER_BASE_LINE_det/ + hrf_amplitude/, mayer_amplitude/ † | **MATCH** |  |
| 18 | (slide) Fraction of TP windows with AL⁺ < 1. Rows: HRF bins (weak at top); columns: Mayer bins. |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 18 | (slide) 33–42% | TP below-chance fraction 0.424, 0.333, 0.352 → 33%–42% | gap_analysis/alplus_all_hrf_vs_tp.csv (TP_frac_below_1); verification_dump.txt C. TP_suspicious_frac | **MATCH** | Matches the regenerated verification_dump.txt (0.4242, 0.3331, 0.3522). |
| 18 | (slide) of correct positive predictions at weak HRF + Mayer 3.0–4.0 µM used the response no better than chance — while AUC read 0.661–0.679. Unchanged when missed detections are included. | AUC 0.6790, 0.6747, 0.6613; with misses included 0.414, 0.371, 0.367 | verification_dump.txt A. AUC; gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 18 | (notes) Mean AL+ in that cell is close to chance (0.996–1.038), but the mean hides the spread, because AL is right-skewed. | mean AL+ 0.996, 1.038, 1.032 (MATCH); skewness -0.786, -0.432, +0.366; mean < median in all 3 seeds (0.996<1.036, 1.038<1.103, 1.032<1.095) | gap_analysis/alplus_all_hrf_vs_tp.csv; localization_metrics_det_*/*.csv; verification_dump.txt C. TP_AL_pos_mean | **MATCH** | The 0.996–1.038 range is right. 'Right-skewed' is not true in this cell: two of three seeds are left-skewed and the mean is below the median in all three. (AL+ is right-skewed in 37 of the 45 cells overall.) Matches the regenerated verification_dump.txt (0.9960, 1.0379, 1.0318). Corrected in deck: skew wording fixed. Confirmed present in the .pptx (see the confirmation line under 'Corrections applied in the deck'). |
| 18 | (notes) Counting windows: under clean conditions fewer than 1 in 100 correct hits are below-chance localized (minimum 0.003–0.007). | minimum TP below-chance fraction per seed 0.004, 0.003, 0.007 | aggregated_model_summary_det_{1,2,3}.csv (TP_suspicious_frac) | **MATCH** | The cleanest cell (strong HRF, Mayer 0.2–1.0) is 0.012, 0.023, 0.010, i.e. 1 to 2 in 100; 'fewer than 1 in 100' holds for the minimum cells only. Corrected in deck: 'fewer than 1 in 100' now refers to the best cells. Confirmed present in the .pptx (see the confirmation line under 'Corrections applied in the deck'). |
| 18 | (notes) In the weak-HRF, Mayer 3.0–4.0 cell it is 33–42% across seeds. | TP below-chance fraction 0.424, 0.333, 0.352 → 33%–42% | gap_analysis/alplus_all_hrf_vs_tp.csv (TP_frac_below_1); verification_dump.txt C. TP_suspicious_frac | **MATCH** | Matches the regenerated verification_dump.txt (0.4242, 0.3331, 0.3522). |
| 18 | (notes) Precision there is 0.618–0.627 — a weak but functioning classifier on paper. | precision 0.6270, 0.6228, 0.6184 | verification_dump.txt A. PRECISION | **MATCH** |  |
| 19 | (slide) All HRF windows = true positives + false negatives. Within-row correlations: n = 5, smallest exact p = 0.017 (directional). | smallest exact permutation p = 0.0167 (2/120) | gap_analysis/alplus_auc_correlations.csv | **MATCH** |  |
| 19 | (slide) 37–41% | TP+FN below-chance 0.414, 0.371, 0.367 | gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 19 | (slide) Below chance at weak HRF, Mayer 3.0–4.0 |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 19 | (slide) All HRF windows, right or wrong (correct hits only: 33⁠–⁠42%). | TP-only 0.424, 0.333, 0.352 | gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 19 | (slide) ≥ 0.98 | TP+FN \|ρ\| 0.982–0.996 | gap_analysis/alplus_auc_correlations.csv | **MATCH** |  |
| 19 | (slide) Mean AL⁺ and below-chance fraction; stronger than correct hits only (0.96–0.98). | TP-only \|ρ\| 0.964–0.982 | gap_analysis/alplus_auc_correlations.csv | **MATCH** |  |
| 19 | (slide) 45 / 45 | mean AL+ ≥ 1 with misses included: 45/45 cells | gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 19 | (slide) Once missed detections are included (correct hits only: 44 / 45). | correct hits only: 44/45 | gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 19 | (notes) This answers the question: did I only measure the easy windows? AL+ in the thesis was computed on true positives only, and the number of true positives shrinks in hard cells (about 1,400–1,800 of 2,800 versus about 2,400 in the clean cell), so the set being measured changes. | TP counts, weak HRF with Mayer ≥ 2.0: 1,459–1,853; cleanest cell 2,399–2,411 | verification_dump.txt B. CONFUSION: TP | **MATCH** | Approximate wording ('about'). |
| 19 | (notes) In the headline cell (weak HRF, Mayer 3.0–4.0) the below-chance fraction is 0.414, 0.371 and 0.367 across seeds, versus 0.424, 0.333 and 0.352 for correct hits only. | TP+FN 0.414, 0.371, 0.367; TP-only 0.424, 0.333, 0.352 | gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 19 | (notes) The correlation with AUC gets stronger: mean AL+ 0.982 to 0.993, 0.964 to 0.982, 0.979 to 0.996; | 0.982 → 0.993; 0.964 → 0.982; 0.979 → 0.996 | gap_analysis/alplus_auc_correlations.csv | **MATCH** |  |
| 19 | (notes) below-chance fraction −0.971 to −0.996, −0.982, −0.989. | -0.971 → -0.996; -0.971 → -0.982; -0.971 → -0.989 | gap_analysis/alplus_auc_correlations.csv | **MATCH** |  |
| 19 | (notes) Mean AL+ is at or above chance in all 45 cells. | 45/45 cells with mean AL+ ≥ 1 (minimum 1.011) | gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 19 | (notes) Within a single HRF row there are only five cells, so even a perfect correlation has an exact p of 0.017; | smallest exact permutation p = 0.0167 (2/120) | gap_analysis/alplus_auc_correlations.csv | **MATCH** |  |
| 20 | (slide) 0.45–0.72 | per-seed maximum FP ρ 0.4456, 0.7191, 0.6702 | aggregated_model_summary_det_{1,2,3}.csv (FP_rho_mean) | **MATCH** |  |
| 20 | (notes) Mean coupling is positive in 12 of 15 cells in every seed; | cells with FP ρ > 0: 12, 12, 12 of 15 | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 20 | (notes) In the strongest HRF row coupling never exceeds 0.18. | strong-HRF row maximum 0.1632, 0.1717, 0.1791 | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 20 | (notes) Peaks: 0.446 (seed 42), 0.719 (seed 43), 0.670 (seed 44). | 0.4456, 0.7191, 0.6702 | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 20 | (notes) The magnitude is the least stable result: at weak HRF + Mayer 3.0–4.0, seed 42 gives 0.157 versus 0.710 and 0.670, so I report a range. | 0.1568, 0.7100, 0.6702 | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 20 | (notes) The next slide shows it is not specific to false alarms in the weak row, because true negatives there are coupled almost as much (0.23–0.42). | weak-row TN ρ 0.2290, 0.4189, 0.4143 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (slide) ≈ 0 | moderate/strong TN ρ -0.028–0.028 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (slide) 0.12–0.17 | moderate FP ρ 0.1207, 0.1424, 0.1653 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (slide) FP at moderate HRF: 5 of 5 cells, every seed | moderate cells FP > TN: 5, 5, 5 of 5 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (slide) 0.23–0.42 | weak-row TN ρ 0.2290, 0.4189, 0.4143 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (slide) Mean Spearman ρ, Mayer(t) vs SHAP(t), over 5 Mayer cells and 3 seeds. FP > TN in 12, 14, 14 of 15 cells. | FP > TN cells: 12, 14, 14 of 15 | gap_analysis/coupling_fp_vs_tn.csv | **MATCH** |  |
| 21 | (chart) True negatives: Weak HRF = 0.354, Moderate HRF = 0.022, Strong HRF = -0.026 | +0.3540, +0.0216, -0.0261 | gap_analysis/coupling_by_row.csv (mean of 3 seeds) | **MATCH** |  |
| 21 | (chart) False positives: Weak HRF = 0.403, Moderate HRF = 0.143, Strong HRF = 0.038 | +0.4027, +0.1428, +0.0382 | gap_analysis/coupling_by_row.csv (mean of 3 seeds) | **MATCH** |  |
| 21 | (notes) At moderate and strong HRF they do not: TN is about 0 (0.016 to 0.028 and −0.028 to −0.023), while FP is 0.12–0.17 at moderate HRF, in all 5 cells for every seed. | TN moderate 0.0156–0.0277, strong -0.0281–-0.0230; FP moderate 0.1207–0.1653 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (notes) The strong-HRF difference is consistent but tiny (FP 0.03–0.04), so I treat it as weak support. | strong FP ρ 0.0329–0.0417 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (notes) At weak HRF the picture changes: true negatives are already coupled at 0.23–0.42 and false positives only slightly more (+0.02 to +0.09). | weak TN 0.2290–0.4189; FP − TN 0.0200–0.0910 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 21 | (notes) Across the grid FP exceeds TN in 12, 14 and 14 of 15 cells; | FP > TN cells: 12, 14, 14 of 15 | gap_analysis/coupling_fp_vs_tn.csv | **MATCH** |  |
| 21 | (notes) paired tests p < 0.05 in 13, 12 and 13. | paired p < 0.05 with FP > TN: 13, 12, 13 | gap_analysis/coupling_fp_vs_tn.csv | **MATCH** |  |
| 22 | (slide) Remove top, random or bottom 3-s segments; refill with real Mayer-only signal | 10 segments of 30 samples (3 s) ranked by summed signed SHAP; real Mayer background fill | gap_analysis/ablation/segment/ (ablation.ipynb section 7) | **MATCH** |  |
| 22 | (slide) 45 / 45 | TP, TOP beats RANDOM: k=2 45/45, k=3 45/45 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (slide) models: top beats random at 20% and 30% | TP, TOP beats RANDOM: k=2 45/45, k=3 45/45 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (slide) 71% vs 17% | TP flip at k=3: TOP 0.7064, RANDOM 0.1736 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (slide) correct detections flipped, 30% removed |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 22 | (slide) 72–82% | FP flip at k=3 by row: TOP 0.7776, 0.8176, 0.7170; RANDOM 0.2164, 0.2911, 0.2825 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** | 'SHAP correctly locates the Mayer segments' (line 226) is an interpretation. |
| 22 | (slide) false alarms undone (random: 22⁠–⁠29%) | FP flip at k=3 by row: TOP 0.7776, 0.8176, 0.7170; RANDOM 0.2164, 0.2911, 0.2825 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** | 'SHAP correctly locates the Mayer segments' (line 226) is an interpretation. |
| 22 | (slide) Median across 45 models. Sanity check: removing a positive-SHAP segment raised the logit in only 14% of cases. | logit up when a +SHAP segment is removed: 0.1403 | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 22 | (chart) Top SHAP: 10% = 19.9, 20% = 54.6, 30% = 70.6 | 19.948, 54.591, 70.639 (%) | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (chart) Random: 10% = 8.7, 20% = 11.5, 30% = 17.4 | 8.726, 11.501, 17.363 (%) | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (chart) Bottom SHAP: 10% = 1.4, 20% = 1.7, 30% = 2.1 | 1.420, 1.723, 2.141 (%) | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (notes) Each window is split into 10 segments of 3 s, ranked by summed SHAP. | 10 segments of 30 samples (3 s) ranked by summed signed SHAP; real Mayer background fill | gap_analysis/ablation/segment/ (ablation.ipynb section 7) | **MATCH** |  |
| 22 | (notes) Results: at 30% removed, 71% of correct detections flip versus 17% for random and 2% for bottom; | k=3: TOP 0.7064, RANDOM 0.1736, BOTTOM 0.0214 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (notes) top beats random in all 45 models at 20% and 30%. | TP, TOP beats RANDOM: k=2 45/45, k=3 45/45 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 22 | (notes) For false alarms, removing the top segments undoes 72–82% versus 22–29% for random, so SHAP correctly locates the Mayer segments that trigger them. | FP flip at k=3 by row: TOP 0.7776, 0.8176, 0.7170; RANDOM 0.2164, 0.2911, 0.2825 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** | 'SHAP correctly locates the Mayer segments' (line 226) is an interpretation. |
| 22 | (notes) segments with real background fixed that (14% for positive-SHAP segments). | logit up when a +SHAP segment is removed: 0.1403 | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 22 | (notes) the strong-HRF row is less clean (25.7% off-distribution rate); | strong row 0.2571 | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 22 | (notes) GPU and CPU agree on all 252,000 labels. | 0 label differences in 252,000 windows | gap_analysis/ablation/segment/gpu_check.csv | **MATCH** |  |
| 23 | (slide) In real recordings, systemic activity can rise with the task (Kirilina et al., 2012; Tachtsidis & Scholkmann, 2016), and classifiers exploit such signals (von Lühmann et al., 2020). Then the same weakness can turn into a shortcut. |  |  | **LIT** |  |
| 24 | (slide) Mayer waves are sympathetic; task load can shift low-frequency power (Ji et al., 2024). Mixed: Vermeij et al. (2014). |  |  | **LIT** |  |
| 24 | (slide) Skin blood flow and other systemic signals change with the task itself (Kirilina et al., 2012; Tachtsidis & Scholkmann, 2016). |  |  | **LIT** |  |
| 24 | (slide) Timing near 10 s |  |  | **N/A** | Reasoning, not a tested result. |
| 24 | (notes) (2024) found low-frequency oscillation power changes during a working-memory task. |  |  | **LIT** |  |
| 24 | (notes) (2014) found load effects only below 0.07 Hz. |  |  | **LIT** |  |
| 24 | (notes) (2012) showed task-evoked skin blood flow changes, and Tachtsidis and Scholkmann (2016) review task-related systemic changes as a source of false positives. |  |  | **LIT** |  |
| 24 | (notes) Three to five are reasoning rather than tested findings: stimulus intervals near 10 s can phase-align with Mayer waves by chance, session or block effects, and patient-versus-control designs where autonomic function differs. |  |  | **N/A** | Reasoning, not a tested result. |
| 25 | (slide) AUC 0.66–0.68 looks usable, yet 33–42% of those correct hits used the response no better than chance. Audit attributions before deployment. | AUC 0.6790, 0.6747, 0.6613; TP below-chance 0.424, 0.333, 0.352 | verification_dump.txt A. AUC; gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 26 | (slide) Autocorrelation inflates per-window p-values; windows cluster within 200 recordings. | 200 test recordings per cell | splits/ † | **MATCH** | The autocorrelation effect itself is not tested. |
| 26 | (notes) A 0.1 Hz wave completes only about three cycles in 30 s, so per-window Spearman p-values are not calibrated; | 0.1 Hz × 30 s = 3 cycles (mean simulated centre frequency 0.108 Hz → 3.2 cycles) | mayer/mayer_waves_unit.pt † | **MATCH** |  |
| 26 | (notes) Wilcoxon tests assume independent windows, but ~2,800 windows come from 200 recordings, so p-values mainly show consistency. | 2,800 HRF-present (and 2,800 HRF-free) test windows per cell from 200 recordings | verification_dump.txt G.; splits/ † | **MATCH** |  |
| 26 | (notes) Within-row correlations use 5 points; | 5 cells per HRF row | gap_analysis/alplus_auc_correlations.csv (n_cells) | **MATCH** |  |
| 26 | (notes) the smallest possible exact p is 0.017. | smallest exact permutation p = 0.0167 (2/120) | gap_analysis/alplus_auc_correlations.csv | **MATCH** |  |
| 26 | (notes) Evidence that the Mayer band itself changes with the task is mixed (Ji et al., 2024 vs Vermeij et al., 2014). |  |  | **LIT** |  |
| 27 | (slide) Make Mayer amplitude rise with the task to create a true shortcut; test if the metrics detect it. Plus a 0.3 Hz shift test. |  |  | **N/A** | Future work. |
| 27 | (slide) Try wider first kernels (now 7 samples, shorter than one 0.1 Hz cycle); use the metrics in model selection or training. | first kernel 7 samples = 0.7 s; one 0.1 Hz cycle = 10 s | results_det*/<combo>/best_model.pt | **MATCH** |  |
| 27 | (notes) a 0.3 Hz frequency-shift test would also show whether the 0.1 Hz HRF-like shape drives the false alarms. |  |  | **N/A** | Future work. |
| 28 | (slide) Localization degrades with contamination. At weak HRF and heavy Mayer, 33–42% of correct hits used the response no better than chance, while AUC read 0.661–0.679. | AUC 0.6790, 0.6747, 0.6613; TP below-chance 0.424, 0.333, 0.352 | verification_dump.txt A. AUC; gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 28 | (notes) Finding 1 holds whether or not missed detections are counted. | TP+FN below-chance 0.414, 0.371, 0.367 vs TP-only 0.424, 0.333, 0.352 | gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 28 | (notes) Finding 2: the true-negative control shows the coupling is real and, at moderate HRF, specific to false alarms; | moderate row: FP > TN in 5, 5, 5 of 5 cells; TN 0.016–0.028 | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 29 | (notes) real-data bridge via von Lühmann 2020.) Why no noise term? Why a Mayer-only baseline? How do you know SHAP is faithful? (Segment deletion, 45/45 models.) Is false-alarm coupling automatic? (True-negative control.) Did you only measure easy windows? (AL+ over all HRF windows.) What is new compared with Clever Hans / SpRAy? How would this work on real data? After this: references, then backups: why the label-independent case, TP coupling by localization, deletion sanity check, false alarms by row, average metrics, construct validity. | segment deletion: TOP beats RANDOM in 45/45 (TP, k=3) | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** | The line also cites von Lühmann (2020): LIT. |
| 31 | (slide) Even in this clean case, a model with AUC 0.66–0.68 had a third of its correct hits poorly grounded. A model that fails the easy case should not be trusted in the hard one. | AUC 0.6790, 0.6747, 0.6613; TP below-chance 0.424, 0.333, 0.352 | verification_dump.txt A. AUC; gap_analysis/alplus_all_hrf_vs_tp.csv | **MATCH** |  |
| 31 | (notes) Suggested answer: Mayer waves are present in every recording, and most of that activity is not tied to the task (Kirilina 2013; |  |  | **LIT** |  |
| 31 | (notes) Yücel 2016), so the confusion I measure exists in all real data; |  |  | **LIT** |  |
| 32 | (slide) Within-cell mean Mayer coupling ρ. AL⁺ < 1 above AL⁺ ≥ 1 in 15/15, 4/15, 10/15 cells. Descriptive. | cells (a) > (b): 15/15, 4/15, 10/15 | gap_analysis/tp_coupling_by_localization.csv | **MATCH** |  |
| 32 | (table) HRF row \| Correct hits, AL⁺ < 1 \| Correct hits, AL⁺ ≥ 1 \| True negatives |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 32 | (table) Weak (0.1–1.0 µM) \| +0.396 \| +0.340 \| +0.354 | +0.3959 / +0.3396 / +0.3540 | gap_analysis/tp_coupling_by_localization.csv (cellavg_*) | **MATCH** |  |
| 32 | (table) Moderate (1.0–2.0 µM) \| +0.136 \| +0.149 \| +0.022 | +0.1356 / +0.1491 / +0.0216 | gap_analysis/tp_coupling_by_localization.csv (cellavg_*) | **MATCH** |  |
| 32 | (table) Strong (2.0–3.0 µM) \| +0.052 \| +0.047 \| −0.026 | +0.0522 / +0.0470 / -0.0261 | gap_analysis/tp_coupling_by_localization.csv (cellavg_*) | **MATCH** |  |
| 32 | (notes) Do correct-but-poorly-localized hits follow the Mayer wave? At moderate and strong HRF, both groups of correct hits are coupled to the Mayer wave outside the HRF region (about 0.14 and 0.05), while true negatives are not (0.02 and −0.03). | (a)/(b): moderate 0.136/0.149, strong 0.052/0.047; TN +0.022, -0.026 | gap_analysis/tp_coupling_by_localization.csv | **MATCH** |  |
| 32 | (notes) This connects to Outside Cancellation below 0.5. |  |  | **N/A** | Link to another metric; no number to check. |
| 32 | (notes) At weak HRF, poorly localized hits are slightly more coupled than well-localized ones in all 15 cells (0.396 vs 0.340), but the gap is small and part may come from their larger outside region (about 124 vs 93 samples). | 15/15 cells; 0.3959 vs 0.3396; outside points 123.6 vs 92.6 | gap_analysis/tp_coupling_by_localization.csv | **MATCH** |  |
| 32 | (notes) Caveat: TN coupling uses all 300 samples, TP coupling only outside-mask samples, so TP vs TN is not like for like. | TN ρ uses all 300 samples (mask empty for label 0); TP ρ uses outside-mask samples | gap_analysis/tp_coupling_by_localization.csv; localization_metrics_det_*/*.csv | **MATCH** |  |
| 33 | (slide) One random segment, real Mayer fill, median across models. Excluded: point-wise fill (49%), linear interpolation (33.5%). | point-wise fill 0.4931; interpolation 0.3352 | gap_analysis/ablation/baseline_diagnostic.csv; gap_analysis/ablation/segment/sanity_verdict.csv | **MATCH** |  |
| 33 | (table) Weak \| 12.4% \| 29.3% \| 21.1% | 12.37% / 29.29% / 21.07% | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 33 | (table) Moderate \| 11.7% \| 24.4% \| 15.7% | 11.73% / 24.42% / 15.73% | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 33 | (table) Strong \| 25.7% \| 34.7% \| 29.6% | 25.71% / 34.67% / 29.64% | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 33 | (table) Overall \| 14.0% \| 29.3% \| 21.8% | 14.03% / 29.29% / 21.84% | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 33 | (notes) when it rises, that is the off-distribution rate: 14% overall, about 12% in the weak and moderate rows, but 25.7% in the strong row, which is why I read that row more cautiously. | overall 0.1403; weak 0.1237, moderate 0.1173, strong 0.2571 | gap_analysis/ablation/segment/sanity_by_shap_sign.csv | **MATCH** |  |
| 33 | (notes) My first attempt replaced scattered single points, which created spikes and raised the logit about half the time (49%), the off-distribution problem described by Hooker et al. | point-wise fill 0.4931; interpolation 0.3352 | gap_analysis/ablation/baseline_diagnostic.csv; gap_analysis/ablation/segment/sanity_verdict.csv | **MATCH** |  |
| 33 | (notes) (2019). |  |  | **LIT** |  |
| 33 | (notes) Linear interpolation across a removed segment failed at 33.5% because a straight line through an oscillation is unnatural. | 0.3352 | gap_analysis/ablation/segment/sanity_verdict.csv | **MATCH** |  |
| 34 | (slide) Lines: median across each row’s 15 models; bands: IQR. Real Mayer background fill. | 15 models per HRF row; figure uses medians and IQR | gap_analysis/ablation/segment/segment_results.csv (ablation.ipynb 7d) | **MATCH** |  |
| 34 | (slide) 44 / 45 | FP, TOP beats RANDOM: k=1 28, k=2 41, k=3 44 of 45; strong row k=1 flip TOP 0.235 vs RANDOM 0.237 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 34 | (slide) models where removing the top segments beats random for false alarms at 30% (28 / 45 at 10%). Strong HRF at 10%: no difference. | FP, TOP beats RANDOM: k=1 28, k=2 41, k=3 44 of 45; strong row k=1 flip TOP 0.235 vs RANDOM 0.237 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 34 | (notes) For false alarms, removing the top-SHAP segments undoes most of them: 0.778 vs 0.216 for random at weak HRF, 0.818 vs 0.291 at moderate, 0.717 vs 0.283 at strong, at 30% removed. | 0.7776 vs 0.2164; 0.8176 vs 0.2911; 0.7170 vs 0.2825 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 34 | (notes) Top beats random in 28, 41 and 44 of 45 models at 10, 20 and 30%. | FP, TOP beats RANDOM: k=1 28, k=2 41, k=3 44 of 45; strong row k=1 flip TOP 0.235 vs RANDOM 0.237 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 34 | (notes) At strong HRF with only one segment removed there is no difference (0.235 vs 0.237). | 0.2349 vs 0.2373 | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 35 | (slide) Counts: cell–seed combinations (15 × 3). Test: one-sided Wilcoxon signed-rank vs. 0.5. |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 35 | (slide) 44 / 45 | TP mean AL+ > 1 in 44/45 | aggregated_model_summary_det_{1,2,3}.csv; verification_dump.txt C. TP_AL_pos_mean | **MATCH** | Matches the regenerated verification_dump.txt (44/45 above chance). |
| 35 | (slide) Only exception: weak HRF, Mayer 3.0–4.0, seed 42, at 0.996. | only cell below 1: hrf_0.1_1.0_mayer_3.0_4.0, seed 42 = 0.9960 | aggregated_model_summary_det_{1,2,3}.csv; verification_dump.txt C. TP_AL_pos_mean | **MATCH** | Matches the regenerated verification_dump.txt (0.9960). |
| 35 | (slide) Outside Cancellation below 0.5 |  |  | **N/A** | Caption, heading or label for a number checked on another line. |
| 35 | (slide) Net positive evidence leaks outside the response. Significant in 14 of 15 cells per seed; only the cleanest cell is spared. | OC Wilcoxon p < 0.05: 14, 14, 14 of 15; not significant: hrf_2.0_3.0_mayer_0.2_1.0 | aggregated_model_summary_det_{1,2,3}.csv (TP_outside_cancel_wilcoxon_p); verification_dump.txt D. | **MATCH** | Matches the regenerated verification_dump.txt (14, 14, 14 of 15). |
| 35 | (slide) 45 / 45 | misses: FN mean AL− > 1 in 45/45; FN Wilcoxon p < 0.05 in 45/45 | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** | Assumes this '45 / 45' refers to misses (AL−). Matches the regenerated verification_dump.txt (Wilcoxon 45/45; above chance 45/45). |
| 35 | (notes) Mean AL+ peaks at 1.43–1.47 in the moderate-HRF, minimal-Mayer cell. | seed 42: peak 1.4544 at hrf_1.0_2.0_mayer_0.2_1.0; seed 43: peak 1.4741 at hrf_1.0_2.0_mayer_0.2_1.0; seed 44: peak 1.4329 at hrf_1.0_2.0_mayer_0.2_1.0 | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 35 | (notes) Outside Cancellation ranges only 0.422–0.501, so the effect is real but small and not a good graded measure — the Wilcoxon test carries the evidence, and those p-values are optimistic because windows cluster within 200 recordings. | 0.4221–0.5011 | aggregated_model_summary_det_{1,2,3}.csv (TP_outside_cancel_mean) | **MATCH** |  |
| 35 | (notes) For misses, mean AL− reaches 2.53–2.75 at the cleanest cell, and more than half of individual misses are above chance in every cell — so it is not a skewed-mean artifact. | cleanest-cell FN AL− 2.5305, 2.7498, 2.6009; FN fraction above chance min 0.5485 | aggregated_model_summary_det_{1,2,3}.csv; verification_dump.txt C. FN_AL_neg_mean | **MATCH** | Matches the regenerated verification_dump.txt (2.5305, 2.7498, 2.6009). |
| 35 | (notes) Caveat: the cleanest cells have very few false negatives (about 210–220 after exclusions). | FN n at the cleanest cell: 214, 209, 221 | aggregated_model_summary_det_{1,2,3}.csv (FN_AL_neg_n_valid) | **MATCH** |  |
| 36 | (slide) 7 / 7 | metrics with p < 0.05: 7/7, 7/7, 7/7 | auc_correlations.csv | **MATCH** | Assumes '7 / 7' means all seven correlations are significant in each seed. |
| 36 | (slide) 0.81–1.00 | six metrics \|ρ\| 0.8143–1.0000 | auc_correlations.csv | **MATCH** | Never stale. The earlier note compared against the old dump's minimum \|ρ\| over all seven metrics (0.7964), which comes from Outside Cancellation. The six-metric range is 0.8143–1.0000 in the old dump and 0.8143–1.0000 in the regenerated one. |
| 36 | (slide) 2 / 7 | metrics with \|ρ\| ≥ 0.9 in all 9 row–seed cases: TP_AL_pos_mean, TP_suspicious_frac; others' minima TP_outside_cancel_mean 0.1, FN_AL_neg_mean 0.7, FN_suppression_frac 0.3, FP_rho_mean 0.2, FP_coupling_significant_frac 0.1 | aggregated_model_summary_det_{1,2,3}.csv (within-row Spearman vs AUC, computed here) | **MATCH** |  |
| 36 | (slide) stay ≥ 0.9 with HRF held fixed: AL⁺ and the below-chance fraction | metrics with \|ρ\| ≥ 0.9 in all 9 row–seed cases: TP_AL_pos_mean, TP_suspicious_frac; others' minima TP_outside_cancel_mean 0.1, FN_AL_neg_mean 0.7, FN_suppression_frac 0.3, FP_rho_mean 0.2, FP_coupling_significant_frac 0.1 | aggregated_model_summary_det_{1,2,3}.csv (within-row Spearman vs AUC, computed here) | **MATCH** |  |
| 36 | (slide) One point per trained model (n = 15), seed 43 shown. Spearman ρ against AUC. | 15 models per seed | auc_correlations.csv (n) | **MATCH** |  |
| 36 | (notes) Six metrics have \|ρ\| 0.814–1.000; | six metrics \|ρ\| 0.8143–1.0000 | auc_correlations.csv | **MATCH** | Never stale. The earlier note compared against the old dump's minimum \|ρ\| over all seven metrics (0.7964), which comes from Outside Cancellation. The six-metric range is 0.8143–1.0000 in the old dump and 0.8143–1.0000 in the regenerated one. |
| 36 | (notes) Outside Cancellation is weaker (0.632–0.896). | OC \|ρ\| 0.6321–0.8964 | auc_correlations.csv; verification_dump.txt E. | **MATCH** | Matches the regenerated verification_dump.txt (0.6321–0.8964). |
| 36 | (notes) The below-chance fraction gives ρ = −0.9714 in all three seeds. | -0.9714, -0.9714, -0.9714 | auc_correlations.csv; verification_dump.txt E. | **MATCH** | Matches the regenerated verification_dump.txt (-0.9714, -0.9714, -0.9714). |
| 36 | (notes) Only AL+ and the below-chance fraction stay at \|ρ\| ≥ 0.9 in all nine row–seed cases — these are the two primary metrics. | metrics with \|ρ\| ≥ 0.9 in all 9 row–seed cases: TP_AL_pos_mean, TP_suspicious_frac; others' minima TP_outside_cancel_mean 0.1, FN_AL_neg_mean 0.7, FN_suppression_frac 0.3, FP_rho_mean 0.2, FP_coupling_significant_frac 0.1 | aggregated_model_summary_det_{1,2,3}.csv (within-row Spearman vs AUC, computed here) | **MATCH** |  |
| 36 | (notes) Limits: same model underneath, six metrics form three pairs, and within-row n = 5 is low power. | within-row n = 5 | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** | 'six metrics form three pairs' is a description, not a number. |

## Deck PDF check (visible slide text and chart values)

Lines read from the PDF of the deck that were not in Part A of the checklist, plus every value printed inside a chart. Chart values were entered as printed and compared with the data at the precision shown.

| Slide | Text in PDF | Value in data | Source file | Status | Note |
|---|---|---|---|---|---|
| 21 | TN at weak HRF: Mayer followed in every Mayer-only window → corrected to 'most Mayer-only windows'; notes: 76–99% positive coupling per cell | TN windows with ρ > 0: 75.7%–99.0% per cell (15 seed × cell); significant positive: 26.0%–95.3% | localization_metrics_det_*/*.csv | **MATCH** | Original 'every' was a MISMATCH (not every window couples positively); corrected wording and the 76–99% match. |
| 9 | Same Mayer bank in every column: columns differ only in amplitude. | each Mayer bin = the same 2,000 unit waveforms × a per-recording amplitude: 5/5 bins | mayer/mayer_waves_unit.pt, mayer_amplitude/*.pt † | **MATCH** |  |
| 11 | Training: Adam, 50 epochs; the lowest-validation-loss checkpoint is used for everything. | all 45 runs: [50] epochs; saved best_epoch = epoch of minimum val loss in all runs: True | results_det*/<combo>/training_log.pt | **MATCH** | Adam itself is set in train_det*.ipynb. |
| 15 | 0.649–0.663 · worst: weak HRF, heavy Mayer | per-seed worst cell: 42: 0.6486 at Mayer 4.0–4.3; 43: 0.6629 at Mayer 4.0–4.3; 44: 0.6613 at Mayer 3.0–4.0 | verification_dump.txt A. AUC | **MATCH** | All worst cells are weak HRF with Mayer ≥ 3.0. 'Heaviest' (4.0–4.3 only) would give 0.649–0.664. |
| 15 | ~2× · HRF amplitude moves AUC about twice as fast per step as Mayer amplitude | HRF 0.0855 vs Mayer 0.0397 AUC per bin (ratio 2.15) | verification_dump.txt A. AUC | **MATCH** |  |
| 26 | Deletion test limits: Bottom-segment removal still lowers confidence slightly; the strong-HRF row is less clean. | median TP logit change for BOTTOM -0.171, -0.254, -0.373 (k = 1–3); strong-row off-distribution rate 25.7% vs 14.0% overall | gap_analysis/ablation/segment/segment_summary.csv; sanity_by_shap_sign.csv | **MATCH** |  |
| 26 | Confusion or difficulty? … a noise-control grid is still needed (data already generated). | 120 files in composed_noise_normalized/ (3 HRF × 5 Mayer × 8 noise levels) | composed_noise_normalized/ † | **MATCH** |  |
| 26 | Seed sensitivity: Three seeds only; coupling size varies most where effects are largest. | largest cross-seed spread of FP ρ: 0.5532 at hrf_0.1_1.0_mayer_3.0_4.0 (the weak-HRF row, where FP ρ is largest) | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 35 | 44 / 45 · Outside Cancellation below 0.5 | cells with mean OC < 0.5: 14, 15, 15 → 44/45; above: seed 42 hrf_2.0_3.0_mayer_0.2_1.0 = 0.5011 | aggregated_model_summary_det_{1,2,3}.csv; verification_dump.txt C. | **MATCH** |  |
| 35 | 45 / 45 · Mean AL⁻ above chance · Targeting fades as the HRF weakens. | FN mean AL⁻ > 1 in 45/45; weak-HRF row 1.020–1.184 vs cleanest cell 2.531, 2.750, 2.601 | aggregated_model_summary_det_{1,2,3}.csv; verification_dump.txt C. | **MATCH** | Confirms the reading assumed for checklist line 308. |
| 36 | 7 / 7 · metrics move with AUC in the expected direction, every seed | each metric's ρ has the same sign in all 3 seeds: True; p < 0.05 in 7/7, 7/7, 7/7 | auc_correlations.csv | **MATCH** | Whether each sign is the 'expected' one is the author's judgement. |
| 15 | (chart) AUC heatmap, seed 43 (15 values) | 15/15 printed values equal the data rounded to 3 decimals | verification_dump.txt A. AUC | **MATCH** |  |
| 18 | (chart) TP fraction below chance heatmaps, 3 seeds (45 values) | 45/45 printed values equal the data rounded to 3 decimals | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 20 | (chart) FP mean Mayer coupling heatmaps, 3 seeds (45 values) | 45/45 printed values equal the data rounded to 3 decimals | aggregated_model_summary_det_{1,2,3}.csv | **MATCH** |  |
| 21 | (chart) Bar chart: TN 0.35 / 0.02 / −0.03; FP 0.40 / 0.14 / 0.04 | 6/6 printed values equal the data rounded to 2 decimals | gap_analysis/coupling_by_row.csv | **MATCH** |  |
| 22 | (chart) Bar chart (%): TOP 20 / 55 / 71; RANDOM 9 / 12 / 17; BOTTOM 1 / 2 / 2 | 9/9 printed values equal the data rounded to 0 decimals | gap_analysis/ablation/segment/segment_summary.csv | **MATCH** |  |
| 36 | (chart) Panel titles, seed 43: ρ = +0.964, −0.971, +0.879, +0.979, +0.946, −1.000, −0.907 | 7/7 printed values equal the data rounded to 3 decimals | auc_correlations.csv | **MATCH** |  |

Deck PDF check totals: MATCH 17 · MISMATCH 0 (total 17 lines).

**Final totals (Part A):** MATCH 183 · MISMATCH 0 · NOT FOUND 0 · LIT 38 · N/A 30 (total 251 lines). **Deck PDF check:** MATCH 17 · MISMATCH 0 (total 17 lines; slide 21 counted after its correction).
