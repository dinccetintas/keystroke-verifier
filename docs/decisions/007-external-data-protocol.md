# 007 — Pre-registered protocol: does external data help on CMU dev-CV?

- **Date:** 2026-12-03
- **Status:** proposed (written before any encoder was trained; no arm has been run)
- **Phase:** encoder

## Question

Phase 1 showed the external data is parsed correctly. It did not show that it is useful. The brief
asks for results with and without Part 1 data, and for "what helped, what didn't, and how you know".
This record fixes how that is measured **before** any result exists, so the comparison cannot be
shaped after the fact. The referee is CMU development cross-validation (decisions 001, 002).
Evaluation subjects are never used.

## What is held equal in every arm

- **Encoder:** one architecture, one input pipeline (window, input transform, NaN mask, clock
  handling, Enter handling: the Phase 2 decisions), one embedding size, one loss. Chosen on the
  CMU-only arm, so any bias favours CMU-only.
- **Verifier:** one fixed verifier on the embeddings in all of Phase 2 (Phase 3 varies it).
- **CMU fine-tuning:** in each fold, every arm ends with the same fine-tuning recipe on the 17 CMU
  training subjects of that fold (same steps, learning rate, batch construction).
- **Tuning budget:** one shared grid of at most 4 configurations (learning rate × CMU steps). Every
  arm gets the same grid, tuned on the same **tuning fold** (repetition 0, half 0). The chosen
  configuration is frozen and run on all 10 folds. All configurations go into `docs/experiments.md`.
  The headline is also reported on the 9 folds without the tuning fold.
- **Pre-training budget:** the same number of pre-training steps in every external arm, whatever
  the number of external people. More people means fewer passes per person, not more compute.
- **Batches:** every batch holds windows from one source. External sources never share a batch with
  CMU. Aalto positives come from different sentences.

## Arms

| Arm | Pre-training | Then | Role |
| --- | --- | --- | --- |
| A0 CMU-only | none | train on the fold's 17 CMU subjects | reference ("without Part 1 data") |
| A1 +Aalto | Aalto train users | fine-tune on CMU | attribution |
| A2 +CA-159 | CA-159 train users | fine-tune on CMU | attribution |
| A3 +both | Aalto + CA-159 train users | fine-tune on CMU | **primary contrast** ("with Part 1 data", decision 005) |

"Without Part 1 data" (A0) means no external data anywhere: encoder, cohort, background.

**Primary contrast: A3 − A0.** All other contrasts are secondary and labelled so in the report; they
explain the primary result, they cannot replace it if it fails.

Each external arm is also scored **without fine-tuning** (zero-shot on CMU). This is descriptive: it
separates "the external encoder transfers" from "the external encoder is a better starting point".

## Controls

1. **Sanity gate on the external data itself.** Before any CMU number, the pre-trained encoder must
   verify **held-out external users** (the `val` users in `data/<source>_user_ids.txt`, never trained
   on): pooled AUC ≥ 0.70 with the same fixed verifier. Below that, the problem is our training, not
   the data: at most two training fixes are tried, each logged; then the arm is reported as "could not
   be learned" and stopped.
2. **Dose-response (Aalto).** Pre-train on 0 (= A0), 1,000, 5,000 and N_max Aalto users, where N_max is
   the largest count that fits the compute budget (at most 20,000). Plus an identity-matched point:
   **155 Aalto users** against CA-159's 155 users (hypothesis H8), with the same windows per person.
   Reading: if the gain is real and comes from identities, it should not shrink as users are added.
   "More people help" is claimed only if N_max − 1,000 passes the decision 002 rule.
3. **Shuffled-label control.** The A3 recipe with person labels shuffled across external sentences
   (Aalto) and sessions (CA-159): the timing content stays, identity is destroyed. Reading:
   - A3 > shuffled, and shuffled ≈ A0: the gain comes from learning who is who.
   - A3 ≈ shuffled > A0: the gain comes from exposure to typing in general (or from extra
     optimisation), not from identities. Reported as such.
   - Shuffled < A0: pre-training on noise labels harms; the A3 gain is measured against the better of
     the two.
4. **Shortcut tests**, on the primary contrast, both arms retrained:
   - **Enter:** remove the Enter keystroke from every CMU input. Enter ends every CMU attempt and is
     almost absent from external data, so it is out-of-distribution for a pre-trained encoder.
   - **Clock grid:** flip the clock-handling choice (dither on ↔ off). Within a source, the grid can
     identify a person's device rather than their typing.
   Reading: the A3 − A0 difference is called robust only if it keeps its sign and passes the decision
   002 rule under both. If it disappears, the result is reported as dependent on that cue.
   Diagnostic, not a gate: held-out Aalto AUC split by the user's clock grid (1 ms against 8/16 ms).

## Noise and the decision rule

- **Seeds.** A0 is trained with 5 seeds, every other arm with 3. A seed sets initialisation, batch
  order and the dither noise; pre-training and fine-tuning seeds are paired.
- **Seed floor (amends decision 002).** `sd_seed` = standard deviation across A0's 5 seeds of the
  10-fold mean primary metric. The threshold becomes **max(0.008, 3 × sd_seed)**, fixed after the A0
  seeds and before any external arm is run.
- **Comparison.** Per fold, average each arm over its seeds; take the difference per fold. A
  difference is real only if (decision 002) the 10-fold mean exceeds the threshold, **and** it is
  positive in at least 8 of 10 folds, **and** neither guardrail fails (EER worse by > 0.005,
  FNR@TNR99 worse by > 0.02). Otherwise it is **inconclusive**.
- **Reporting.** Primary metric and both `enroll_k` separately, with the mean per-fold paired
  subject-bootstrap interval, for every arm and control.

## Early warning (pilot, not evidence)

Smallest model, tuning fold only, A0 and A1, one seed. Its purpose is engineering: does training run,
how long does it take, does the sanity gate pass. It is logged in `docs/experiments.md` as a pilot.
It may change the compute plan (N_max, steps); it may not change the arms, controls or rule.

## Drop rule

External data is dropped from the final model, and reported as "not shown to help", if any of:

1. the sanity gate fails for both sources after the allowed fixes;
2. the primary contrast A3 − A0 is inconclusive or negative under the rule above;
3. the compute budget runs out: **at most 6 hours of wall-clock training** for all of this record's
   runs. Runs are ordered by priority (A0 seeds → A3 → shuffled → A1, A2 → dose → shortcuts); what
   did not run is listed as missing.

The final model then follows A0; A3 is still reported, because the brief asks for both. Nothing is
re-run with new settings after a result is seen unless it is logged as a **post-hoc** experiment,
which can be reported but cannot change the headline.

## Hypotheses and predictions (written before any run)

- **P9** (H7): A3 zero-shot on CMU does not beat A0; A3 fine-tuned does, by more than the threshold,
  and mostly at `enroll_k = 10`.
- **P10**: the shuffled-label control does not beat A0 (inconclusive or worse).
- **P11** (H8): per identity, CA-159 helps at least as much as the 155-user Aalto subset.
- **P12**: the sanity gate passes on Aalto with held-out AUC well above 0.70.

## Contribution

To be filled per arm: difference against the baseline (pooled AUC 0.854) and against A0, with fold
counts and intervals.

## Decision

Pending user approval of this protocol.

## Sources

- Decisions 001, 002, 005, 006; `docs/experiments.md` (baseline, A/A).
- Brief, "Data" (with and without Part 1 data) and "Part 2" (few identities, model selection).
