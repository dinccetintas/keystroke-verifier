# 005 — Which external keystroke data to acquire and train on

- **Date:** 2026-12-03
- **Status:** proposed (under independent review)
- **Phase:** data

## Question

CMU has 34 development identities, too few to learn an embedding that generalises to new people.
Which public datasets do we acquire (brief Part 1) and which do we let into training (Part 2), and
how will we know whether each one helps on the target task rather than on its own task?

## Target domain (verified at https://www.cs.cmu.edu/~keystroke/, 2026-12-03)

Laptop running Windows XP in a lab; one fixed password `.tie5Roanl` + Return; 400 repetitions over
8 sessions at least one day apart; external reference timer (±200 µs); timings given as H, DD, UD.
The referee for every data decision is CMU development cross-validation (decision 001/002): unseen
development subjects in the validation half. Results on an external set's own users are diagnostic
only.

## Decision frame

A source is judged on five questions (plan `study/plans/part1-data.md`): Q1 raw press/release/key
available; Q2 adds distinct identities; Q3 similarity to the target (device, text type, repetition,
sessions, clock); Q4 scripted download, licence, checksum; Q5 testable effect on CMU dev-CV. The core
trade-off is **similarity to the target versus number of identities**.

## Options considered

Evidence for every row: `docs/dataset_survey.md`.

| Option | For | Against |
| --- | --- | --- |
| A Aalto 136M only | The brief's starting point; raw events; ~10^5 identities; physical keyboards after filtering | Transcribed sentences, one session per person, 10–15 ms browser clock: large domain gap |
| B Aalto + KeyRecs fixed-text | KeyRecs is the closest match to the target (random 10-key password, 200 reps, 2 sessions, 99 people, CC BY 4.0, 5.7 MB); converts to `(key, hold, flight)` through the same path as CMU rows | The brief names KeyRecs as not qualifying for Part 1 (precomputed features only); own devices via a web page; clock resolution not stated; no Return key |
| C Aalto + CA-159 | Second raw-event source; 5 sessions per person (drift) | No paper; one more reader to write; transcribed paragraphs, so the same gap as Aalto |
| D Aalto + KeyRecs + CA-159 | Most data | Most work; CA-159 answers no question the other two do not |
| E GREYC-Web | Short repeated strings with raw events | No licence statement; contains logins/names (PII) |

## Proposal

**Option B.**

- **Aalto 136M (desktop)** satisfies Part 1: raw events, scripted download with SHA-256, parser with the
  five edge cases. Keyboard filter: `full` + `laptop`; touch and small keyboards dropped (wrong device
  for the target).
- **KeyRecs fixed-text** enters as a separate, clearly labelled *feature-level, target-like* source. Reading
  of the brief: it "does not qualify" for Part 1 because it cannot demonstrate raw-event parsing; the brief
  does not forbid it as training data. CMU itself is distributed in the same precomputed form. The report
  states this as a deliberate deviation.
- **CA-159** is documented as found and not used; it can be added later if a question needs it.

Domain-gap reduction done in Part 1: physical keyboards only; one representation `(key, hold, UD)` for
all sources; Aalto sentences cut into ~11-keystroke windows; clock resolution recorded per data card.

## Hypothesis and prediction (written before the experiment)

Tested in Part 2 with four arms on CMU dev-CV, same encoder and budget: no external data / KeyRecs /
Aalto / both. Decision 002 decides what counts as a real difference.

- H7: KeyRecs gives the larger gain per identity (target-like task).
- H8: Aalto helps only with windowing and fine-tuning on CMU development data; without fine-tuning it
  may not beat the no-external arm.
- A negative result for an arm is kept and reported; an arm is dropped only on CMU dev-CV evidence.

## Experiment / Evidence / Contribution

To be filled in Part 2.

## Risks and follow-ups

- An assessor may read the brief's KeyRecs sentence as a prohibition. Mitigation: results are reported
  with and without KeyRecs; option to ask the brief's authors.
- Device unknown in KeyRecs (own equipment); possible touch devices. Check demographics/metadata.
- Clock-resolution mismatch (CMU ±0.2 ms vs ~1–15 ms) could become a source cue; measured in Part 2.
