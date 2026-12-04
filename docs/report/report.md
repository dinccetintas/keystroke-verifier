# Keystroke verifier for unseen users — report

_Skeleton, Day 1. Sections hold only what is settled; each placeholder says what will go there.
At most 4 pages in the final version (brief, "Deliverables")._

## 1. Approach

_To write after Day 3: data used, embedding, classifier (one-class against two-class), and why._

**Evaluation protocol (settled, decisions 001-003).** Subjects are split by the brief's rule into 34
development and 17 evaluation subjects. Evaluation subjects stay locked until a freeze record is
committed; the data loader refuses them before that. Every modelling choice is made on development
cross-validation: five repetitions of a 17/17 subject split, 10 validation halves, each scored exactly
as the evaluation set will be. A difference counts as real only if pooled AUC (mean over both
enrolment sizes) improves by more than 0.011 in at least 8 of 10 halves, a threshold measured with an
A/A test of 200 pairs; EER and FNR@TNR99 may veto. Uncertainty comes from a subject-block bootstrap.

**Baseline check.** Under Killourhy & Maxion's own protocol on the 34 development subjects, our
scaled Manhattan baseline reaches a mean per-subject EER of 0.091 against the published 0.096, and
the four classic detectors rank as published.

## 2. Results

Pooled view (one global threshold), mean over the 10 development folds with the standard deviation
across folds; evaluation numbers are produced once, after the freeze.

| Model | Part 1 data | enroll_k | Dev AUC | Dev FPR@TPR95 | Dev FNR@TNR99 | Dev EER | Eval AUC | Eval FPR@TPR95 | Eval FNR@TNR99 | Eval EER |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Scaled Manhattan (baseline) | — | 10 | 0.792 (0.020) | 0.611 (0.059) | 0.965 (0.019) | 0.283 (0.017) | locked | locked | locked | locked |
| Scaled Manhattan (baseline) | — | 200 | 0.915 (0.013) | 0.395 (0.072) | 0.711 (0.054) | 0.156 (0.012) | locked | locked | locked | locked |
| _Best model_ | without | 10 / 200 | | | | | | | | |
| _Best model_ | with | 10 / 200 | | | | | | | | |

FPR@TPR95 is reported but not used for selection: in the A/A test its chance differences were about
seven times AUC's (decision 002). Per-subject mean and worst views: `docs/experiments.md`.

_To add: evaluation confidence intervals (subject-block bootstrap), the robustness curve (missing and
noisy timings, Part 2) and the error trade-off at the chosen operating point._

## 3. What did not work

_To write as experiments are logged: each tried configuration with its difference to the baseline,
paired interval and verdict, including inconclusive ones._

## 4. With two more weeks

_To write at the end._

## 5. Path to production (Part 5)

_At most one page. To cover: enrolment and templates, thresholds and calibration, serving and missing
timings, monitoring and retraining, risks (replay, bots, biometric personal data)._

## Time spent and use of AI assistants

_Active hours from `study/journal.md`; where coding assistants were used and how the code was reviewed._
