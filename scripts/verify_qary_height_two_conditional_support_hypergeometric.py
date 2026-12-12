#!/usr/bin/env python3
"""Verify the exact hypergeometric conditional-support law."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_conditional_support_hypergeometric/results.json")
PROTOCOL_COMMIT = "691743a0507fd2c373f979c5f90f9e0839286db2"
SEALED = (
    (42, 0, Fraction(441, 41), Fraction(4410, 1681), 269_128_937_220),
    (42, 10, Fraction(231, 31), Fraction(1540, 961), 84_672_315),
    (42, 20, Fraction(1), Fraction(0), 21),
    (46, 5, Fraction(207, 20), Fraction(12903, 5200), 113_380_261_800),
    (46, 17, Fraction(69, 14), Fraction(1265, 1764), 376_740),
    (50, 8, Fraction(425, 41), Fraction(4080, 1681), 151_584_480_450),
    (50, 24, Fraction(1), Fraction(0), 25),
)


def row(m: int, t: int) -> tuple[int, ...]:
    if t == m:
        return (1,)
    n = m - t
    return tuple(math.comb(m, r) * math.comb(n - 1, r - 1) for r in range(1, n + 1))


def exact_moments(values: tuple[int, ...], terminal: bool) -> tuple[Fraction, Fraction]:
    supports = range(1) if terminal else range(1, len(values) + 1)
    total = sum(values)
    mean = sum(Fraction(r * count, total) for r, count in zip(supports, values, strict=True))
    variance = sum(
        Fraction(count, total) * (r - mean) ** 2
        for r, count in zip(supports, values, strict=True)
    )
    return mean, variance


def predicted_moments(m: int, t: int) -> tuple[Fraction, Fraction]:
    if t == m:
        return Fraction(0), Fraction(0)
    n = m - t
    population = m + n - 1
    mean = Fraction(m * n, population)
    variance = (
        Fraction(m * n * (m - 1) * (n - 1), population**2 * (population - 1))
        if population > 1
        else Fraction(0)
    )
    return mean, variance


def direct_row(m: int, t: int) -> tuple[int, ...]:
    n = m - t
    if not n:
        return (1,)
    counts = [0] * n
    for cuts in itertools.combinations(range(n + m - 1), m - 1):
        walls = (-1, *cuts, n + m - 1)
        composition = tuple(walls[i + 1] - walls[i] - 1 for i in range(m))
        counts[sum(value > 0 for value in composition) - 1] += 1
    return tuple(counts)


def record(q: int, t: int) -> dict[str, object]:
    m = q // 2
    values = row(m, t)
    mean, variance = exact_moments(values, t == m)
    expected_mean, expected_variance = predicted_moments(m, t)
    assert (mean, variance) == (expected_mean, expected_variance)
    if t < m:
        n = m - t
        population = m + n - 1
        assert all(
            count == math.comb(m, r) * math.comb(n - 1, n - r)
            for r, count in enumerate(values, 1)
        )
        assert sum(values) == math.comb(population, n)
    return {
        "q": q,
        "t": t,
        "mean": [mean.numerator, mean.denominator],
        "variance": [variance.numerator, variance.denominator],
        "conditional_total": sum(values),
        "row_digest": hashlib.sha256(json.dumps(values).encode()).hexdigest(),
    }


def main() -> None:
    checked = [record(2 * m, t) for m in range(1, 26) for t in range(m + 1)]
    for m in range(1, 8):
        for t in range(m + 1):
            assert row(m, t) == direct_row(m, t)
    sealed = []
    for q, t, mean, variance, total in SEALED:
        item = record(q, t)
        assert item["mean"] == [mean.numerator, mean.denominator]
        assert item["variance"] == [variance.numerator, variance.denominator]
        assert item["conditional_total"] == total
        sealed.append(item)
    payload = {
        "schema_version": 1,
        "status": "passed",
        "protocol_commit": PROTOCOL_COMMIT,
        "theorem": "conditional support is exactly hypergeometric",
        "checked_rows": len(checked),
        "largest_q": 50,
        "direct_enumeration_largest_q": 14,
        "sealed_rows": sealed,
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
