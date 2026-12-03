"""Tests for the scaled Manhattan baseline (brief, Part 3; wiki 04; decision 003)."""

import numpy as np
import pytest

from keystroke.verify.baseline import MAD_FLOOR, ScaledManhattan

ENROL = np.array([[0.10, 0.20], [0.14, 0.40]])  # wiki 04's worked example


def test_hand_computed_example():
    template = ScaledManhattan.fit(ENROL)

    np.testing.assert_allclose(template.mean, [0.12, 0.30])
    np.testing.assert_allclose(template.mad, [0.02, 0.10])
    np.testing.assert_allclose(template.score(np.array([[0.16, 0.30]])), [-2.0])


def test_the_mean_vector_gets_the_highest_possible_score_zero():
    template = ScaledManhattan.fit(ENROL)

    assert template.score(template.mean[None, :])[0] == 0.0


def test_closer_attempts_score_higher():
    """Higher score = more likely genuine, which is what the brief's scorer expects."""
    template = ScaledManhattan.fit(ENROL)

    near, far = template.score(np.array([[0.13, 0.31], [0.20, 0.60]]))

    assert near > far


def test_rescaling_a_feature_does_not_change_the_score():
    rng = np.random.default_rng(0)
    enrol, test = rng.uniform(0.05, 0.5, (10, 31)), rng.uniform(0.05, 0.5, (5, 31))
    factor = np.ones(31)
    factor[3] = 1000.0  # seconds to milliseconds for one feature

    before = ScaledManhattan.fit(enrol).score(test)
    after = ScaledManhattan.fit(enrol * factor).score(test * factor)

    np.testing.assert_allclose(before, after)


def test_constant_feature_is_floored_and_counted():
    enrol = np.array([[0.10, 0.20], [0.10, 0.40]])  # first feature never varies

    template = ScaledManhattan.fit(enrol)
    scores = template.score(np.array([[0.1004, 0.30]]))

    assert MAD_FLOOR == 0.0002
    assert template.n_floored == 1
    np.testing.assert_allclose(template.mad, [MAD_FLOOR, 0.10])
    np.testing.assert_allclose(scores, [-2.0])  # 0.0004 / 0.0002 + 0
    assert np.isfinite(scores).all()


def test_mad_above_the_floor_is_left_alone():
    assert ScaledManhattan.fit(ENROL).n_floored == 0


def test_feature_count_mismatch_is_rejected():
    template = ScaledManhattan.fit(ENROL)

    with pytest.raises(ValueError):
        template.score(np.zeros((1, 3)))
