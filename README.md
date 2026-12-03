# Keystroke verifier

A keystroke-dynamics verifier built end to end: public data acquisition, a parser
from raw key events, an embedding, a per-user classifier and a leakage-free
evaluation on the CMU Keystroke Dynamics Benchmark.

**Status:** project skeleton. Sections below are filled in as each phase lands.

## Setup

Python 3.13, environment locked with [uv](https://docs.astral.sh/uv/).

```bash
make setup
```

```bash
make test
```

## Layout

| Path | Contents |
| --- | --- |
| `evaluate.py` | The brief's reference scorer, byte-for-byte. Not edited, not reformatted. |
| `src/keystroke/` | Library code: data, evaluation, verifiers, models. |
| `tests/` | Parser edge cases, protocol invariants, leakage checks. |
| `configs/` | One YAML file per experiment. |
| `docs/decisions/` | One record per decision: question, hypothesis, evidence, contribution. |
| `docs/data_cards/` | One page per dataset used. |
| `docs/report/` | The report (at most 4 pages). |
| `outputs/scores/` | `scores.csv` files for the baseline and the best model. |
| `data/` | Not committed. Only checksums and selected user ID lists are tracked. |

## Data

Three sources, one representation. CMU is the target; Aalto 136M (desktop) and CA-159 are the Part 1 data
(decision `docs/decisions/005-external-data.md`). One page each in `docs/data_cards/`. What else was found and why
it was not used (KeyRecs, BB-MAS, EmoSurv, GREYC-Web, KeySense, mobile sets, request-only sets) is in
`docs/dataset_survey.md`.

```bash
make data
```

```bash
make data-external
```

```bash
make parse-external
```

`make data` fetches CMU, and `make data-external` fetches Aalto (1.6 GB) and CA-159 (12.6 MB). Each download is
checked against `data/checksums.sha256` and refused on mismatch. `make parse-external` writes
`data/processed/{aalto,ca159}.parquet`, a per-source counter report and `data_card_stats.json`. It parses CA-159 and a
seeded 20,000 Aalto participants in about a minute. The selected IDs and their train/val split are committed
(`data/*_user_ids.txt`). Raw and parsed data are never committed.

**Representation** (decision 006). A unit (CMU attempt, Aalto sentence, CA-159 session) becomes one or more segments.
A segment is a list of keystrokes `(key, shifted, hold, flight, t_press)`. `key` is the case-folded physical key,
`shifted` says Shift or AltGraph was down, `hold` = release − press, and `flight` = press − previous release (UD),
all in seconds. A timing that cannot be trusted is NaN, not invented. Segments are split only where typing was
interrupted, so no flight crosses an interruption. A CMU row becomes one 11-keystroke segment and converts back to
the same 31 features (tested).

**What the parser does with each messy case** (`src/keystroke/data/keystrokes.py`; tests in
`tests/test_keystrokes.py`):

| Case | What the parser does |
| --- | --- |
| Overlapping keys | Kept: flight is negative. Keystrokes are ordered by press time (stable sort), and presses and releases are paired per physical key, first in, first out. |
| Modifiers | Shift and AltGraph are removed and set `shifted` on the keys pressed while they are down, as CMU folds Shift into `R`. CapsLock and NumLock are ignored. Control, Alt or Meta followed by a key is a shortcut: that key is removed and the segment split. If the command key's release is lost, it affects only the next key, so a lost key-up cannot swallow a session. |
| Missing events | A release with no press is dropped. A press with no release keeps its key; its hold and the next flight become NaN. Sources that already pair press and release in one row (Aalto) are never paired again. |
| Auto-repeat and implausible timings | A press of a key already down is ignored, so the hold runs to the real release. A hold over 0.5 s becomes NaN, and so does the next flight. A flight over 5 s (a pause) splits the segment. Editing and navigation keys split the segment. Each Backspace removes the keystroke it deleted (Ctrl+Backspace removes the word). |
| Missing or wrong key labels | Aalto keys come from the JavaScript keycode, not the often wrong or empty LETTER column. Unknown codes and `Unidentified` keys become `UNK`, with their timing kept. Unreadable rows are removed and split the segment. |

Every rule increments a counter; the counts per source are in the data cards. CMU rows are never filtered.

## Reproducing the results

To be written when the pipeline exists: the single command, expected runtime and
the tolerance within which metrics are reproduced.
