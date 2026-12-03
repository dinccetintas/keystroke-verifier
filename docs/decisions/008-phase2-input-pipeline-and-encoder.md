# 008 — Phase 2 choices: scorer, input pipeline, encoder

- **Date:** 2026-12-03
- **Status:** proposed; items are accepted one by one with the user (marked below)
- **Phase:** encoder

## Question

Decision 007 fixes how external data is tested, but leaves open the choices every arm shares: how an
embedding becomes a score, what the encoder reads, and how it is trained. Each item is decided with
the five-question checklist (study notes, wiki 08): goal, information kept or lost, effect on
measurement, cost of reversal, one-sentence defence.

## 1. Scorer for all of Phase 2 — accepted (2026-12-03)

**Primary scorer:** mean Euclidean distance between the L2-normalised test embedding and each of the
subject's L2-normalised enrolment embeddings; score = − that mean. It decides every Phase 2 comparison.

**Diagnostic panel**, computed on every run, never used to select:
- cosine distance to the enrolment centroid;
- scaled Manhattan on the embedding (the baseline detector);
- MAP@R on the validation-half embeddings (scorer-free).

**Control row:** the primary scorer applied to the raw 31 features, standardised with training-half
statistics. Baseline → control row isolates the scorer; control row → encoder isolates the encoder.

| Option | For | Against |
| --- | --- | --- |
| **Mean Euclidean to each enrolment sample (chosen)** | Standard in keystroke embedding work (TypeNet, arXiv 2101.05570; KVC, arXiv 2401.16559); estimates no per-subject scale, so stable at k = 10 | Differs from the baseline detector; the control row covers that |
| Cosine to centroid | Standard in speaker verification (ECAPA, arXiv 2005.07143); cheap | Reduces enrolment to its mean |
| Scaled Manhattan | Same detector as the baseline | Estimates a per-dimension spread from 10 samples at k = 10 |

Trained scorers (S-norm, PLDA, two-class) need a cohort or background set and belong to Phase 3.
No published controlled comparison of scorers on one keystroke embedding was found; the panel
provides one. Sources and quotes: study notes, wiki 07.

## 2. Enter — open

## 3. Clock grid — open

## 4. Window and input transform — open

## 5. NaN mask — open

## 6. Batches — open

## 7. Number of Aalto users — open

## 8. Encoder and loss — open
