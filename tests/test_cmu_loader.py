"""Tests for the CMU loader: schema checks and the evaluation lockbox.

Most tests use a synthetic file with the real layout (51 subjects x 8 sessions x 50 reps,
same 34 columns), so they need neither the network nor the real data.
"""

import numpy as np
import pandas as pd
import pytest

from keystroke.data.cmu import (
    COLUMNS,
    TIMING_COLUMNS,
    EvalLockedError,
    SchemaError,
    load_cmu,
)
from keystroke.data.download import CMU_PATH
from keystroke.data.splits import split_subjects

SUBJECTS = [f"s{i:03d}" for i in range(2, 53)]  # 51 synthetic IDs
DEV, EVAL = split_subjects(SUBJECTS)


def synthetic_table():
    rows = [(s, session, rep) for s in SUBJECTS for session in range(1, 9) for rep in range(1, 51)]
    table = pd.DataFrame(rows, columns=["subject", "sessionIndex", "rep"])
    rng = np.random.default_rng(0)
    timings = pd.DataFrame(
        rng.uniform(0.05, 0.5, (len(table), len(TIMING_COLUMNS))), columns=TIMING_COLUMNS
    )
    return pd.concat([table, timings], axis=1)


@pytest.fixture
def csv_path(tmp_path):
    path = tmp_path / "cmu.csv"
    synthetic_table().to_csv(path, index=False)
    return path


def write(tmp_path, table):
    path = tmp_path / "broken.csv"
    table.to_csv(path, index=False)
    return path


def test_column_list_has_three_ids_and_31_timings():
    assert len(COLUMNS) == 34
    assert COLUMNS[:4] == ["subject", "sessionIndex", "rep", "H.period"]
    assert COLUMNS[-1] == "H.Return"


def test_default_returns_development_subjects_only(csv_path, tmp_path):
    data = load_cmu(csv_path, freeze_record=tmp_path / "absent.yaml")

    assert sorted(data["subject"].unique()) == DEV
    assert len(data) == len(DEV) * 400
    assert list(data.columns) == COLUMNS


def test_eval_subjects_are_locked_without_a_freeze_record(csv_path, tmp_path):
    with pytest.raises(EvalLockedError):
        load_cmu(csv_path, include_eval=True, freeze_record=tmp_path / "absent.yaml")


def test_eval_subjects_load_once_the_freeze_record_exists(csv_path, tmp_path):
    freeze = tmp_path / "eval_freeze.yaml"
    freeze.write_text("frozen: true\n")

    data = load_cmu(csv_path, include_eval=True, freeze_record=freeze)

    assert sorted(data["subject"].unique()) == SUBJECTS


def test_wrong_column_order_is_rejected(tmp_path):
    table = synthetic_table()
    swapped = COLUMNS[:3] + [COLUMNS[4], COLUMNS[3]] + COLUMNS[5:]

    with pytest.raises(SchemaError):
        load_cmu(write(tmp_path, table[swapped]), freeze_record=tmp_path / "absent.yaml")


def test_missing_attempt_is_rejected(tmp_path):
    table = synthetic_table().drop(index=5)

    with pytest.raises(SchemaError):
        load_cmu(write(tmp_path, table), freeze_record=tmp_path / "absent.yaml")


def test_duplicated_attempt_is_rejected_even_when_row_count_is_right(tmp_path):
    table = synthetic_table()
    table.loc[1, "rep"] = 1  # session 1 now has rep 1 twice and no rep 2: still 400 rows

    with pytest.raises(SchemaError):
        load_cmu(write(tmp_path, table), freeze_record=tmp_path / "absent.yaml")


def test_wrong_subject_count_is_rejected(tmp_path):
    """A missing subject would shift the split, so the loader insists on 51."""
    table = synthetic_table()
    table = table[table["subject"] != SUBJECTS[-1]]

    with pytest.raises(SchemaError):
        load_cmu(write(tmp_path, table), freeze_record=tmp_path / "absent.yaml")


def test_missing_timing_is_rejected(tmp_path):
    table = synthetic_table()
    table.loc[10, "H.t"] = np.nan

    with pytest.raises(SchemaError):
        load_cmu(write(tmp_path, table), freeze_record=tmp_path / "absent.yaml")


@pytest.mark.skipif(not CMU_PATH.exists(), reason="CMU file not downloaded (make data)")
def test_real_file_loads_34_development_subjects(tmp_path):
    header = CMU_PATH.open().readline().strip().split(",")

    data = load_cmu(CMU_PATH, freeze_record=tmp_path / "absent.yaml")

    assert header == COLUMNS
    assert data["subject"].nunique() == 34
    assert len(data) == 34 * 400
    assert not set(data["subject"]) & {"s004", "s008"}
