"""Tests for the A/A arm: a template fitted on enrolment rows resampled with replacement."""

import numpy as np

from keystroke.eval.aa import resampled_fit
from keystroke.verify.baseline import ScaledManhattan

ENROL = np.random.default_rng(0).uniform(0.05, 0.5, (200, 31))


def test_same_seed_gives_the_same_sequence_of_templates():
    first, second = (
        resampled_fit(ScaledManhattan.fit, seed=1),
        resampled_fit(ScaledManhattan.fit, seed=1),
    )

    for _ in range(3):
        np.testing.assert_array_equal(first(ENROL).mean, second(ENROL).mean)


def test_different_seeds_give_different_templates():
    a = resampled_fit(ScaledManhattan.fit, seed=1)(ENROL)
    b = resampled_fit(ScaledManhattan.fit, seed=2)(ENROL)

    assert not np.array_equal(a.mean, b.mean)


def test_template_is_built_from_enrolment_rows_only_with_repeats():
    """Resampling keeps the row count and only reuses rows that were given."""
    seen = []

    def spy(rows):
        seen.append(rows)
        return ScaledManhattan.fit(rows)

    resampled_fit(spy, seed=3)(ENROL)
    rows = seen[0]

    assert rows.shape == ENROL.shape
    assert all((ENROL == row).all(axis=1).any() for row in rows)
    assert len(np.unique(rows, axis=0)) < len(ENROL)  # some rows drawn twice
