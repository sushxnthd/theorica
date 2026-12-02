#!/usr/bin/env python3
"""Zero-production-import weighted-path audit of the Polya support coupling."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_conditional_support_polya/audit.json")
SEALED = (
    (52, 0, 13, Fraction(1, 4), Fraction(3, 4), 13,
     Fraction(66301364461, 148835093922), 247_959_266_474_052),
    (54, 10, 11, Fraction(4, 11), Fraction(7, 11), 11,
     Fraction(35080635, 117285338), 421_171_648_758),
    (58, 22, 5, Fraction(2, 3), Fraction(1, 3), 5,
     Fraction(7605, 11594), 6_724_520),
    (60, 15, 10, Fraction(4, 9), Fraction(5, 9), 10,
     Fraction(1127893665, 2612632012), 229_911_617_056),
)


def weighted_rows(m: int, limit: int | None = None) -> list[dict[int, Fraction]]:
    """Aggregate reinforced draw histories using integer path weights."""
    limit = m if limit is None else limit
    weights = {0: 1}
    denominator = 1
    rows = [{0: Fraction(1)}]
    for n in range(limit):
        nxt: dict[int, int] = {}
        for r, weight in weights.items():
            nxt[r] = nxt.get(r, 0) + weight * (n + r)
            nxt[r + 1] = nxt.get(r + 1, 0) + weight * (m - r)
        denominator *= m + n
        weights = {r: weight for r, weight in sorted(nxt.items()) if weight}
        assert sum(weights.values()) == denominator
        rows.append({r: Fraction(weight, denominator) for r, weight in weights.items()})
    return rows


def catalogue_total(m: int, n: int) -> int:
    total = 1
    for step in range(1, n + 1):
        numerator = total * (m + step - 1)
        assert numerator % step == 0
        total = numerator // step
    return total


def digest_row(row: dict[int, Fraction]) -> str:
    serial = [[r, value.numerator, value.denominator] for r, value in row.items()]
    return hashlib.sha256(json.dumps(serial, separators=(",", ":")).encode()).hexdigest()


def summarize(case: tuple[object, ...]) -> dict[str, object]:
    q, t, r, expected_grow, expected_stay, budget, expected_risk, expected_total = case
    assert all(isinstance(value, int) for value in (q, t, r, budget, expected_total))
    m = q // 2
    n = m - t
    row = weighted_rows(m, n)[n]
    risk = sum((value for support, value in row.items() if support > budget), Fraction())
    grow = Fraction(m - r, m + n)
    stay = Fraction(n + r, m + n)
    total = catalogue_total(m, n)
    assert (grow, stay, risk, total) == (
        expected_grow,
        expected_stay,
        expected_risk,
        expected_total,
    )
    return {
        "q": q,
        "t": t,
        "n": n,
        "state": r,
        "grow": [grow.numerator, grow.denominator],
        "stay": [stay.numerator, stay.denominator],
        "budget": budget,
        "violation_risk": [risk.numerator, risk.denominator],
        "conditional_total": total,
        "row_digest": digest_row(row),
    }


def main() -> None:
    checked_rows = 0
    monotonicity_checks = 0
    for m in range(1, 31):
        rows = weighted_rows(m)
        previous = [Fraction() for _ in range(m + 1)]
        for row in rows:
            risks = [
                sum((value for r, value in row.items() if r > budget), Fraction())
                for budget in range(m + 1)
            ]
            assert all(before <= after for before, after in zip(previous, risks, strict=True))
            previous = risks
            checked_rows += 1
            monotonicity_checks += m + 1
    payload = {
        "schema_version": 1,
        "status": "passed",
        "method": "integer-weight dynamic program over reinforced draw histories",
        "checked_rows": checked_rows,
        "largest_q": 60,
        "monotonicity_checks": monotonicity_checks,
        "sealed_rows": [summarize(case) for case in SEALED],
        "production_imports": 0,
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
