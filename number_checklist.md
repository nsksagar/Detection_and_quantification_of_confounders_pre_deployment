# Number checklist: Nookarapu_Thesis_Defense_revised.pptx

Part A lists every sentence on a slide, chart, table or in the speaker notes that contains a number. Lines about your own results are checked against your CSVs and verification_dump.txt; lines that cite a paper are checked against that paper (Part B). Heatmap and figure images are not listed: they were drawn by your own code from the data.

## Slide 1: Pre-deployment Detection and Quantification of Mayer-Wave Reliance in CNN Predictions Using Synthetic fNIRS Data and Post Hoc DeepSHAP Analysis
- [ ] (slide) Master of Science Thesis Defense · November 9, 2026

## Slide 2: Outline
- [ ] (slide) 1   Why Mayer waves are a risk
- [ ] (slide) 2   Synthetic data, classifier and DeepSHAP
- [ ] (slide) 3   Results: performance and attribution
- [ ] (slide) 4   Confusion or difficulty? Controls
- [ ] (slide) 5   Limitations, future work, conclusions

## Slide 3: Deep learning now decodes fNIRS signals
- [ ] (slide) Sources: Eastmond et al. (2022); Kirilina et al. (2013)
- [ ] (slide) 81%
- [ ] (slide) of 32 head-to-head comparisons favored deep learning (DL) over classic machine learning.
- [ ] (slide) •  Respiration (~0.33 Hz)
- [ ] (slide) •  Mayer waves (~0.1 Hz)
- [ ] (notes) A systematic review of 63 studies found DL beat classic ML in 81% of 32 direct comparisons, and CNNs are among the most common models.

## Slide 4: Mayer waves overlap the brain response
- [ ] (slide) Source: Yücel et al. (2016)
- [ ] (slide) Mayer waves are spontaneous ~0.1 Hz blood-pressure oscillations.
- [ ] (slide) The HRF also lives near 0.1 Hz, so a band-pass filter cannot pull them apart.
- [ ] (slide) 3×
- [ ] (slide) more HRF-estimation error when Mayer amplitude exceeds ~1 µM, for a ~1 µM response
- [ ] (slide) 0.93 → 0.78
- [ ] (notes) Yücel showed that for a ~1 µM HbO response, Mayer amplitudes above ~1 µM tripled the HRF-estimation error, and R² dropped from 0.93 ± 0.05 to 0.78 ± 0.15.

## Slide 5: Shortcut learning: right for wrong reasons
- [ ] (slide) Sources: Geirhos et al. (2020); DeGrave et al. (2021); Zech et al. (2018); Shibu et al. (2023)
- [ ] (slide) COVID-19 chest X-ray CNNs
- [ ] (slide) Above 97% within subjects, about 50% across subjects (3 classes, chance 33%). The cause was never identified.
- [ ] (notes) DeGrave: COVID-19 X-ray models used dataset-source cues and lost about half their performance externally.

## Slide 6: Research gap
- [ ] (slide) Sources: Shibu et al. (2023); Lapuschkin et al. (2019); Sujatha Ravindran & Contreras-Vidal (2023)
- [ ] (notes) (2019) cluster explanation maps to flag suspicious strategies.

## Slide 7: A controlled audit in four steps
- [ ] (slide) 1D CNN on 15 conditions × 3 seeds = 45 models
- [ ] (slide) DeepSHAP score for each of the 300 time points

## Slide 8: Every window is a known sum of two parts
- [ ] (slide) Sources: Glover (1999); Ghorbani et al. (2020); Luke et al. (2021)
- [ ] (slide) Glover double-gamma kernel. 14 events per 30-min recording, 120 s apart; amplitude drawn per event.
- [ ] (slide) Gaussian spectrum near 0.1 Hz, random phase, inverse Fourier transform; scaled by its 99th percentile.
- [ ] (notes) HRF: Glover sensorimotor double-gamma, 38 s support, peaks at 5.3 s;
- [ ] (notes) I normalize by the 99th percentile instead of variance, because unit-variance scaling produced ~21 µM spikes that saturated the contamination gradient.

## Slide 9: A 3 × 5 grid from clean to contaminated
- [ ] (slide) A 3 × 5 grid from clean to contaminated
- [ ] (slide) Ranges: Causse et al. (2017) for HRF; Yücel et al. (2016) for Mayer waves
- [ ] (slide) 0.2–1.0
- [ ] (slide) 1.0–2.0
- [ ] (slide) 2.0–3.0
- [ ] (slide) 3.0–4.0
- [ ] (slide) 4.0–4.3
- [ ] (slide) 0.1–1.0
- [ ] (slide) 2,000
- [ ] (slide) 30-min recordings per condition, sampled at 10 Hz
- [ ] (slide) 840,000
- [ ] (slide) 30-s windows (300 samples), half HRF-present, half HRF-absent
- [ ] (slide) ≥ 40%
- [ ] (notes) Three HRF bins times five Mayer bins gives 15 conditions.
- [ ] (notes) HRF range 0.1–3.0 µM covers the HbO responses Causse reported;
- [ ] (notes) Mayer range 0.2–4.3 µM is Yücel’s measured range.
- [ ] (notes) HRF windows are phase-balanced (7,000 per phase) because an earlier version had 47% tail windows and only 6% peak windows.

## Slide 10: From recordings to labelled windows
- [ ] (slide) 30-s windows (300 samples): 14 HRF-present and 14 HRF-absent per recording
- [ ] (slide) 1 = overlaps an HRF by at least 40%. 0 = no overlap at all: pure Mayer
- [ ] (slide) By recording: 1,600 / 200 / 200. No window leaks across sets
- [ ] (notes) How the 30-minute recordings become training data.
- [ ] (notes) Each window is 30 s, the classifier's input length.
- [ ] (notes) A window is labelled HRF-present only if at least 40% of it overlaps a response, so no label rests on a sliver of the kernel;
- [ ] (notes) HRF windows are phase-balanced, 7,000 per phase, because uniform offsets gave 47% weak tail windows and only 6% peak windows.
- [ ] (notes) 56,000 windows per condition, 840,000 in total.

## Slide 11: A small 1D CNN, trained 45 times
- [ ] (slide) A small 1D CNN, trained 45 times
- [ ] (slide) 300 samples
- [ ] (slide) Conv 1
- [ ] (slide) 32 ch, k = 7
- [ ] (slide) Conv 2
- [ ] (slide) 64 ch, k = 7
- [ ] (slide) Conv 3
- [ ] (slide) 128 ch, k = 5
- [ ] (slide) FC 256
- [ ] (slide) dropout 0.7
- [ ] (slide) FC 64
- [ ] (slide) dropout 0.5
- [ ] (slide) Each conv block: convolution → batch norm → ReLU → max-pool (halves length). FC = fully connected. 1,285,377 parameters.
- [ ] (slide) 45
- [ ] (slide) models: 15 conditions × 3 run seeds (42, 43, 44)
- [ ] (slide) 80 / 10 / 10. No window leaks across splits; every seed sees the same test set.
- [ ] (notes) Length goes 300 → 150 → 75 → 37;
- [ ] (notes) flattened to 4,736 features.
- [ ] (notes) Loss is BCE with logits, Adam at 1e-3 with weight decay 1e-3, LR halved on plateau, up to 50 epochs, early stop after 10.
- [ ] (notes) The split seed is fixed at 42;
- [ ] (notes) run seeds 42/43/44 only change initialization and shuffling.

## Slide 12: What SHAP does
- [ ] (slide) SHAP = SHapley Additive exPlanations; Lundberg & Lee (2017)
- [ ] (slide) How much did each of the 300 time points push this prediction toward “HRF present”?
- [ ] (slide) The 300 scores sum to the model’s output minus its average output on the baseline: Σ φ = f(x) − E[f(baseline)].
- [ ] (notes) Exact Shapley values are too expensive for 300 inputs, so DeepSHAP approximates them for deep networks by propagating contributions backward with DeepLIFT rules, averaged over a background set.

## Slide 13: DeepSHAP with a Mayer-only baseline
- [ ] (slide) SHAP = SHapley Additive exPlanations; Lundberg & Lee (2017)
- [ ] (slide) Each of the 300 samples gets a signed value. Positive pushes toward “HRF present”; negative toward “HRF absent”.
- [ ] (slide) Baseline: 100 Mayer-only segments
- [ ] (slide) All 5,600 test windows of all 45 models. Additivity checked: median residual ≤ 0.16%.
- [ ] (notes) I chose a Mayer-only reference built from 100 HRF-free windows of the training split, recovered at their exact offsets.
- [ ] (notes) Because Mayer phase is random, these 100 segments differ, so the reference is a band, not a constant.
- [ ] (notes) Additivity — attributions sum to output minus expected baseline output — was verified on 256-window subsamples from three cells;
- [ ] (notes) relative residuals had medians of 0.03%, 0.09% and 0.16%.
- [ ] (notes) DeepExplainer ran for all 45 models;

## Slide 14: One question per prediction outcome
- [ ] (slide) AL = share of attribution inside the HRF region ÷ share of window it covers (Kohlbrenner et al., 2020)
- [ ] (table) True positive (TP) | Attribution Localization (AL⁺) | Is evidence for “HRF” concentrated on the real response? | 1.0
- [ ] (table) TP | Outside Cancellation (OC) | Outside the response, does positive evidence go unopposed? | 0.5
- [ ] (table) False negative (FN) | AL⁻ and fraction above chance | Was the missed response actively pushed down? | 1.0
- [ ] (table) False positive (FP) | Mayer coupling (Spearman ρ) and fraction p < 0.05 | In an HRF-free window, does attribution follow the Mayer wave? | 0
- [ ] (notes) The HRF region is defined by time since stimulus onset: 25.5 s, derived from where the Glover kernel falls below 0.1% of its peak — it needs only onset times, so it transfers to real data.
- [ ] (notes) AL divides Relevance Mass Accuracy by the region’s size, so uniform attribution scores exactly 1 in every window;
- [ ] (notes) windows with less than 15% HRF coverage are excluded.
- [ ] (notes) 0.5 is the reference for a well-localized positive prediction, by additivity.

## Slide 15: Performance falls as contamination rises
- [ ] (slide) Area under the receiver operating characteristic curve (AUC), seed 43 shown
- [ ] (slide) 0.949
- [ ] (slide) best: strong HRF, minimal Mayer, all 3 seeds
- [ ] (slide) 0.649–0.663
- [ ] (slide) ~2×
- [ ] (slide) Seeds agree closely: median per-cell AUC spread 0.003
- [ ] (notes) AUC is monotonic in both directions in seeds 42 and 43;
- [ ] (notes) seed 44 has one tiny 0.003 reversal in the weakest row.
- [ ] (notes) Per step, about 0.040 AUC per Mayer bin vs 0.085 per HRF bin.
- [ ] (notes) Threshold metrics tell the same story but are less stable: median cross-seed spread goes 0.003 (AUC), 0.004 (accuracy), 0.017 (precision), 0.025 (recall).
- [ ] (notes) Recall is the least stable because in weak-HRF cells many windows sit right on the 0.5 threshold.
- [ ] (notes) Precision falls most steeply — about 0.22 per row — and in the worst cell nearly two-fifths of positive predictions are false alarms.

## Slide 16: HRF-free windows get harder to reject
- [ ] (slide) Ranges are across seeds 42, 43 and 44
- [ ] (slide) 322–425 → 919–1,224
- [ ] (slide) false alarms out of 2,800 HRF-free test windows (weak-HRF row) as Mayer grows from 0.2–1.0 to 4.0–4.3 µM
- [ ] (slide) Reading 1: confusion
- [ ] (slide) Reading 2: difficulty
- [ ] (notes) Instead, true negatives fall with Mayer amplitude in every row of every seed (one exception in seed 42).
- [ ] (notes) Even at the strongest HRF row, false positives rise from about 55 to about 480–505.

## Slide 17: Two windows, two different reasons
- [ ] (slide) Seed 42; strong-HRF row. Left: input signal. Right: SHAP per time point.
- [ ] (slide) True positive · P(HRF) = 1.000
- [ ] (slide) False positive · P(HRF) = 0.866
- [ ] (notes) Top: HRF 2.0–3.0 with Mayer 0.2–1.0.
- [ ] (notes) The response peaks at 2.53 µM, about six times the Mayer excursion, and attribution is concentrated on the ascending limb and peak.
- [ ] (notes) Bottom: HRF-absent window from Mayer 4.0–4.3 — the HRF component is exactly zero, yet P(HRF) = 0.866 and the strongest positive attribution falls on the rising part of the dominant Mayer cycle.

## Slide 18: A third of correct hits ignored the response
- [ ] (slide) Fraction of TP windows with AL⁺ < 1. Rows: HRF bins (weak at top); columns: Mayer bins.
- [ ] (slide) 33–42%
- [ ] (slide) of correct positive predictions at weak HRF + Mayer 3.0–4.0 µM used the response no better than chance — while AUC read 0.661–0.679. Unchanged when missed detections are included.
- [ ] (notes) Mean AL+ in that cell is close to chance (0.996–1.038), but the mean hides the spread, because AL is right-skewed.
- [ ] (notes) Counting windows: under clean conditions fewer than 1 in 100 correct hits are below-chance localized (minimum 0.003–0.007).
- [ ] (notes) In the weak-HRF, Mayer 3.0–4.0 cell it is 33–42% across seeds.
- [ ] (notes) Precision there is 0.618–0.627 — a weak but functioning classifier on paper.

## Slide 19: The headline holds on all HRF windows
- [ ] (slide) All HRF windows = true positives + false negatives. Within-row correlations: n = 5, smallest exact p = 0.017 (directional).
- [ ] (slide) 37–41%
- [ ] (slide) Below chance at weak HRF, Mayer 3.0–4.0
- [ ] (slide) All HRF windows, right or wrong (correct hits only: 33⁠–⁠42%).
- [ ] (slide) ≥ 0.98
- [ ] (slide) Mean AL⁺ and below-chance fraction; stronger than correct hits only (0.96–0.98).
- [ ] (slide) 45 / 45
- [ ] (slide) Once missed detections are included (correct hits only: 44 / 45).
- [ ] (notes) This answers the question: did I only measure the easy windows? AL+ in the thesis was computed on true positives only, and the number of true positives shrinks in hard cells (about 1,400–1,800 of 2,800 versus about 2,400 in the clean cell), so the set being measured changes.
- [ ] (notes) In the headline cell (weak HRF, Mayer 3.0–4.0) the below-chance fraction is 0.414, 0.371 and 0.367 across seeds, versus 0.424, 0.333 and 0.352 for correct hits only.
- [ ] (notes) The correlation with AUC gets stronger: mean AL+ 0.982 to 0.993, 0.964 to 0.982, 0.979 to 0.996;
- [ ] (notes) below-chance fraction −0.971 to −0.996, −0.982, −0.989.
- [ ] (notes) Mean AL+ is at or above chance in all 45 cells.
- [ ] (notes) Within a single HRF row there are only five cells, so even a perfect correlation has an exact p of 0.017;

## Slide 20: False alarms follow the Mayer wave
- [ ] (slide) 0.45–0.72
- [ ] (notes) Mean coupling is positive in 12 of 15 cells in every seed;
- [ ] (notes) In the strongest HRF row coupling never exceeds 0.18.
- [ ] (notes) Peaks: 0.446 (seed 42), 0.719 (seed 43), 0.670 (seed 44).
- [ ] (notes) The magnitude is the least stable result: at weak HRF + Mayer 3.0–4.0, seed 42 gives 0.157 versus 0.710 and 0.670, so I report a range.
- [ ] (notes) The next slide shows it is not specific to false alarms in the weak row, because true negatives there are coupled almost as much (0.23–0.42).

## Slide 21: A true-negative control
- [ ] (slide) ≈ 0
- [ ] (slide) 0.12–0.17
- [ ] (slide) FP at moderate HRF: 5 of 5 cells, every seed
- [ ] (slide) 0.23–0.42
- [ ] (slide) Mean Spearman ρ, Mayer(t) vs SHAP(t), over 5 Mayer cells and 3 seeds. FP > TN in 12, 14, 14 of 15 cells.
- [ ] (chart) True negatives: Weak HRF = 0.354, Moderate HRF = 0.022, Strong HRF = -0.026
- [ ] (chart) False positives: Weak HRF = 0.403, Moderate HRF = 0.143, Strong HRF = 0.038
- [ ] (notes) At moderate and strong HRF they do not: TN is about 0 (0.016 to 0.028 and −0.028 to −0.023), while FP is 0.12–0.17 at moderate HRF, in all 5 cells for every seed.
- [ ] (notes) The strong-HRF difference is consistent but tiny (FP 0.03–0.04), so I treat it as weak support.
- [ ] (notes) At weak HRF the picture changes: true negatives are already coupled at 0.23–0.42 and false positives only slightly more (+0.02 to +0.09).
- [ ] (notes) Across the grid FP exceeds TN in 12, 14 and 14 of 15 cells;
- [ ] (notes) paired tests p < 0.05 in 13, 12 and 13.

## Slide 22: The SHAP maps are faithful to the models
- [ ] (slide) Remove top, random or bottom 3-s segments; refill with real Mayer-only signal
- [ ] (slide) 45 / 45
- [ ] (slide) models: top beats random at 20% and 30%
- [ ] (slide) 71% vs 17%
- [ ] (slide) correct detections flipped, 30% removed
- [ ] (slide) 72–82%
- [ ] (slide) false alarms undone (random: 22⁠–⁠29%)
- [ ] (slide) Median across 45 models. Sanity check: removing a positive-SHAP segment raised the logit in only 14% of cases.
- [ ] (chart) Top SHAP: 10% = 19.9, 20% = 54.6, 30% = 70.6
- [ ] (chart) Random: 10% = 8.7, 20% = 11.5, 30% = 17.4
- [ ] (chart) Bottom SHAP: 10% = 1.4, 20% = 1.7, 30% = 2.1
- [ ] (notes) Each window is split into 10 segments of 3 s, ranked by summed SHAP.
- [ ] (notes) Results: at 30% removed, 71% of correct detections flip versus 17% for random and 2% for bottom;
- [ ] (notes) top beats random in all 45 models at 20% and 30%.
- [ ] (notes) For false alarms, removing the top segments undoes 72–82% versus 22–29% for random, so SHAP correctly locates the Mayer segments that trigger them.
- [ ] (notes) segments with real background fixed that (14% for positive-SHAP segments).
- [ ] (notes) the strong-HRF row is less clean (25.7% off-distribution rate);
- [ ] (notes) GPU and CPU agree on all 252,000 labels.

## Slide 23: Confusion, not shortcut learning
- [ ] (slide) In real recordings, systemic activity can rise with the task (Kirilina et al., 2012; Tachtsidis & Scholkmann, 2016), and classifiers exploit such signals (von Lühmann et al., 2020). Then the same weakness can turn into a shortcut.

## Slide 24: When confusion can become a shortcut
- [ ] (slide) Mayer waves are sympathetic; task load can shift low-frequency power (Ji et al., 2024). Mixed: Vermeij et al. (2014).
- [ ] (slide) Skin blood flow and other systemic signals change with the task itself (Kirilina et al., 2012; Tachtsidis & Scholkmann, 2016).
- [ ] (slide) Timing near 10 s
- [ ] (notes) (2024) found low-frequency oscillation power changes during a working-memory task.
- [ ] (notes) (2014) found load effects only below 0.07 Hz.
- [ ] (notes) (2012) showed task-evoked skin blood flow changes, and Tachtsidis and Scholkmann (2016) review task-related systemic changes as a source of false positives.
- [ ] (notes) Three to five are reasoning rather than tested findings: stimulus intervals near 10 s can phase-align with Mayer waves by chance, session or block effects, and patient-versus-control designs where autonomic function differs.

## Slide 25: A model can be right at an acceptable rate for reasons that will not survive a change in artifacts.
- [ ] (slide) AUC 0.66–0.68 looks usable, yet 33–42% of those correct hits used the response no better than chance. Audit attributions before deployment.

## Slide 26: What this study does not show
- [ ] (slide) Autocorrelation inflates per-window p-values; windows cluster within 200 recordings.
- [ ] (notes) A 0.1 Hz wave completes only about three cycles in 30 s, so per-window Spearman p-values are not calibrated;
- [ ] (notes) Wilcoxon tests assume independent windows, but ~2,800 windows come from 200 recordings, so p-values mainly show consistency.
- [ ] (notes) Within-row correlations use 5 points;
- [ ] (notes) the smallest possible exact p is 0.017.
- [ ] (notes) Evidence that the Mayer band itself changes with the task is mixed (Ji et al., 2024 vs Vermeij et al., 2014).

## Slide 27: Next steps, from validation to mitigation
- [ ] (slide) Make Mayer amplitude rise with the task to create a true shortcut; test if the metrics detect it. Plus a 0.3 Hz shift test.
- [ ] (slide) Try wider first kernels (now 7 samples, shorter than one 0.1 Hz cycle); use the metrics in model selection or training.
- [ ] (notes) a 0.3 Hz frequency-shift test would also show whether the 0.1 Hz HRF-like shape drives the false alarms.

## Slide 28: Reliance is graded, not all-or-nothing
- [ ] (slide) Localization degrades with contamination. At weak HRF and heavy Mayer, 33–42% of correct hits used the response no better than chance, while AUC read 0.661–0.679.
- [ ] (notes) Finding 1 holds whether or not missed detections are counted.
- [ ] (notes) Finding 2: the true-negative control shows the coupling is real and, at moderate HRF, specific to false alarms;

## Slide 29: Thank you
- [ ] (notes) real-data bridge via von Lühmann 2020.) Why no noise term? Why a Mayer-only baseline? How do you know SHAP is faithful? (Segment deletion, 45/45 models.) Is false-alarm coupling automatic? (True-negative control.) Did you only measure easy windows? (AL+ over all HRF windows.) What is new compared with Clever Hans / SpRAy? How would this work on real data? After this: references, then backups: why the label-independent case, TP coupling by localization, deletion sanity check, false alarms by row, average metrics, construct validity.

## Slide 31: Backup: why study the label-independent case?
- [ ] (slide) Even in this clean case, a model with AUC 0.66–0.68 had a third of its correct hits poorly grounded. A model that fails the easy case should not be trusted in the hard one.
- [ ] (notes) Suggested answer: Mayer waves are present in every recording, and most of that activity is not tied to the task (Kirilina 2013;
- [ ] (notes) Yücel 2016), so the confusion I measure exists in all real data;

## Slide 32: Backup: true-positive coupling by localization
- [ ] (slide) Within-cell mean Mayer coupling ρ. AL⁺ < 1 above AL⁺ ≥ 1 in 15/15, 4/15, 10/15 cells. Descriptive.
- [ ] (table) HRF row | Correct hits, AL⁺ < 1 | Correct hits, AL⁺ ≥ 1 | True negatives
- [ ] (table) Weak (0.1–1.0 µM) | +0.396 | +0.340 | +0.354
- [ ] (table) Moderate (1.0–2.0 µM) | +0.136 | +0.149 | +0.022
- [ ] (table) Strong (2.0–3.0 µM) | +0.052 | +0.047 | −0.026
- [ ] (notes) Do correct-but-poorly-localized hits follow the Mayer wave? At moderate and strong HRF, both groups of correct hits are coupled to the Mayer wave outside the HRF region (about 0.14 and 0.05), while true negatives are not (0.02 and −0.03).
- [ ] (notes) This connects to Outside Cancellation below 0.5.
- [ ] (notes) At weak HRF, poorly localized hits are slightly more coupled than well-localized ones in all 15 cells (0.396 vs 0.340), but the gap is small and part may come from their larger outside region (about 124 vs 93 samples).
- [ ] (notes) Caveat: TN coupling uses all 300 samples, TP coupling only outside-mask samples, so TP vs TN is not like for like.

## Slide 33: Backup: deletion-test sanity check
- [ ] (slide) One random segment, real Mayer fill, median across models. Excluded: point-wise fill (49%), linear interpolation (33.5%).
- [ ] (table) Weak | 12.4% | 29.3% | 21.1%
- [ ] (table) Moderate | 11.7% | 24.4% | 15.7%
- [ ] (table) Strong | 25.7% | 34.7% | 29.6%
- [ ] (table) Overall | 14.0% | 29.3% | 21.8%
- [ ] (notes) when it rises, that is the off-distribution rate: 14% overall, about 12% in the weak and moderate rows, but 25.7% in the strong row, which is why I read that row more cautiously.
- [ ] (notes) My first attempt replaced scattered single points, which created spikes and raised the logit about half the time (49%), the off-distribution problem described by Hooker et al.
- [ ] (notes) (2019).
- [ ] (notes) Linear interpolation across a removed segment failed at 33.5% because a straight line through an oscillation is unnatural.

## Slide 34: Backup: false alarms undone, by HRF row
- [ ] (slide) Lines: median across each row’s 15 models; bands: IQR. Real Mayer background fill.
- [ ] (slide) 44 / 45
- [ ] (slide) models where removing the top segments beats random for false alarms at 30% (28 / 45 at 10%). Strong HRF at 10%: no difference.
- [ ] (notes) For false alarms, removing the top-SHAP segments undoes most of them: 0.778 vs 0.216 for random at weak HRF, 0.818 vs 0.291 at moderate, 0.717 vs 0.283 at strong, at 30% removed.
- [ ] (notes) Top beats random in 28, 41 and 44 of 45 models at 10, 20 and 30%.
- [ ] (notes) At strong HRF with only one segment removed there is no difference (0.235 vs 0.237).

## Slide 35: Backup: on average, the model uses the response
- [ ] (slide) Counts: cell–seed combinations (15 × 3). Test: one-sided Wilcoxon signed-rank vs. 0.5.
- [ ] (slide) 44 / 45
- [ ] (slide) Only exception: weak HRF, Mayer 3.0–4.0, seed 42, at 0.996.
- [ ] (slide) Outside Cancellation below 0.5
- [ ] (slide) Net positive evidence leaks outside the response. Significant in 14 of 15 cells per seed; only the cleanest cell is spared.
- [ ] (slide) 45 / 45
- [ ] (notes) Mean AL+ peaks at 1.43–1.47 in the moderate-HRF, minimal-Mayer cell.
- [ ] (notes) Outside Cancellation ranges only 0.422–0.501, so the effect is real but small and not a good graded measure — the Wilcoxon test carries the evidence, and those p-values are optimistic because windows cluster within 200 recordings.
- [ ] (notes) For misses, mean AL− reaches 2.53–2.75 at the cleanest cell, and more than half of individual misses are above chance in every cell — so it is not a skewed-mean artifact.
- [ ] (notes) Caveat: the cleanest cells have very few false negatives (about 210–220 after exclusions).

## Slide 36: Backup: the metrics track model quality
- [ ] (slide) 7 / 7
- [ ] (slide) 0.81–1.00
- [ ] (slide) 2 / 7
- [ ] (slide) stay ≥ 0.9 with HRF held fixed: AL⁺ and the below-chance fraction
- [ ] (slide) One point per trained model (n = 15), seed 43 shown. Spearman ρ against AUC.
- [ ] (notes) Six metrics have |ρ| 0.814–1.000;
- [ ] (notes) Outside Cancellation is weaker (0.632–0.896).
- [ ] (notes) The below-chance fraction gives ρ = −0.9714 in all three seeds.
- [ ] (notes) Only AL+ and the below-chance fraction stay at |ρ| ≥ 0.9 in all nine row–seed cases — these are the two primary metrics.
- [ ] (notes) Limits: same model underneath, six metrics form three pairs, and within-row n = 5 is low power.

# Part B: claims taken from papers

Status: VERIFIED = checked against the paper's own text in this review; THESIS = taken from your thesis, check against your PDF of the paper; CHECK = not yet confirmed.

| Slide | Claim | Paper | Status |
|---|---|---|---|
| 3 | DL beat classic ML in 81% of 32 comparisons (63 studies) | Eastmond et al. 2022 | THESIS |
| 3 | Respiration ~0.33 Hz, Mayer ~0.1 Hz, skin blood flow contaminate PFC fNIRS, mostly HbO | Kirilina et al. 2013 | THESIS |
| 4 | Mayer > ~1 µM triples HRF-estimation error for ~1 µM response; R² 0.93 ± 0.05 → 0.78 ± 0.15 | Yücel et al. 2016 | THESIS |
| 5 | COVID X-ray CNNs used text markers, borders, positioning; lost about half their performance externally | DeGrave et al. 2021 | THESIS |
| 5 | Pneumonia CNNs identified the hospital system; inconsistent cross-site generalization | Zech et al. 2018 | THESIS |
| 5 | Above 97% within subjects, about 50% across subjects (3 classes) | Shibu et al. 2023 | THESIS |
| 6 | Explanation clustering can flag Clever Hans models | Lapuschkin et al. 2019 | VERIFIED (exists; SpRAy method) |
| 8 | Glover sensorimotor parameters; Mayer spectral model; f1 and σ1 from normative data | Glover 1999; Ghorbani Afkhami et al. 2020; Luke et al. 2021 | THESIS |
| 9 | HRF range covers PFC responses up to ~2 µM; Mayer range 0.2–4.3 µM | Causse et al. 2017; Yücel et al. 2016 | THESIS |
| 12–13 | SHAP definition, additivity | Lundberg & Lee 2017 | THESIS |
| 14 | AL = size-normalized relevance ratio | Kohlbrenner et al. 2020 | THESIS |
| 22 | Point-wise deletion creates off-distribution inputs | Hooker et al. 2019 | CHECK (paper exists; confirm the wording you use) |
| 23 | Systemic activity can rise with the task | Kirilina et al. 2012; Tachtsidis & Scholkmann 2016 | Kirilina THESIS; Tachtsidis CHECK (review exists; confirm section) |
| 23 | fNIRS classifiers exploit task-related information, including systemic physiology | von Lühmann et al. 2020 | VERIFIED (quotes in Sections 2 and 6.1) |
| 24 | Low-frequency oscillation power changes during a working-memory task | Ji et al. 2024 | VERIFIED (abstract: enhanced LFO power in high performers) |
| 24 | Load effect only below 0.07 Hz; 0.07–0.2 Hz not affected | Vermeij et al. 2014 | VERIFIED (abstract); volume/pages not confirmed |
| 24 | Task-evoked skin blood flow; task-related systemic false positives | Kirilina et al. 2012; Tachtsidis & Scholkmann 2016 | Kirilina THESIS; Tachtsidis CHECK |
| Refs | Adebayo et al. 2022 cited for faithfulness concerns (notes) | Adebayo et al. 2022 | VERIFIED (exists; title) |
