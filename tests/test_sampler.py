"""Tests for one-source P x K batches and the source mixer (decisions 007 and 008, item 6)."""

import numpy as np
import pytest

from keystroke.models.sampler import PKSampler, SourceMixer


def population(units_per_person, windows_per_unit=3):
    """Subject and unit labels of a toy window table."""
    subject, unit = [], []
    for person, n_units in enumerate(units_per_person):
        for u in range(n_units):
            subject += [f"p{person}"] * windows_per_unit
            unit += [f"u{u}"] * windows_per_unit
    return np.array(subject), np.array(unit)


SUBJECT, UNIT = population([5] * 20)


def test_batch_holds_p_persons_with_k_windows_from_k_different_units():
    batch = PKSampler(SUBJECT, UNIT, p=8, k=4, seed=0).batch()

    assert batch.shape == (32,)
    persons = SUBJECT[batch].reshape(8, 4)
    assert (persons == persons[:, :1]).all()  # person-major blocks of K
    assert len(set(persons[:, 0])) == 8
    units = UNIT[batch].reshape(8, 4)
    assert all(len(set(row)) == 4 for row in units)


def test_same_seed_same_batches_different_seed_different_batches():
    a, b, c = (PKSampler(SUBJECT, UNIT, p=4, k=2, seed=s) for s in (1, 1, 2))

    first = [a.batch() for _ in range(3)]
    np.testing.assert_array_equal(np.stack(first), np.stack([b.batch() for _ in range(3)]))
    assert not np.array_equal(np.stack(first), np.stack([c.batch() for _ in range(3)]))


def test_persons_with_fewer_than_k_units_are_never_drawn():
    subject, unit = population([2, 2, 5, 5, 5])
    sampler = PKSampler(subject, unit, p=3, k=3, seed=0)

    drawn = {s for _ in range(50) for s in subject[sampler.batch()]}

    assert drawn == {"p2", "p3", "p4"}
    assert sampler.n_persons == 3


def test_too_few_eligible_persons_is_an_error():
    subject, unit = population([2, 5, 5])

    with pytest.raises(ValueError):
        PKSampler(subject, unit, p=3, k=3, seed=0)


def test_persons_are_drawn_with_equal_chance_whatever_their_window_count():
    """Decision 008, item 6: a heavy typist is not drawn more often."""
    subject, unit = population([5] * 10, windows_per_unit=1)
    heavy_s, heavy_u = population([5], windows_per_unit=50)
    subject = np.concatenate([subject, np.char.add(heavy_s, "-heavy")])
    unit = np.concatenate([unit, heavy_u])
    sampler = PKSampler(subject, unit, p=2, k=2, seed=0)

    drawn = np.concatenate([subject[sampler.batch()][::2] for _ in range(3000)])

    share = np.mean(drawn == "p0-heavy")
    assert share == pytest.approx(1 / 11, abs=0.015)


def test_windows_within_a_unit_are_all_reachable():
    sampler = PKSampler(SUBJECT, UNIT, p=20, k=5, seed=0)

    seen = np.unique(np.concatenate([sampler.batch() for _ in range(40)]))

    assert len(seen) == len(SUBJECT)


def test_mixer_keeps_one_source_per_batch_in_proportion_to_windows():
    small_s, small_u = population([5] * 6)
    samplers = {
        "big": PKSampler(SUBJECT, UNIT, p=4, k=2, seed=1),
        "small": PKSampler(small_s, small_u, p=4, k=2, seed=2),
    }
    mixer = SourceMixer(samplers, weights={"big": 97, "small": 3}, seed=0)

    draws = [mixer.batch() for _ in range(4000)]

    assert {source for source, _ in draws} == {"big", "small"}
    share = np.mean([source == "small" for source, _ in draws])
    assert share == pytest.approx(0.03, abs=0.01)
    for source, batch in draws[:50]:
        labels = {"big": SUBJECT, "small": small_s}[source]
        assert batch.max() < len(labels)


def test_mixer_with_one_source_always_returns_it():
    mixer = SourceMixer({"cmu": PKSampler(SUBJECT, UNIT, p=2, k=2, seed=0)}, {"cmu": 1}, seed=0)

    assert {mixer.batch()[0] for _ in range(10)} == {"cmu"}
