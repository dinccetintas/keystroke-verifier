"""A/A arm for measuring the noise floor: same detector, resampled enrolment rows.

Two arms built with ``resampled_fit`` under different seeds are equally good in
expectation, so any difference between them is chance. Comparing one resampled arm with
the plain detector would not be a fair A/A: a template from rows drawn with replacement
holds only about 63% distinct attempts, so it is slightly worse on purpose.
"""

from collections.abc import Callable

import numpy as np

from keystroke.eval.scoring import Fit, Template


def resampled_fit(fit: Fit, seed: int) -> Callable[[np.ndarray], Template]:
    """Wrap ``fit`` so each call fits on its enrolment rows drawn with replacement.

    The wrapper keeps one generator, so a fixed seed and a fixed calling order (as in
    ``score_group``) reproduce the same templates.
    """
    rng = np.random.default_rng(seed)

    def fit_resampled(enrolment: np.ndarray) -> Template:
        return fit(enrolment[rng.integers(0, len(enrolment), len(enrolment))])

    return fit_resampled
