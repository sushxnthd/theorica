#!/usr/bin/env python3
"""Zero-production-import coordinate-DP audit of the support utility policy."""
from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_support_utility_policy/audit.json")
SEALED = (
    (82, Fraction(1, 4), (41,), Fraction(3403, 324)),
    (86, Fraction(3, 2), (0,), Fraction(0)),
    (90, Fraction(2, 5), (26,), Fraction(221, 35)),
    (94, Fraction(1081, 1770), (13, 14), Fraction(4277, 1770)),
)


def coordinate_support_table(m: int, max_mass: int) -> dict[int, dict[int, int]]:
    """Count weak compositions by mass and support with one coordinate DP."""
    dp = {(0, 0): 1}
    for _ in range(m):
        nxt: dict[tuple[int, int], int] = {}
        for (used, support), count in dp.items():
            for value in range(max_mass - used + 1):
                key = (used + value, support + int(value > 0))
                nxt[key] = nxt.get(key, 0) + count
        dp = nxt
    table: dict[int, dict[int, int]] = {}
    for (used, support), count in sorted(dp.items()):
        if count:
            table.setdefault(used, {})[support] = count
    return table


def coordinate_support_counts(m: int, mass: int) -> dict[int, int]:
    return coordinate_support_table(m, mass)[mass]


def dp_expected_support(m: int, mass: int) -> Fraction:
    counts = coordinate_support_counts(m, mass)
    total = sum(counts.values())
    return Fraction(sum(support * count for support, count in counts.items()), total)


def utility_rows(m: int, price: Fraction) -> list[Fraction]:
    table = coordinate_support_table(m, m)
    rows = []
    for mass in range(m + 1):
        counts = table[mass]
        total = sum(counts.values())
        mean = Fraction(sum(support * count for support, count in counts.items()), total)
        rows.append(mean - price * mass)
    return rows


def optimal_budgets(m: int, price: Fraction) -> tuple[int, ...]:
    values = utility_rows(m, price)
    best = max(values)
    return tuple(mass for mass, value in enumerate(values) if value == best)


def audit_case(case: tuple[object, ...]) -> dict[str, object]:
    q, price, expected_budgets, expected_utility = case
    assert isinstance(q, int) and isinstance(price, Fraction)
    assert isinstance(expected_budgets, tuple) and isinstance(expected_utility, Fraction)
    m = q // 2
    rows = utility_rows(m, price)
    budgets = tuple(mass for mass, value in enumerate(rows) if value == max(rows))
    assert budgets == expected_budgets
    assert all(rows[mass] == expected_utility for mass in budgets)
    return {
        "q": q,
        "price": [price.numerator, price.denominator],
        "optimal_noncentral_budgets": list(budgets),
        "optimal_central_masses": [m - mass for mass in budgets],
        "optimal_utility": [expected_utility.numerator, expected_utility.denominator],
    }


def main() -> None:
    row_checks = 0
    direct_policy_checks = 0
    tie_checks = 0
    for m in range(2, 21):
        table = coordinate_support_table(m, m)
        means = []
        for mass in range(m + 1):
            counts = table[mass]
            total = sum(counts.values())
            means.append(
                Fraction(sum(support * count for support, count in counts.items()), total)
            )
        row_checks += len(means)
        margins = [means[mass + 1] - means[mass] for mass in range(m)]
        assert all(left > right for left, right in itertools.pairwise(margins))
        prices = {Fraction(0), Fraction(1, 4), Fraction(2, 5), Fraction(1), Fraction(3, 2)}
        prices.update(margins)
        for price in prices:
            values = [mean - price * mass for mass, mean in enumerate(means)]
            best = max(values)
            budgets = tuple(mass for mass, value in enumerate(values) if value == best)
            assert len(budgets) in {1, 2}
            if len(budgets) == 2:
                assert budgets[1] == budgets[0] + 1
                tie_checks += 1
            direct_policy_checks += 1

    payload = {
        "schema_version": 1,
        "status": "passed",
        "method": "coordinate-by-coordinate weak-composition support DP",
        "production_imports": 0,
        "largest_regression_q": 40,
        "row_checks": row_checks,
        "direct_policy_checks": direct_policy_checks,
        "exact_tie_checks": tie_checks,
        "sealed_cases": [audit_case(case) for case in SEALED],
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
