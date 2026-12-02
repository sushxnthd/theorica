#!/usr/bin/env python3
"""Zero-production-import integer-path audit of support hitting times."""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_support_hitting_time/audit.json")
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


def weighted_rows(m: int, limit: int) -> list[dict[int, Fraction]]:
    weights = {0: 1}
    denominator = 1
    rows = [{0: Fraction(1)}]
    for n in range(limit):
        nxt: dict[int, int] = {}
        for support, weight in weights.items():
            nxt[support] = nxt.get(support, 0) + weight * (n + support)
            nxt[support + 1] = nxt.get(support + 1, 0) + weight * (m - support)
        denominator *= m + n
        weights = {support: weight for support, weight in sorted(nxt.items()) if weight}
        assert sum(weights.values()) == denominator
        rows.append({support: Fraction(weight, denominator) for support, weight in weights.items()})
    return rows


def cdf(row: dict[int, Fraction], target: int) -> Fraction:
    return sum((value for support, value in row.items() if support >= target), Fraction())


def audit_case(case: tuple[object, ...]) -> dict[str, object]:
    q, target, confidence, expected_best = case
    assert isinstance(q, int) and isinstance(target, int)
    assert isinstance(confidence, Fraction) and isinstance(expected_best, Fraction)
    m = q // 2
    rows = weighted_rows(m, m)
    values = [cdf(row, target) for row in rows]
    best = values[-1]
    budget = next((n for n, value in enumerate(values) if value >= confidence), None)
    assert best == expected_best
    assert budget is None
    full = cdf(rows[-1], m)
    assert full == Fraction(1, math.comb(2 * m - 1, m))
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
    first_hit_checks = 0
    monotonicity_checks = 0
    for m in range(1, 41):
        rows = weighted_rows(m, m)
        row_checks += len(rows)
        for target in range(1, m + 1):
            values = [cdf(row, target) for row in rows]
            assert values == sorted(values)
            masses = [
                values[0],
                *(after - before for before, after in itertools.pairwise(values)),
            ]
            assert sum(masses, Fraction()) == values[-1]
            assert all(value >= 0 for value in masses)
            monotonicity_checks += len(values) - 1
            first_hit_checks += len(masses)
        assert cdf(rows[-1], m) == Fraction(1, math.comb(2 * m - 1, m))

    payload = {
        "schema_version": 1,
        "status": "passed",
        "method": "integer-weight reinforced-path propagation and first-hit differences",
        "production_imports": 0,
        "largest_regression_q": 80,
        "row_checks": row_checks,
        "first_hit_checks": first_hit_checks,
        "monotonicity_checks": monotonicity_checks,
        "sealed_cases": [audit_case(case) for case in SEALED],
        "preserved_negative": "all four prospectively sealed targets are infeasible inside n<=m",
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
