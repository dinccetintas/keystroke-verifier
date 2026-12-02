"""Tests for scoring a group of subjects into the brief's scores.csv layout."""

import numpy as np
import pandas as pd
import pytest

from evaluate import evaluate
from keystroke.data.cmu import TIMING_COLUMNS
from keystroke.eval.scoring import SCORE_COLUMNS, score_group
from keystroke.verify.baseline import ScaledManhattan

GROUP = [f"s{i:03d}" for i in range(2, 19)]  # 17 subjects


def separable_table(subjects, spread=0.005, seed=0):
    """Every subject types around their own centre, far from everyone else's."""
    rng = np.random.default_rng(seed)
    frames = []
    for i, subject in enumerate(subjects):
        ids = pd.DataFrame(
            [(subject, s, r) for s in range(1, 9) for r in range(1, 51)],
            columns=["subject", "sessionIndex", "rep"],
        )
        timings = rng.normal(0.1 + 0.05 * i, spread, (400, len(TIMING_COLUMNS)))
        frames.append(pd.concat([ids, pd.DataFrame(timings, columns=TIMING_COLUMNS)], axis=1))
    return pd.concat(frames, ignore_index=True)


@pytest.fixture(scope="module")
def scored():
    scores, templates = score_group(separable_table(GROUP), GROUP, ScaledManhattan.fit)
    return scores, templates


def test_columns_match_the_brief(scored):
    scores, _ = scored

    assert SCORE_COLUMNS == [
        "subject",
        "enroll_k",
        "attempt_subject",
        "sessionIndex",
        "rep",
        "label",
        "score",
    ]
    assert list(scores.columns) == SCORE_COLUMNS


def test_17_subjects_give_28560_rows(scored):
    scores, _ = scored

    assert len(scores) == 28_560
    assert (scores.groupby(["subject", "enroll_k"]).size() == 840).all()


def test_genuine_rows_are_own_attempts_and_impostor_rows_are_others(scored):
    scores, _ = scored
    same = scores["subject"] == scores["attempt_subject"]

    assert (same == (scores["label"] == 1)).all()


def test_one_template_per_subject_and_enrolment_size(scored):
    _, templates = scored

    assert set(templates) == {(s, k) for s in GROUP for k in (10, 200)}


def test_separable_subjects_score_perfectly_with_the_reference_scorer(scored):
    """End to end: right template, right sign, right labels, or AUC falls."""
    scores, _ = scored

    table = evaluate(scores)

    assert (table["auc"] > 0.999).all()


def test_subjects_outside_the_group_do_not_change_the_scores():
    """Training-half subjects in the table must not leak into a validation half's scores."""
    alone = score_group(separable_table(GROUP), GROUP, ScaledManhattan.fit)[0]
    extra = separable_table(GROUP + ["s090"])
    with_extra = score_group(extra, GROUP, ScaledManhattan.fit)[0]

    pd.testing.assert_frame_equal(alone, with_extra)
