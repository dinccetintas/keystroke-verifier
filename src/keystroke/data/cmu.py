"""Load the CMU keystroke benchmark, check its layout and keep evaluation subjects locked.

The file has one row per attempt at typing ``.tie5Roanl`` followed by Return: subject,
session (1-8), repetition (1-50) and 31 timings in seconds. For each key there is a hold
time ``H.<key>``; between consecutive keys there is a keydown-keydown time ``DD.<a>.<b>``
and a keyup-keydown time ``UD.<a>.<b>`` (negative when the next key is pressed before the
previous one is released).

Lockbox (decision 001): by default only development subjects are returned. Evaluation
subjects are available only once the freeze record ``configs/eval_freeze.yaml`` exists;
the record is committed and tagged before any evaluation number is produced.

The layout checks run on the whole file. They only count rows and compare labels, they
compute nothing from evaluation subjects' timings.
"""

from pathlib import Path

import pandas as pd

from keystroke.data.download import CMU_PATH
from keystroke.data.splits import split_subjects

FREEZE_RECORD = Path("configs") / "eval_freeze.yaml"

KEYS = ["period", "t", "i", "e", "five", "Shift.r", "o", "a", "n", "l", "Return"]
ID_COLUMNS = ["subject", "sessionIndex", "rep"]
TIMING_COLUMNS = [f"H.{KEYS[0]}"] + [
    column
    for previous, key in zip(KEYS, KEYS[1:], strict=False)
    for column in (f"DD.{previous}.{key}", f"UD.{previous}.{key}", f"H.{key}")
]
COLUMNS = ID_COLUMNS + TIMING_COLUMNS

N_SUBJECTS = 51
N_SESSIONS = 8
N_REPS = 50


class SchemaError(ValueError):
    """The file does not have the layout of the published CMU benchmark."""


class EvalLockedError(PermissionError):
    """Evaluation subjects were requested before the freeze record exists."""


def validate(table: pd.DataFrame) -> None:
    """Raise ``SchemaError`` unless ``table`` has exactly the published CMU layout.

    Checked: column names and order; no missing timing; 51 subjects; every subject has
    each (session 1-8, rep 1-50) pair exactly once.
    """
    if list(table.columns) != COLUMNS:
        raise SchemaError(f"Columns differ from the CMU layout: {list(table.columns)}")
    if table[TIMING_COLUMNS].isna().any().any():
        raise SchemaError("Some timings are missing.")
    if table["subject"].nunique() != N_SUBJECTS:
        raise SchemaError(f"Expected {N_SUBJECTS} subjects, found {table['subject'].nunique()}.")
    if table.duplicated(ID_COLUMNS).any():
        raise SchemaError("Some (subject, session, rep) attempts appear more than once.")
    in_range = table["sessionIndex"].between(1, N_SESSIONS) & table["rep"].between(1, N_REPS)
    if not in_range.all():
        raise SchemaError("Some sessions or repetitions are outside 1-8 and 1-50.")
    # No duplicates and all labels in range: 400 rows per subject means the full grid.
    counts = table.groupby("subject").size()
    if (counts != N_SESSIONS * N_REPS).any():
        raise SchemaError(f"Subjects without 400 attempts: {counts[counts != 400].to_dict()}")


def load_cmu(
    path: Path = CMU_PATH,
    include_eval: bool = False,
    freeze_record: Path = FREEZE_RECORD,
) -> pd.DataFrame:
    """Return the CMU attempts of development subjects (all subjects once frozen).

    Raises:
        EvalLockedError: ``include_eval`` is set and ``freeze_record`` does not exist.
        SchemaError: the file's layout differs from the published benchmark.

    """
    if include_eval and not freeze_record.exists():
        raise EvalLockedError(
            f"Evaluation subjects are locked until {freeze_record} is committed (decision 001)."
        )
    table = pd.read_csv(path, dtype={"subject": str})
    validate(table)
    if include_eval:
        return table
    development, _ = split_subjects(table["subject"].unique())
    return table[table["subject"].isin(development)].reset_index(drop=True)
