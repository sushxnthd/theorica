#!/usr/bin/env python3
"""Verify the exact support-reward versus noncentral-cost policy."""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_support_utility_policy/results.json")
PROTOCOL_COMMIT = "cdde47fe72f1ed87a748ddb0cf27b363df7ab42d"
SEALED = (
    (82, Fraction(1, 4), (41,), Fraction(3403, 324)),
    (86, Fraction(3, 2), (0,), Fraction(0)),
    (90, Fraction(2, 5), (26,), Fraction(221, 35)),
    (94, Fraction(1081, 1770), (13, 14), Fraction(4277, 1770)),
)


def expected_support(m: int, n: int) -> Fraction:
    if m < 2 or not 0 <= n <= m:
        raise ValueError("require m>=2 and n in [0,m]")
    return Fraction() if n == 0 else Fraction(m * n, m + n - 1)


def marginal_support(m: int, n: int) -> Fraction:
    """Expected support gained by moving from budget n to n+1."""
    if m < 2 or not 0 <= n < m:
        raise ValueError("require m>=2 and n in [0,m)")
    return Fraction(m * (m - 1), (m + n) * (m + n - 1))


def utility(m: int, n: int, price: Fraction) -> Fraction:
    if price < 0:
        raise ValueError("price must be nonnegative")
    return expected_support(m, n) - price * n


def optimal_budgets(m: int, price: Fraction) -> tuple[int, ...]:
    """Exact optimizer using only an integer marginal-boundary predicate."""
    if m < 2:
        raise ValueError("require m>=2")
    if price < 0:
        raise ValueError("price must be nonnegative")
    if price == 0:
        return (m,)
    p, q = price.numerator, price.denominator
    lo, hi = m, 2 * m - 1
    if p * lo * (lo - 1) > q * m * (m - 1):
        return (0,)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if p * mid * (mid - 1) <= q * m * (m - 1):
            lo = mid
        else:
            hi = mid - 1
    y = lo
    if p * y * (y - 1) == q * m * (m - 1):
        return (y - m, y - m + 1)
    return (y - m + 1,)


def direct_optimal_budgets(m: int, price: Fraction) -> tuple[int, ...]:
    values = [utility(m, n, price) for n in range(m + 1)]
    best = max(values)
    return tuple(n for n, value in enumerate(values) if value == best)


def support_distribution(m: int, n: int) -> dict[int, Fraction]:
    if n == 0:
        return {0: Fraction(1)}
    denominator = math.comb(m + n - 1, n)
    return {
        support: Fraction(
            math.comb(m, support) * math.comb(n - 1, support - 1),
            denominator,
        )
        for support in range(1, min(m, n) + 1)
    }


def direct_row_mean(m: int, n: int) -> Fraction:
    return sum(
        (support * probability for support, probability in support_distribution(m, n).items()),
        Fraction(),
    )


def price_grid(m: int) -> set[Fraction]:
    prices = {
        Fraction(numerator, denominator)
        for denominator in range(1, 9)
        for numerator in range(2 * denominator + 1)
    }
    margins = [marginal_support(m, n) for n in range(m)]
    prices.update(margins)
    prices.update((left + right) / 2 for left, right in itertools.pairwise(margins))
    return prices


def sealed_record(case: tuple[object, ...]) -> dict[str, object]:
    q, price, expected_budgets, expected_utility = case
    assert isinstance(q, int) and isinstance(price, Fraction)
    assert isinstance(expected_budgets, tuple) and isinstance(expected_utility, Fraction)
    m = q // 2
    budgets = optimal_budgets(m, price)
    assert budgets == expected_budgets
    assert all(utility(m, n, price) == expected_utility for n in budgets)
    assert budgets == direct_optimal_budgets(m, price)
    return {
        "q": q,
        "price": [price.numerator, price.denominator],
        "optimal_noncentral_budgets": list(budgets),
        "optimal_central_masses": [m - n for n in budgets],
        "expected_support": [
            [expected_support(m, n).numerator, expected_support(m, n).denominator]
            for n in budgets
        ],
        "optimal_utility": [expected_utility.numerator, expected_utility.denominator],
    }


def main() -> None:
    row_mean_checks = 0
    marginal_checks = 0
    concavity_checks = 0
    policy_checks = 0
    tie_checks = 0
    for m in range(2, 61):
        means = [expected_support(m, n) for n in range(m + 1)]
        for n, mean in enumerate(means):
            assert mean == direct_row_mean(m, n)
            row_mean_checks += 1
        margins = [marginal_support(m, n) for n in range(m)]
        assert margins == [means[n + 1] - means[n] for n in range(m)]
        marginal_checks += m
        assert all(left > right for left, right in itertools.pairwise(margins))
        concavity_checks += max(0, m - 1)
        for price in price_grid(m):
            predicted = optimal_budgets(m, price)
            direct = direct_optimal_budgets(m, price)
            assert predicted == direct
            assert len(predicted) in {1, 2}
            if len(predicted) == 2:
                assert predicted[1] == predicted[0] + 1
                tie_checks += 1
            policy_checks += 1

    payload = {
        "schema_version": 1,
        "status": "passed",
        "protocol_commit": PROTOCOL_COMMIT,
        "theorem": "exact support-reward versus noncentral-cost policy",
        "largest_regression_q": 120,
        "row_mean_checks": row_mean_checks,
        "marginal_checks": marginal_checks,
        "concavity_checks": concavity_checks,
        "policy_checks": policy_checks,
        "exact_tie_checks": tie_checks,
        "sealed_cases": [sealed_record(case) for case in SEALED],
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
