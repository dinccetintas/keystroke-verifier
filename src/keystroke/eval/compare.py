"""Decision 002 rule: decide whether one arm is really better than another on dev-CV.

Inputs are per-fold metric tables (``evaluate`` output with ``repeat`` and ``half`` columns),
one per arm, covering the same 10 folds. The primary metric is pooled AUC averaged over
``enroll_k``; a difference is real only if its 10-fold mean exceeds the threshold, it is
positive in at least 8 folds, and neither guardrail (EER, FNR@TNR99, pooled, mean over k)
worsens by more than its limit. The threshold is three times the A/A spread (decision 002,
amendment 1: 200 pairs, sd 0.0034); decision 007 may raise it for seed noise.
"""

from dataclasses import dataclass

import pandas as pd

POOLED = "pooled (one global threshold)"
PRIMARY = "auc"
THRESHOLD = 0.011
MIN_FOLDS_POSITIVE = 8
# Guardrails: a higher value is worse for both; the limit is the largest allowed worsening.
GUARDRAILS = {"eer": 0.005, "fnr@tnr0.99": 0.02}
FOLD = ["repeat", "half"]


@dataclass(frozen=True)
class Comparison:
    """Candidate minus reference on the primary metric, with the verdict."""

    mean_difference: float
    folds_positive: int
    n_folds: int
    per_k: dict[int, float]
    guardrail_worsening: dict[str, float]
    verdict: str  # "real", "inconclusive" or "rejected by guardrail"


def _pooled(fold_metrics: pd.DataFrame) -> pd.DataFrame:
    return fold_metrics[fold_metrics["view"] == POOLED]


def compare_arms(
    candidate: pd.DataFrame, reference: pd.DataFrame, threshold: float = THRESHOLD
) -> Comparison:
    """Apply the decision 002 rule to ``candidate - reference``.

    Raises:
        ValueError: the arms do not cover the same folds and enrolment sizes.

    """
    cand = _pooled(candidate).set_index([*FOLD, "enroll_k"]).sort_index()
    ref = _pooled(reference).set_index([*FOLD, "enroll_k"]).sort_index()
    if not cand.index.equals(ref.index):
        raise ValueError("Both arms must cover the same folds and enrolment sizes.")

    metrics = [PRIMARY, *GUARDRAILS]
    diff = cand[metrics] - ref[metrics]
    per_fold = diff.groupby(level=FOLD).mean()  # mean over enroll_k within each fold
    mean_difference = float(per_fold[PRIMARY].mean())
    folds_positive = int((per_fold[PRIMARY] > 0).sum())
    worsening = {m: float(per_fold[m].mean()) for m in GUARDRAILS}

    if mean_difference > threshold and folds_positive >= MIN_FOLDS_POSITIVE:
        guard_ok = all(worsening[m] <= limit for m, limit in GUARDRAILS.items())
        verdict = "real" if guard_ok else "rejected by guardrail"
    else:
        verdict = "inconclusive"
    per_k = diff[PRIMARY].groupby(level="enroll_k").mean()
    return Comparison(
        mean_difference=mean_difference,
        folds_positive=folds_positive,
        n_folds=len(per_fold),
        per_k={int(k): float(v) for k, v in per_k.items()},
        guardrail_worsening=worsening,
        verdict=verdict,
    )
