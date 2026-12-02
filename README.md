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

## Reproducing the results

To be written when the pipeline exists: the single command, expected runtime and
the tolerance within which metrics are reproduced.
