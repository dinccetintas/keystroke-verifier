# 006 — Common keystroke representation and parser rules

- **Date:** 2026-12-03
- **Status:** proposed
- **Phase:** data

## Question

How do raw key events from different sources (CMU rows, Aalto paired rows, CA-159 event streams) become one
sequence that a single encoder can read? And what does the parser do with each of the brief's five messy
cases?

## Representation

A **segment** is an ordered list of keystrokes `(key, hold, flight)`, in seconds:

- `hold` = release − press;
- `flight` = press − release of the previous keystroke in the segment (UD). It can be negative (overlap).
  It is NaN for the first keystroke of a segment.
- DD is recovered as `hold(previous) + flight`.

Keystrokes are ordered by press time. A source unit is a CMU attempt, an Aalto sentence or a CA-159 session.
A unit becomes one or more segments: a rule that removes a keystroke or rejects a pause splits the unit there,
so **no flight is ever computed across a gap we cannot trust**.

**Key labels** use one vocabulary for all sources: printable characters as typed (case kept), and named keys
with the browser `KeyboardEvent.key` names (`Space`, `Enter`, `Backspace`, `Tab`, `Delete`, `ArrowLeft`…).
CMU keys map as `period → .`, `five → 5`, `Shift.r → R`, `Return → Enter`. A label that cannot be determined
becomes `UNK`.

## Rules for the five cases

| Case | Rule | Evidence or reason |
| --- | --- | --- |
| Overlapping keys | Kept. Flight is negative. | Information about the typist; CMU dev has negative UD in up to 32% of attempts for one pair (`UD.a.n`). |
| Modifiers (Shift, Control, Alt, AltGraph, Meta, CapsLock, NumLock) | Removed **without** splitting. The next key keeps its own times and its typed label (`R`). | Brief: CMU counts Shift as part of the `R` keystroke. CMU dev: the median of `H.Shift.r` (0.094 s) is in the range of the other keys (0.074–0.102 s), so the R keystroke's times are the `r` key's times. |
| Press without release, release without press | Events are paired per key (letters case-folded, so press `M` matches release `m`). An unpaired event is removed and the unit is split there. A pair with release < press is treated as unpaired. | Never invent a timing. |
| Auto-repeat and implausible timings | A second press of a key that is still down is an auto-repeat and is removed (without a split; the first press and the real release form the keystroke). A keystroke with hold > **0.5 s** is removed and the unit split. A flight > **5 s** splits the unit (it is a pause, not rhythm). | Thresholds: the smallest round value above the 99.99th percentile in CMU development data (hold 0.356 s, UD 4.83 s). Anything beyond what the target domain almost never shows is not typing rhythm. Development subjects only. |
| Missing key labels | Recovered from the keycode where a source gives one (Aalto: JavaScript keyCode). Otherwise `UNK`; the timing is kept. | Timing stays valid without the label. Whether the encoder uses key identity is tested in Part 2. |

Editing and navigation keys (Backspace, Delete, arrows) are kept as keystrokes with their labels. CMU has none,
because typos were retyped. Part 2 decides whether windows may contain them.

**CMU is never filtered.** The protocol scores every CMU attempt. CMU rows convert to one segment of 11
keystrokes with no rule applied, and they must convert back to the same 31 features (round-trip test).

Every rule increments a counter per source. The counts go to the data cards.

## Hypothesis and prediction (written before parsing)

- P6: the CMU round trip reproduces all 31 features within 1e-9 s.
- P7: the external sources show a higher rate of negative flight than CMU development data, because they are
  transcription of familiar words, not a random password.
- P8: unpaired events are below 1% of keystrokes in each external source. If a source is above that, the pairing
  rule is reviewed; the threshold is not loosened.

## Options considered

| Option | For | Against |
| --- | --- | --- |
| Flight = DD | Always positive | Cannot express overlap, which is how the brief defines the case |
| Flight = UD (chosen) | Expresses overlap; DD is recoverable | Negative values need care in models |
| Fill unpaired events by imputation | Keeps more data | Invents timings the encoder would learn |
| Drop whole units with any defect | Simplest | Discards most long Aalto and CA-159 units |
| Split units at defects (chosen) | Keeps data and never bridges a bad gap | Produces short segments; Part 2 windows handle them |

## Risks and follow-ups

- Thresholds come from a password-typing lab. Transcription typists may legitimately be slower. The counters
  show how many keystrokes each rule removes. If a rule removes more than a few percent of a source, it is revisited
  with a new decision, not silently changed.
- Label vocabularies differ between sources (Aalto tokens, CA-159 `key` values). Mapping tables are tested.
