"""One-source P x K batches for metric learning (decisions 007 and 008, item 6).

A batch holds P persons and K windows of each, so it contains both same-person and
different-person pairs. Persons are drawn with equal chance, whatever their window count. A
person's K windows come from K different units (sentences, sessions or attempts), so a positive
pair never shares a text or a sitting: the encoder cannot match a person by what was typed or by
the state of one session. Within a unit, each window is equally likely.

``SourceMixer`` picks one source per batch, so no batch mixes sources (decision 005); in arm A3
the weights are the sources' window counts, as if they were pooled.
"""

from collections.abc import Mapping

import numpy as np
import pandas as pd


class PKSampler:
    """Draw batches of P persons x K windows from K different units of each person."""

    def __init__(self, subject: np.ndarray, unit: np.ndarray, p: int, k: int, seed: int) -> None:
        """Index the windows by person and unit; only persons with at least K units are kept.

        Raises:
            ValueError: fewer than P persons have K units.

        """
        groups = pd.DataFrame({"subject": subject, "unit": unit}).groupby(
            ["subject", "unit"], sort=True
        )
        by_person: dict[str, list[np.ndarray]] = {}
        for (person, _), index in groups.indices.items():
            by_person.setdefault(person, []).append(np.asarray(index))
        self._persons = [units for units in by_person.values() if len(units) >= k]
        if len(self._persons) < p:
            raise ValueError(f"Only {len(self._persons)} persons have {k} units; need {p}.")
        self.p, self.k = p, k
        self._rng = np.random.default_rng(seed)

    @property
    def n_persons(self) -> int:
        """Number of persons that can be drawn."""
        return len(self._persons)

    def batch(self) -> np.ndarray:
        """Window indices, ``(P * K,)``, in person-major blocks of K."""
        out = np.empty(self.p * self.k, dtype=np.int64)
        persons = self._rng.choice(len(self._persons), size=self.p, replace=False)
        for i, person in enumerate(persons):
            units = self._persons[person]
            for j, u in enumerate(self._rng.choice(len(units), size=self.k, replace=False)):
                out[i * self.k + j] = units[u][self._rng.integers(len(units[u]))]
        return out


class SourceMixer:
    """Pick one source per batch with probability proportional to its weight."""

    def __init__(
        self, samplers: Mapping[str, PKSampler], weights: Mapping[str, float], seed: int
    ) -> None:
        """Keep the samplers and normalise the weights over the same sources."""
        self._names = sorted(samplers)
        self._samplers = samplers
        total = sum(weights[name] for name in self._names)
        self._probs = np.array([weights[name] / total for name in self._names])
        self._rng = np.random.default_rng(seed)

    def batch(self) -> tuple[str, np.ndarray]:
        """Return the chosen source and a batch of window indices into that source."""
        name = self._names[self._rng.choice(len(self._names), p=self._probs)]
        return name, self._samplers[name].batch()
