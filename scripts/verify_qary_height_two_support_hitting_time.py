#!/usr/bin/env python3
"""Verify exact support hitting times and the algebraic horizon boundary."""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_support_hitting_time/results.json")
PROTOCOL_COMMIT = "d31b9b0e8d9491d2339ed651c20ccedea12cd33d"
SEALED = (
    (62, 31, Fraction(1, 2), Fraction(1, 232_714_176_627_630_544)),
    (66, 24, Fraction(9, 10), Fraction(335_554_832_057, 974_281_839_948_214)),
    (70, 30, Fraction(1, 2), Fraction(15_466_424_903, 9_348_856_484_721_903_786)),
    (
        74,
        28,
        Fraction(19, 20),
        Fraction(6_485_348_209_971_775, 436_532_641_083_906_552_458),
    ),
)


def support_distribution(m: int, n: int) -> dict[int, Fraction]:
    if n == 0:
        return {0: Fraction(1)}
    denominator = math.comb(m + n - 1, n)
    return {
        k: Fraction(math.comb(m, k) * math.comb(n - 1, k - 1), denominator)
        for k in range(1, min(m, n) + 1)
    }


def hitting_cdf(m: int, target: int, n: int) -> Fraction:
    if not 0 <= target <= m:
        raise ValueError("target must lie in [0,m]")
    if n < 0:
        return Fraction()
    if target == 0:
        return Fraction(1)
    return sum(
        (value for support, value in support_distribution(m, n).items() if support >= target),
        Fraction(),
    )


def hitting_mass(m: int, target: int, n: int) -> Fraction:
    if not 0 <= target <= m:
        raise ValueError("target must lie in [0,m]")
    if target == 0:
        return Fraction(int(n == 0))
    if target == 1:
        return Fraction(int(n == 1))
    if n < target:
        return Fraction()
    numerator = target * math.comb(m, target) * math.comb(n - 2, target - 2)
    denominator = n * math.comb(m + n - 1, n)
    return Fraction(numerator, denominator)


def minimal_valid_budget(m: int, target: int, confidence: Fraction) -> int | None:
    if not 0 <= confidence <= 1:
        raise ValueError("confidence must lie in [0,1]")
    if hitting_cdf(m, target, m) < confidence:
        return None
    lo, hi = 0, m
    while lo < hi:
        mid = (lo + hi) // 2
        if hitting_cdf(m, target, mid) >= confidence:
            hi = mid
        else:
            lo = mid + 1
    return lo


def full_support_success(m: int) -> Fraction:
    return Fraction(1, math.comb(2 * m - 1, m))


def expected_hitting_time(m: int, target: int) -> Fraction | None:
    if not 1 <= target <= m:
        raise ValueError("target must lie in [1,m]")
    if target == m:
        return None
    return Fraction(1) + Fraction(m * (m - 1), m - target) - m


def fixed_support_time_sum(m: int, support: int) -> Fraction | None:
    """Sum P(R_n=support) over n>=1; None denotes harmonic divergence."""
    if not 1 <= support <= m - 1:
        raise ValueError("support must lie in [1,m-1]")
    if support == m - 1:
        return None
    return Fraction(m * (m - 1), (m - support) * (m - support - 1))


def direct_sequence_mass(m: int, target: int, n: int) -> Fraction:
    aggregate = Fraction()
    for sequence in itertools.product(range(m), repeat=n):
        counts = [0] * m
        probability = Fraction(1)
        prior_support = 0
        for step, colour in enumerate(sequence):
            probability *= Fraction(counts[colour] + 1, m + step)
            counts[colour] += 1
            if step == n - 2:
                prior_support = sum(value > 0 for value in counts)
        support = sum(value > 0 for value in counts)
        if prior_support < target <= support:
            aggregate += probability
    return aggregate


def sealed_record(case: tuple[object, ...]) -> dict[str, object]:
    q, target, confidence, expected_best = case
    assert isinstance(q, int) and isinstance(target, int)
    assert isinstance(confidence, Fraction) and isinstance(expected_best, Fraction)
    m = q // 2
    best = hitting_cdf(m, target, m)
    budget = minimal_valid_budget(m, target, confidence)
    assert best == expected_best
    assert budget is None
    full = full_support_success(m)
    if target == m:
        assert best == full
    return {
        "q": q,
        "target_support": target,
        "confidence": [confidence.numerator, confidence.denominator],
        "feasible": False,
        "least_n": None,
        "largest_central_mass": None,
        "best_success": [best.numerator, best.denominator],
        "full_support_success": [full.numerator, full.denominator],
    }


def main() -> None:
    row_checks = 0
    first_passage_checks = 0
    planner_checks = 0
    full_support_checks = 0
    mean_boundary_checks = 0
    for m in range(1, 41):
        for n in range(m + 1):
            row = support_distribution(m, n)
            assert sum(row.values(), Fraction()) == 1
            row_checks += 1
        for target in range(1, m + 1):
            previous = Fraction()
            for n in range(m + 1):
                current = hitting_cdf(m, target, n)
                assert current - previous == hitting_mass(m, target, n)
                assert previous <= current
                previous = current
                first_passage_checks += 1
            for denominator in (2, 3, 5, 10):
                confidence = Fraction(denominator - 1, denominator)
                budget = minimal_valid_budget(m, target, confidence)
                if budget is not None:
                    assert hitting_cdf(m, target, budget) >= confidence
                    assert budget == 0 or hitting_cdf(m, target, budget - 1) < confidence
                else:
                    assert hitting_cdf(m, target, m) < confidence
                planner_checks += 1
        assert hitting_cdf(m, m, m) == full_support_success(m)
        full_support_checks += 1
        if m >= 2:
            for target in range(1, m):
                expected = 1 + sum(
                    (fixed_support_time_sum(m, k) for k in range(1, target)),
                    Fraction(),
                )
                assert expected == expected_hitting_time(m, target)
                mean_boundary_checks += 1
            assert fixed_support_time_sum(m, m - 1) is None
            assert expected_hitting_time(m, m) is None
            mean_boundary_checks += 1

    direct_sequence_checks = 0
    for m in range(2, 6):
        for target in range(2, m + 1):
            for n in range(target, min(m + 1, 6)):
                assert direct_sequence_mass(m, target, n) == hitting_mass(m, target, n)
                direct_sequence_checks += 1

    payload = {
        "schema_version": 1,
        "status": "passed",
        "protocol_commit": PROTOCOL_COMMIT,
        "theorem": "exact support first-passage law and algebraic horizon boundary",
        "largest_regression_q": 80,
        "row_checks": row_checks,
        "first_passage_checks": first_passage_checks,
        "planner_checks": planner_checks,
        "full_support_checks": full_support_checks,
        "mean_boundary_checks": mean_boundary_checks,
        "direct_sequence_checks": direct_sequence_checks,
        "full_support_boundary": "1/C(2m-1,m)",
        "finite_mean_boundary": "E[tau_r]=1+m(m-1)/(m-r)-m for r<m; E[tau_m]=infinity",
        "sealed_cases": [sealed_record(case) for case in SEALED],
        "preserved_negative": "all four prospectively sealed targets are infeasible inside n<=m",
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
