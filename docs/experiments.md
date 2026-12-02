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
