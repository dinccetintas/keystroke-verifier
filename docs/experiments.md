# Experiment log

Every configuration run on development cross-validation (decision 001: 10 folds, each a
17-subject validation half scored under the brief's protocol). Entries are appended by the run
scripts and never deleted; a rerun at a new commit adds a new entry.

Numbers are means over the 10 folds with the standard deviation across folds in brackets.
"Pooled" uses one global threshold per fold, as the brief's primary view. Evaluation subjects are
never used here.

## baseline — scaled Manhattan, raw 31 features (2026-12-02, commit `21047e5`)

- Command: `make dev-baseline`. Seed of the halves: see `configs/dev_cv_splits.json`.
- Deviation floor (decision 003) used 0 times (all folds, templates, features).

| enroll_k | view | AUC | FPR@TPR95 | FNR@TNR99 | EER |
| --- | --- | --- | --- | --- | --- |
| 10 | pooled (one global threshold) | 0.7924 (0.0201) | 0.6106 (0.0594) | 0.9653 (0.0190) | 0.2831 (0.0173) |
| 10 | per-subject mean | 0.8040 (0.0187) | 0.4393 (0.0414) | 0.7139 (0.0430) | 0.2324 (0.0161) |
| 10 | per-subject worst | 0.3535 (0.0939) | 0.9461 (0.0292) | 1.0000 (0.0000) | 0.6052 (0.0823) |
| 200 | pooled (one global threshold) | 0.9150 (0.0125) | 0.3950 (0.0723) | 0.7105 (0.0542) | 0.1564 (0.0118) |
| 200 | per-subject mean | 0.9106 (0.0123) | 0.3487 (0.0481) | 0.4823 (0.0417) | 0.1415 (0.0129) |
| 200 | per-subject worst | 0.7571 (0.0375) | 0.8014 (0.0965) | 0.9650 (0.0309) | 0.3182 (0.0309) |

Mean width of the per-fold 95% subject-bootstrap interval (pooled, 1000 replicates):

| enroll_k | AUC | FPR@TPR95 | FNR@TNR99 | EER |
| --- | --- | --- | --- | --- |
| 10 | 0.1697 | 0.2991 | 0.1428 | 0.1642 |
| 200 | 0.0757 | 0.2916 | 0.3291 | 0.0952 |

## A/A — baseline against itself, resampled templates (2026-12-02, commit `1530aa3`)

- Command: `uv run python scripts/aa_test.py`. 5 arm pairs x 10 folds, paired
  subject-block bootstrap (1000 replicates). True difference is zero by construction.

| enroll_k | metric | coverage of 0 | sd per-fold diff | mean CI width | max abs 10-fold mean diff | sd 10-fold mean diff |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | auc | 0.96 | 0.0184 | 0.0778 | 0.0079 | 0.0063 |
| 10 | fpr@tpr0.95 | 0.94 | 0.0752 | 0.2272 | 0.0618 | 0.0417 |
| 10 | fnr@tnr0.99 | 0.96 | 0.0338 | 0.1428 | 0.0136 | 0.0088 |
| 10 | eer | 0.98 | 0.0240 | 0.0957 | 0.0058 | 0.0038 |
| 200 | auc | 0.90 | 0.0031 | 0.0114 | 0.0015 | 0.0011 |
| 200 | fpr@tpr0.95 | 1.00 | 0.0147 | 0.0626 | 0.0051 | 0.0040 |
| 200 | fnr@tnr0.99 | 0.94 | 0.0264 | 0.0989 | 0.0123 | 0.0076 |
| 200 | eer | 0.96 | 0.0043 | 0.0153 | 0.0021 | 0.0012 |

## ablation-enter — baseline with all 31 features vs without H.Return, DD.l.Return, UD.l.Return (2026-12-03, commit `4b326d6`)

- Command: `uv run python scripts/feature_ablation.py --name enter --drop H.Return DD.l.Return UD.l.Return`. Decision 002 rule; candidate = 31 features.
- Pooled AUC, mean over k, all-features minus reduced: **+0.0031**, positive in 7 of 10 folds. Verdict: **inconclusive**.
- Per k: k = 10: +0.0002 (mean per-fold paired 95% CI [-0.0158, +0.0142]); k = 200: +0.0060 (mean per-fold paired 95% CI [+0.0010, +0.0116]).
- Guardrails (worsening, all-features minus reduced): eer -0.0007; fnr@tnr0.99 -0.0161.

## transform — encoder inputs without learning: clip vs clip + signed log (2026-12-03, commit `07a9614`)

- Command: `uv run python scripts/transform_ablation.py`. 19 inputs (10 holds, 9 flights, no Enter), standardised on the training half, primary scorer (decision 008).

| arm | enroll_k | pooled AUC | pooled EER | pooled FNR@TNR99 |
| --- | --- | --- | --- | --- |
| baseline | 10 | 0.7924 (0.0201) | 0.2831 (0.0173) | 0.9653 (0.0190) |
| baseline | 200 | 0.9150 (0.0125) | 0.1564 (0.0118) | 0.7105 (0.0542) |
| clip | 10 | 0.8004 (0.0275) | 0.2869 (0.0241) | 0.8311 (0.0365) |
| clip | 200 | 0.9262 (0.0127) | 0.1549 (0.0180) | 0.6605 (0.0980) |
| clip+log | 10 | 0.7857 (0.0284) | 0.3008 (0.0275) | 0.8191 (0.0264) |
| clip+log | 200 | 0.9373 (0.0148) | 0.1388 (0.0177) | 0.6596 (0.1523) |

- clip+log minus clip (the decision): **-0.0018** pooled AUC (mean over k), positive in 4 of 10 folds, **inconclusive** (k = 10: -0.0148, k = 200: +0.0111; guardrail worsening: eer -0.0011, fnr@tnr0.99 -0.0065).
- clip minus baseline: **+0.0096** pooled AUC (mean over k), positive in 8 of 10 folds, **real** (k = 10: +0.0081, k = 200: +0.0111; guardrail worsening: eer +0.0011, fnr@tnr0.99 -0.0921).
- clip+log minus baseline: **+0.0078** pooled AUC (mean over k), positive in 6 of 10 folds, **inconclusive** (k = 10: -0.0067, k = 200: +0.0223; guardrail worsening: eer +0.0000, fnr@tnr0.99 -0.0985).

## A/A — baseline against itself, resampled templates (2026-12-04, commit `00863fe`)

- Command: `uv run python scripts/aa_test.py --pairs 200 --no-bootstrap`. 200 arm pairs x 10 folds,
  no intervals (point differences only). True difference is zero by construction.
- Decision 002's number: pooled metric, mean over k within a fold, 10-fold mean per pair;
  fold signs read in both directions of each pair.

| metric | sd of 10-fold mean diff | max abs | 3 x sd, rounded up | most folds same sign | share reaching 8/10 |
| --- | --- | --- | --- | --- | --- |
| auc | 0.0034 | 0.0098 | 0.011 | 9 / 10 | 0.058 |
| fpr@tpr0.95 | 0.0134 | 0.0396 | 0.041 | 10 / 10 | 0.072 |
| fnr@tnr0.99 | 0.0069 | 0.0190 | 0.021 | 9 / 10 | 0.052 |
| eer | 0.0036 | 0.0095 | 0.011 | 9 / 10 | 0.025 |

- Pairs 0-4 reproduce the 5-pair entry above exactly.
- Consequence (decision 002, amendment 1): the threshold becomes 0.011, and the "transform" entry's
  clip minus baseline (+0.0096, 8 / 10), logged there as real, is **inconclusive** under it.

## control-by-type — the encoder's input scaled by type, no learning (2026-12-04, commit `71bfb70`)

- Command: `uv run python scripts/control_by_type.py`. 19 inputs (no Enter), clipped; primary scorer. Decision 008, item 4 amendment.

| arm | enroll_k | pooled AUC | pooled EER | pooled FNR@TNR99 |
| --- | --- | --- | --- | --- |
| baseline | 10 | 0.7924 (0.0201) | 0.2831 (0.0173) | 0.9653 (0.0190) |
| baseline | 200 | 0.9150 (0.0125) | 0.1564 (0.0118) | 0.7105 (0.0542) |
| control (per position) | 10 | 0.8004 (0.0275) | 0.2869 (0.0241) | 0.8311 (0.0365) |
| control (per position) | 200 | 0.9262 (0.0127) | 0.1549 (0.0180) | 0.6605 (0.0980) |
| control (by type) | 10 | 0.7817 (0.0334) | 0.3019 (0.0272) | 0.8489 (0.0410) |
| control (by type) | 200 | 0.9291 (0.0116) | 0.1464 (0.0131) | 0.6723 (0.0972) |

- MAP@R, control (per position): 0.4434 (0.0349).
- MAP@R, control (by type): 0.4446 (0.0337).
- by type minus per position: **-0.0079** pooled AUC (mean over k), positive in 3 of 10 folds, **inconclusive** (k = 10: -0.0187, k = 200: +0.0029; guardrail worsening: eer +0.0033, fnr@tnr0.99 +0.0147).
- by type minus baseline: **+0.0017** pooled AUC (mean over k), positive in 6 of 10 folds, **inconclusive** (k = 10: -0.0107, k = 200: +0.0141; guardrail worsening: eer +0.0044, fnr@tnr0.99 -0.0773).

## linear — E1 (WCCN) and E1b (LDA, all C − 1 directions) on the 19 encoder inputs (2026-12-04, commit `4fcb7c7`)

- Command: `uv run python scripts/linear_embedding.py`. Decision 008, item 9. Fitted per fold on the training half (per-position standardisation, then WCCN or LDA with subject labels); deterministic. LDA kept [16] directions of 19.

| arm | enroll_k | pooled AUC | pooled EER | pooled FNR@TNR99 |
| --- | --- | --- | --- | --- |
| baseline | 10 | 0.7924 (0.0201) | 0.2831 (0.0173) | 0.9653 (0.0190) |
| baseline | 200 | 0.9150 (0.0125) | 0.1564 (0.0118) | 0.7105 (0.0542) |
| control (per position) | 10 | 0.8004 (0.0275) | 0.2869 (0.0241) | 0.8311 (0.0365) |
| control (per position) | 200 | 0.9262 (0.0127) | 0.1549 (0.0180) | 0.6605 (0.0980) |
| E1 WCCN | 10 | 0.8607 (0.0196) | 0.2352 (0.0239) | 0.7487 (0.0525) |
| E1 WCCN | 200 | 0.9436 (0.0101) | 0.1301 (0.0143) | 0.5923 (0.0819) |
| E1b LDA | 10 | 0.8568 (0.0200) | 0.2398 (0.0246) | 0.7502 (0.0533) |
| E1b LDA | 200 | 0.9403 (0.0106) | 0.1351 (0.0150) | 0.5996 (0.0811) |

Diagnostic panel (pooled AUC, mean over k and folds; never used to select):

| arm | mean_euclidean | centroid_cosine | scaled_manhattan | MAP@R |
| --- | --- | --- | --- | --- |
| control (per position) | 0.8633 | 0.8691 | 0.8597 | 0.4434 |
| E1 WCCN | 0.9022 | 0.9102 | 0.8468 | 0.4547 |
| E1b LDA | 0.8986 | 0.9070 | 0.8116 | 0.4506 |

- E1 WCCN minus control (per position): **+0.0389** pooled AUC (mean over k), positive in 10 of 10 folds, **real** (k = 10: +0.0602, k = 200: +0.0175; guardrail worsening: eer -0.0383, fnr@tnr0.99 -0.0753).
  - Per k: k = 10: +0.0602, 10/10 folds positive, beats: yes; k = 200: +0.0175, 10/10 folds positive, beats: yes.
- E1 WCCN minus baseline: **+0.0485** pooled AUC (mean over k), positive in 10 of 10 folds, **real** (k = 10: +0.0683, k = 200: +0.0286; guardrail worsening: eer -0.0371, fnr@tnr0.99 -0.1674).
  - Per k: k = 10: +0.0683, 10/10 folds positive, beats: yes; k = 200: +0.0286, 10/10 folds positive, beats: yes.
- E1b LDA minus E1 WCCN: **-0.0036** pooled AUC (mean over k), positive in 1 of 10 folds, **inconclusive** (k = 10: -0.0039, k = 200: -0.0033; guardrail worsening: eer +0.0048, fnr@tnr0.99 +0.0044).
  - Per k: k = 10: -0.0039, 2/10 folds positive, beats: no; k = 200: -0.0033, 0/10 folds positive, beats: no.
- E1b LDA minus baseline: **+0.0449** pooled AUC (mean over k), positive in 10 of 10 folds, **real** (k = 10: +0.0644, k = 200: +0.0253; guardrail worsening: eer -0.0323, fnr@tnr0.99 -0.1630).
  - Per k: k = 10: +0.0644, 10/10 folds positive, beats: yes; k = 200: +0.0253, 9/10 folds positive, beats: yes.
- Check: the per-position control row recomputed through `score_fold` reproduces the "transform" entry
  exactly (0.8004 / 0.9262), so the new path scores as the old one did.
- Predictions (decision 008, item 9, written before the run):
  - **P13 failed in its second half.** E1 beats the baseline at k = 10 (+0.0683, 10/10) as predicted, but
    also at k = 200 (+0.0286, 10/10), where "not beat" was predicted.
  - **P13b held:** LDA − WCCN −0.0036, inconclusive, within ±0.005. Note the sign: 1 of 10 folds positive,
    0 of 10 at k = 200; the 3 dropped directions held more identity than noise for new people.
  - **P13c held:** the gain over the control row is larger at k = 10 (+0.0602) than at k = 200 (+0.0175).
- Consequence: E1 (WCCN, 0.9022) is the new bar for the whole system; by decision 002 the simpler model is kept
  on ties, so an encoder must now beat E1, not only the baseline. P14 (A0 does not beat E1) is now a
  prediction against 0.9022.
- Independent leakage audit (code only, 2026-12-04): no finding above minor; perturbing validation
  subjects leaves every fitted quantity bit-identical. "E1 − baseline" mixes inputs, scorer and
  transform; "E1 − control row" isolates learning.

## cost — GRU encoder (decision 010) training and embedding time (2026-12-04)

- Fold 0 training half (17 subjects, 6,800 windows), P = 12, 200 steps, 4 threads, no metric computed.
  Script kept outside the repository (engineering timing only).

| K | windows per batch | ms per step |
| --- | --- | --- |
| 2 | 24 | 17.9 |
| 4 | 48 | 14.8 |
| 11 | 132 | 26.3 |

- Embedding 6,800 windows: 0.3 s. Scoring one fold with the panel: about 3.5 s (from the "linear" run).
- Projections (K = 4): one run of 500 steps ≈ 11 s, of 2000 steps ≈ 34 s. Grid of decision 010
  (12 runs) ≈ 4 min. Decision 007's A0 (50 runs) ≈ 28 min at 2000 steps. D5b (150 runs, steps × 4/K)
  ≈ 110 min at 2000 steps, inside its 2-hour cap but close; ≈ 30 min at 500.

## linear-shuffled — post-hoc: WCCN with shuffled training labels (2026-12-04, commit `f201994`)

- Command: `uv run python scripts/linear_shuffled.py`. Decision 008, item 9, post-hoc control; labels permuted across the training attempts with `default_rng(0)` per fold. Primary scorer.

| arm | enroll_k | pooled AUC | pooled EER | pooled FNR@TNR99 |
| --- | --- | --- | --- | --- |
| control (per position) | 10 | 0.8004 (0.0275) | 0.2869 (0.0241) | 0.8311 (0.0365) |
| control (per position) | 200 | 0.9262 (0.0127) | 0.1549 (0.0180) | 0.6605 (0.0980) |
| E1 WCCN | 10 | 0.8607 (0.0196) | 0.2352 (0.0239) | 0.7487 (0.0525) |
| E1 WCCN | 200 | 0.9436 (0.0101) | 0.1301 (0.0143) | 0.5923 (0.0819) |
| WCCN, shuffled labels | 10 | 0.8467 (0.0106) | 0.2404 (0.0130) | 0.7720 (0.0466) |
| WCCN, shuffled labels | 200 | 0.9481 (0.0076) | 0.1261 (0.0123) | 0.5293 (0.0680) |

- E1 WCCN minus shuffled: **+0.0048** pooled AUC (mean over k), positive in 6 of 10 folds, **inconclusive** (k = 10: +0.0140, k = 200: -0.0044; guardrail worsening: eer -0.0006, fnr@tnr0.99 +0.0199).
  - Per k: k = 10: +0.0140, 8/10 folds positive, beats: yes; k = 200: -0.0044, 2/10 folds positive, beats: no.
- shuffled minus control (per position): **+0.0341** pooled AUC (mean over k), positive in 10 of 10 folds, **real** (k = 10: +0.0463, k = 200: +0.0219; guardrail worsening: eer -0.0376, fnr@tnr0.99 -0.0952).
  - Per k: k = 10: +0.0463, 10/10 folds positive, beats: yes; k = 200: +0.0219, 10/10 folds positive, beats: yes.
- Prediction (decision 008, item 9, post-hoc control, written before the run): **failed.** Predicted WCCN −
  shuffled real and shuffled − control row in [−0.02, +0.01]. Observed the reverse: shuffled − control
  +0.0341 (10/10, real); WCCN − shuffled +0.0048 (6/10, inconclusive).
- Reading: about 88% of E1's gain over the control row (0.0341 of 0.0389) needs no identity labels. Whitening by
  the training half's total covariance (close to PCA whitening) does it. Identity labels add little: +0.014 at
  k = 10 (8/10), −0.004 at k = 200 (2/10). E1's verdict stands (this is post-hoc); its explanation changes.

## gru-grid — decision 010 grid on the inner split (2026-12-04, commit `ecb33b9`)

- Command: `uv run python scripts/gru_grid.py`. A0 (CMU only), GRU 2 × 64 bidirectional, pooling C, P = 12, K = 4, Adam, seeds [0, 1, 2]. Train: 12 inner subjects; score: 5 inner-validation subjects (`configs/inner_split.json`), primary scorer, pooled AUC.

| steps | lr | seed | AUC k=10 | AUC k=200 | AUC mean over k | MAP@R | loss first 50 → last 50 | s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 500 | 0.001 | 0 | 0.8867 | 0.9462 | 0.9165 | 0.6142 | 1.904 → 1.020 | 9 |
| 500 | 0.001 | 1 | 0.8745 | 0.9613 | 0.9179 | 0.6525 | 1.831 → 1.021 | 8 |
| 500 | 0.001 | 2 | 0.8701 | 0.9228 | 0.8965 | 0.6402 | 1.887 → 0.935 | 9 |
| 500 | 0.0003 | 0 | 0.8847 | 0.9456 | 0.9152 | 0.6397 | 1.810 → 1.203 | 9 |
| 500 | 0.0003 | 1 | 0.8755 | 0.9591 | 0.9173 | 0.6682 | 1.805 → 1.228 | 8 |
| 500 | 0.0003 | 2 | 0.8950 | 0.9588 | 0.9269 | 0.6937 | 1.900 → 1.143 | 9 |
| 2000 | 0.001 | 0 | 0.8818 | 0.9335 | 0.9076 | 0.6693 | 1.904 → 0.446 | 32 |
| 2000 | 0.001 | 1 | 0.8802 | 0.9531 | 0.9167 | 0.6578 | 1.831 → 0.503 | 30 |
| 2000 | 0.001 | 2 | 0.8751 | 0.9580 | 0.9165 | 0.6272 | 1.887 → 0.382 | 33 |
| 2000 | 0.0003 | 0 | 0.9185 | 0.9637 | 0.9411 | 0.7005 | 1.810 → 0.711 | 31 |
| 2000 | 0.0003 | 1 | 0.8687 | 0.9324 | 0.9005 | 0.6690 | 1.805 → 0.790 | 33 |
| 2000 | 0.0003 | 2 | 0.8699 | 0.9391 | 0.9045 | 0.6331 | 1.900 → 0.678 | 32 |

| steps | lr | seed-mean AUC | seed sd |
| --- | --- | --- | --- |
| 500 | 0.001 | 0.9103 | 0.0120 |
| 500 | 0.0003 | 0.9198 | 0.0063 |
| 2000 | 0.001 | 0.9136 | 0.0052 |
| 2000 | 0.0003 | 0.9154 | 0.0224 |

- Best seed-mean: steps 500, lr 0.0003. **Chosen (decision 010 tie rule): steps 500, lr 0.0003.**
- Tie rule: the cheapest configuration, 500 / 0.001 (0.9103), trails the best by 0.0095, more than the
  best's seed sd (0.0063), so the best (500 / 0.0003) is kept. Total wall-clock about 4 min.
- **Not comparable with 10-fold numbers:** 5 validation subjects, each with 4 impostors; these AUCs say
  nothing about E1 (0.9022) or the baseline. They only rank the grid.
- Seed spread (sd 0.005-0.022) is as large as the gaps between configurations (≤ 0.010): the choice is noisy,
  as decision 010 expected.
- **P16 (decision 010), partly held.** Losses fell in all 12 runs. At lr 0.001, 2000 steps beat 500 by
  +0.0033 (less than the margin, as predicted). At lr 0.0003, 2000 steps scored −0.0044 *below* 500: "2000 beats
  500" failed there, though the gap is within the margin. Training loss keeps falling to 2000 steps (0.38-0.79)
  while inner-validation AUC does not rise: the 12 identities are fitted beyond what transfers.

## pilot — D6: A1 pre-training cost, sanity gate, step count (2026-12-05, commit `52a7ad9`)

- Command: `uv run python scripts/pilot.py`. Decisions 007 (pilot) and 011. Seed 0. Aalto train: {'users': 15462, 'removed_on_clock_grid': 538, 'windows': 742776}. No CMU metric computed.
- Gate sets: Aalto 500 users, CA-159 31 users (eligible trials). One gate evaluation ≈ 1.3 s.

| encoder | Aalto gate AUC | CA-159 gate AUC (transfer) | loss (mean of last 500 steps) |
| --- | --- | --- | --- |
| random weights | 0.7733 | 0.7768 | — |
| A1, 5,000 steps | 0.9446 | 0.9067 | 2.022 |
| A1, 10,000 steps | 0.9519 | 0.9221 | 1.914 |
| A1, 20,000 steps | 0.9572 | 0.9189 | 1.833 |
| A1, 50,000 steps | 0.9618 | 0.9231 | 1.744 |

- Pre-training: 23.5 ms per step (19.6 min for 50,000 steps, gate time excluded).
- **Decision 011 rule → pre-training steps: 5,000.** Gate margin over random weights at that point: Aalto +0.1712, CA-159 +0.1299 (pass needs ≥ 0.05).
- Fine-tuning time on the tuning fold (500 steps): A0 7.6 s, A1 6.8 s.
- Scaler shift if the tuning fold's CMU training windows were added to Aalto's: hold_mean 0.14%, hold_std 0.01%, flight_mean 0.38%, flight_std 0.01%.
- Predictions (decision 011, written before the pilot):
  - **P12, Aalto half: held.** Margin over random weights +0.171 at the chosen 5,000 steps (> 0.10).
  - **P17: held.** 23.5 ms per step, 19.6 min for 50,000 (predicted 15-25 ms, 13-21 min). The 200-step smoke
    test's 33.9 ms included start-up cost.
  - **P18: half held.** Random weights 0.773 (in 0.70-0.85); the rule stopped at **5,000**, not 20,000.
  - **P19: held.** CA-159 transfer margin +0.130 at 5,000 steps.
- The gate keeps rising slowly (+0.017 from 5,000 to 50,000 on Aalto); the rule stops at the first step that adds
  less than 0.01, as written. Every external arm pre-trains for 5,000 steps (≈ 2 min per seed), far below the
  budget ceiling.
- The scaler shift (< 0.4%) confirms decision 011, choice 2. The pilot's weights are not reused in decision 007.

## d5b — decision 009: K ∈ {2, 4, 11} for A0 (2026-12-05, commit `a29ee7b`)

- Command: `uv run python scripts/k_experiment.py`. P = 12, lr 0.0003, steps 500 × 4 / K (K=2: 1000, K=4: 500, K=11: 182), seeds [0, 1, 2, 3, 4], 10 folds. Wall-clock 38 min.

| K | AUC k=10 | AUC k=200 | AUC mean over k (seed sd) | EER | FNR@TNR99 | MAP@R | final loss |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 0.7924 | 0.9249 | 0.8587 (0.0063) | 0.2213 | 0.7859 | 0.3561 | 1.372 |
| 4 | 0.7806 | 0.9180 | 0.8493 (0.0038) | 0.2297 | 0.8062 | 0.3306 | 1.193 |
| 11 | 0.7543 | 0.9032 | 0.8287 (0.0099) | 0.2523 | 0.8340 | 0.2876 | 1.311 |

- sd_seed (largest of the three arms): 0.0099.

- K = 2 minus K = 4: **+0.0094** (threshold 0.0297), folds positive 8/10, seed pairings positive 4/5, **inconclusive** (k = 10: +0.0119, k = 200: +0.0069; guardrail worsening: eer -0.0084, fnr@tnr0.99 -0.0202).
- K = 11 minus K = 4: **-0.0206** (threshold 0.0297), folds positive 1/10, seed pairings positive 0/5, **inconclusive** (k = 10: -0.0263, k = 200: -0.0148; guardrail worsening: eer +0.0226, fnr@tnr0.99 +0.0279).
- **P15 (decision 009) held:** no K is really better than K = 4; point estimates ordered K = 2 > 4 > 11, as
  Chung et al.'s table led us to expect, all within the threshold. **K = 4 is kept.**
- The threshold is 0.0297, not 0.011: the GRU's seed spread (sd up to 0.0099 at K = 11, 0.0038 at K = 4) is
  much larger than the deterministic A/A spread. Decision 007's A3 − A0 will face `max(0.011, 3 × sd_seed)`
  measured on its own seeds; at these spreads a gain must exceed roughly 0.012-0.03.
- Descriptive only (these runs are never reused, decision 009): A0 at K = 4 reaches 0.8493, below the baseline
  (0.8537), the by-type no-learning row (0.8554) and E1 (0.9022). P14 is not called here; decision 007's A0
  with fresh seeds decides it.
