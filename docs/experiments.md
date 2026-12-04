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
