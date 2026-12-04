# 009 — Batch shape (P × K) and the scorer-shot hypothesis

- **Date:** 2026-12-04
- **Status:** proposed (pre-registration; no run before the user accepts it)
- **Phase:** encoder

## Question

The prototypical loss (decision 008, item 8) trains on batches of P persons × K windows. The tuning
grid of decision 007 covers only learning rate × steps, so P and K must be fixed before any encoder
run. The literature gives a principle but not our answer (study notes, wiki 10, "Batch biçimi"):

- Snell et al. (arXiv 1703.05175, §2.6): "it is usually best to train and test with the same “shot”
  number", and "it can be extremely beneficial to train with a higher N_c, or “way”, than will be
  used at test-time".
- Chung et al. (arXiv 2003.11982, Table 2, §3.4): with the prototypical loss, M = 2 utterances per
  speaker gave the lowest EER (2.32%) and M = 5 the highest (3.21%, Fast ResNet-34); they "perform
  best when the value of M matches the test scenario", where the test compares one utterance with one.
- Person re-identification and the metric-learning benchmark use K = 4 (Hermans et al., arXiv
  1703.07737, §3.3; Musgrave et al., arXiv 2003.08505, §3.1), chosen for memory, not by experiment.
  Keystroke work uses the largest K the data allow (Type2Branch, arXiv 2405.01088: K = 15 because
  "no subject has fewer than 15 samples").

**What the literature does not ask:** "match the shot" to what? Our enrolment holds 10 or 200
attempts, but the primary scorer (decision 008, item 1) measures the test attempt against **each**
enrolment attempt separately and averages: every comparison it makes is one against one. The
diagnostic centroid scorer compares the test attempt with the **mean** of the enrolment.

## Hypothesis and prediction (written before the experiment)

**H-shot:** the training shot should match the scorer's unit of comparison, not the enrolment size.
Training with K = 2 (each window against one other window) matches the primary scorer; training with
K = 11 (each window against the mean of 10, the k = 10 enrolment) matches the centroid scorer.

It predicts an **interaction**: going from K = 11 to K = 2 helps the primary scorer more than the
centroid scorer. Written before any encoder exists:

- **P15:** on the primary scorer, K = 2 ≥ K = 4 ≥ K = 11 in 10-fold mean pooled AUC. No K is really
  better than K = 4 under the decision 002 rule (17 identities leave little room), so K = 4 is kept.
- **P16:** the interaction is positive (K = 2 − K = 11 is larger on the primary scorer than on the
  centroid scorer) but inconclusive.
- **Dropping H-shot:** if the interaction is negative in 6 or more of 10 folds, or if the centroid
  scorer prefers K = 2 as clearly as the primary scorer does, H-shot is reported as not supported.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| **Test K ∈ {2, 4, 11} on A0 before the decision 007 runs (chosen by the user)** | Turns an open question in the literature into a measured answer; K is fixed by evidence before the external arms | Departs from decision 007's "tuning fold only" for this one choice; costs runs |
| Fix K = 4 now, test after the gate | Follows decision 007 to the letter | A better K found later would not reach the main result |
| Fix K = 2 now | Chung et al.'s evidence and H-shot agree | An untested argument decides a setting the whole phase depends on |

## Batch size: P = 128 / K (user's choice, 2026-12-04)

On this machine a training step of the GRU (2 × 64, 10 steps, forward and backward) costs about
17 ms for 48 and for 128 windows, 26 ms for 256, 44 ms for 640. Up to 128 windows the batch is free,
so P and K are one trade-off at a fixed budget, and more persons per batch is what Snell et al.
(higher way) and Chung et al. (§3.4, "a bigger batch size has a positive effect", harder negatives)
recommend.

- **External pre-training:** P = 128 / K, rounded down (K = 2 → 64, K = 4 → 32, K = 11 → 11).
- **CA-159:** at most 5 sessions per person; K ≤ 3 keeps all 124 train persons, K = 4-5 keeps 122,
  K ≥ 6 keeps none. CA-159 batches use K_CA = min(K, 3) and P = 128 / K_CA, so no person is lost.
- **CMU fine-tuning and A0:** P = 12 in every run, the number of training subjects in the inner tuning
  split (decision 007). The full folds have 17; 12 of them are drawn per batch. A CMU batch therefore
  holds 24, 48 or 132 windows for K = 2, 4, 11: on CMU, K also changes the batch size. This is stated,
  not removed; P cannot exceed 12.

## Loss detail that K = 2 requires

Each window is a query. Its own person's prototype is the mean of that person's **other** K − 1
windows; every other person's prototype is the mean of all K. Without leaving the query out, K = 2
would compare a window with a mean that contains itself. Sources: GE2E (Wan et al., arXiv
1710.10467, Eq. 8: removing the utterance from its own centroid "makes training stable and helps avoid
trivial solutions") and the prototypical loss of Chung et al. (Eq. 6, query excluded from support).
Squared Euclidean distance between L2-normalised embeddings, as Snell et al. (§2.6) found Euclidean
better than cosine.

## Experiment

- **Arms:** A0 (CMU only, decision 007) with K = 2, 4, 11; P = 12; everything else as decision 008.
- **Tuning:** each K picks its own configuration from the 4-configuration grid on the inner split of the
  tuning fold, exactly as decision 007 lets each arm do, because a larger K sees more windows per step.
- **Seeds:** 5 per K, as A0 in decision 007. If the D5 timing puts the total above the budget, 3 seeds
  per K, with the user's approval.
- **Evaluation:** all 10 development folds; both scorers from every run (primary, and cosine to centroid
  from the diagnostic panel). Evaluation subjects are never used.
- **Order:** after D3 (pipeline) and D5 (A0 cost and seed floor), before the D6 pilot and the
  decision 007 runs. If K = 4 is kept, its runs are A0's runs for decision 007.

## Decision rule (fixed now)

1. **Choice of K:** K = 4 is the default. K = 2 or K = 11 replaces it only if it is really better than
   K = 4 on the primary scorer under decision 002 (threshold `max(0.011, 3 × sd_seed)`, 8 of 10 folds,
   guardrails). If both are, the one with the larger mean difference wins.
2. **External arms** use the chosen K (CA-159 capped at 3) and P = 128 / K.
3. **H-shot** is reported as supported only if the interaction,
   (K2 − K11 on the primary scorer) − (K2 − K11 on the centroid scorer), exceeds the same threshold and
   is positive in at least 8 of 10 folds. Otherwise "not supported" or "inconclusive" as defined above.
   The interaction never changes the choice of K; rule 1 does.

## Departure from decision 007

Decision 007 makes every pipeline choice on the CMU-only arm on the tuning fold. K is chosen here on
the CMU-only arm on **all 10 folds**, because the tuning fold's inner validation has 5 subjects, too
few to separate the K values. Effect: if K is chosen for its luck on these folds, A0's dev-CV number is
slightly optimistic. That makes A3 − A0 harder to pass, never easier, in line with decision 007's
"any bias favours CMU-only". The external arms get no K choice of their own.

## Risks and follow-ups

- On CMU, K and the batch size move together (24 to 132 windows); an effect of K may partly be an
  effect of batch size. The centroid scorer sees the same confound, so the interaction is less exposed.
- The centroid scorer uses cosine distance and the primary scorer Euclidean distance on L2-normalised
  embeddings. They differ in distance as well as in shape; the interaction is read with that caveat.
- With 12 persons per batch, A0 has few negatives whatever K is. H-shot may only show in pre-training;
  if this run is inconclusive, it can be repeated on external pre-training after the gate.

## Sources

Study notes, wiki 10 ("Batch biçimi: P kişi × K pencere"), with the quotes and their locations.

## Independent review (2026-12-04, before acceptance)

A reviewer who saw only the records, the study notes and the code returned 12 findings. The record
will be revised before acceptance; the revision says how each was handled.

1. **Blocking, verified.** For unit vectors, mean_i ‖x − e_i‖² = 2 − 2 ‖ē‖ cos(x, ē). The primary scorer
   (unsquared, but nearly the same) therefore ranks one subject's attempts exactly as cosine to the
   enrolment centroid does; the two differ only through ‖ē‖, a per-subject tightness factor that matters
   for pooled scores. Our own check (d = 64, k = 10 and 200, three spreads): within-subject Spearman
   correlation with centroid cosine 0.9998-1.0000; with the nearest enrolment attempt 0.76-0.99. H-shot's
   premise ("every comparison is one against one") is wrong; the proposed interaction cannot test it.
2. Important: with the own prototype built from K − 1 windows and the others from K, prototype norms
   differ on the sphere and negatives look closer by geometry; no scale or temperature. Neither cited
   source uses this mix (GE2E: cosine with learned scale and bias; Chung et al.: one query per speaker,
   every prototype from M − 1).
3. Important: Snell et al.'s Euclidean-over-cosine evidence is for unnormalised embeddings; on the unit
   sphere squared Euclidean is 2 − 2 cos.
4. Important: the D6 pilot may change the step grid after D5b, breaking reuse of the K = 4 runs; the
   record does not say what happens to a winning challenger's runs.
5. Important: per-K tuning on 5 inner validation subjects, and unequal windows seen per step (24 vs 132),
   confound K.
6. Important: the interaction test reuses a threshold calibrated for another quantity; `sd_seed` is
   undefined; averaging k = 10 and 200 dilutes the claim; only a crossover is a scale-free prediction.
7. Important: P16 is confirmed by almost anything; the drop rule (6 of 10) and the support rule (8 of 10)
   are asymmetric; outcomes are not mutually exclusive.
8. Important: "never easier" holds only in expectation; fold-specific luck is shared with A3; choosing K
   at P = 12 says nothing about the pre-training batch shape.
9. Minor: two challengers at one threshold; the tie rule; decision 007's per-seed-pairing rule; the EER
   guardrail issue (decision 002) biases towards K = 4.
10. Minor: the inner split has exactly 12 subjects (every batch holds all), the full folds draw 12 of 17.
11. Minor: Hermans gives GPU memory as the reason for the batch size of 72, not for K = 4; Musgrave gives no
    reason for C = 8, M = 4, and "roughly the same" is in §4.1; Chung's test score is itself a mean of
    10 × 10 crop similarities. Quotes verified as accurate: Snell §2.6, Chung §3.4 and Table 2, GE2E Eq. 8
    and N = 64, M = 10, Type2Branch §IV-A.
12. Minor: no time cap for D5b (150 fine-tunes + tuning runs).
