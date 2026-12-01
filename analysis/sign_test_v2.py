"""Repository-only two-sided sign test with one final conversion to binary64."""

from __future__ import annotations

from analysis.calibration.e2_base_grid import exact_conditional_p_value


def sign_test_v2(deltas: list[float]) -> tuple[int, int, int, float]:
    """Return wins, losses, ties and the rounded two-sided exact p-value."""
    wins = sum(1 for delta in deltas if delta > 0)
    losses = sum(1 for delta in deltas if delta < 0)
    ties = sum(1 for delta in deltas if delta == 0)
    if abs(wins - losses) <= 1:
        return wins, losses, ties, 1.0

    # By symmetry the shorter upper tail is the tail on the more frequent sign.
    major, minor = max(wins, losses), min(wins, losses)
    tail = exact_conditional_p_value(major, minor)
    return wins, losses, ties, float(2 * tail)
