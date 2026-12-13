#!/usr/bin/env python3
"""Verify the pathwise Polya coupling of conditional support rows."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_conditional_support_polya/results.json")
PROTOCOL_COMMIT = "714772d6c74e0845b38c0b9526859abb30dd4886"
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


def counts(m: int, n: int) -> dict[int, int]:
    if n == 0:
        return {0: 1}
    return {
        r: math.comb(m, r) * math.comb(n - 1, r - 1)
        for r in range(1, min(m, n) + 1)
    }


def distribution(m: int, n: int) -> dict[int, Fraction]:
    row = counts(m, n)
    total = sum(row.values())
    return {r: Fraction(value, total) for r, value in row.items()}


def transition(m: int, n: int, r: int) -> tuple[Fraction, Fraction]:
    denominator = m + n
    grow = Fraction(m - r, denominator)
    stay = Fraction(n + r, denominator)
    assert grow + stay == 1
    return grow, stay


def propagate(m: int, limit: int | None = None) -> list[dict[int, Fraction]]:
    limit = m if limit is None else limit
    rows = [{0: Fraction(1)}]
    for n in range(limit):
        nxt: dict[int, Fraction] = {}
        for r, probability in rows[-1].items():
            grow, stay = transition(m, n, r)
            nxt[r] = nxt.get(r, Fraction()) + probability * stay
            nxt[r + 1] = nxt.get(r + 1, Fraction()) + probability * grow
        rows.append({r: value for r, value in sorted(nxt.items()) if value})
    return rows


def budget_risk(m: int, n: int, budget: int) -> Fraction:
    return sum(
        (probability for r, probability in distribution(m, n).items() if r > budget),
        Fraction(),
    )


def direct_sequence_distribution(m: int, n: int) -> dict[int, Fraction]:
    aggregate: dict[int, Fraction] = {}
    for sequence in itertools.product(range(m), repeat=n):
        colour_counts = [0] * m
        probability = Fraction(1)
        for step, colour in enumerate(sequence):
            probability *= Fraction(colour_counts[colour] + 1, m + step)
            colour_counts[colour] += 1
        support = sum(value > 0 for value in colour_counts)
        aggregate[support] = aggregate.get(support, Fraction()) + probability
    return dict(sorted(aggregate.items()))


def direct_composition_counts(m: int, n: int) -> dict[int, int]:
    if n == 0:
        return {0: 1}
    aggregate: dict[int, int] = {}
    for bars in itertools.combinations(range(n + m - 1), m - 1):
        walls = (-1, *bars, n + m - 1)
        composition = tuple(walls[i + 1] - walls[i] - 1 for i in range(m))
        support = sum(value > 0 for value in composition)
        aggregate[support] = aggregate.get(support, 0) + 1
    return dict(sorted(aggregate.items()))


def digest_row(row: dict[int, Fraction]) -> str:
    serial = [[r, value.numerator, value.denominator] for r, value in row.items()]
    return hashlib.sha256(json.dumps(serial, separators=(",", ":")).encode()).hexdigest()


def sealed_record(case: tuple[object, ...]) -> dict[str, object]:
    q, t, r, expected_grow, expected_stay, budget, expected_risk, expected_total = case
    assert all(isinstance(value, int) for value in (q, t, r, budget, expected_total))
    m = q // 2
    n = m - t
    grow, stay = transition(m, n, r)
    risk = budget_risk(m, n, budget)
    total = sum(counts(m, n).values())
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
        "row_digest": digest_row(distribution(m, n)),
    }


def main() -> None:
    checked_rows = 0
    transition_checks = 0
    monotonicity_checks = 0
    for m in range(1, 31):
        propagated = propagate(m)
        previous_risks = [Fraction() for _ in range(m + 1)]
        for n, row in enumerate(propagated):
            assert row == distribution(m, n)
            assert sum(row.values(), Fraction()) == 1
            checked_rows += 1
            transition_checks += len(row) if n < m else 0
            risks = [budget_risk(m, n, budget) for budget in range(m + 1)]
            assert all(before <= after for before, after in zip(previous_risks, risks, strict=True))
            monotonicity_checks += m + 1
            previous_risks = risks
    direct_sequence_checks = 0
    for m in range(1, 7):
        for n in range(m + 1):
            assert direct_sequence_distribution(m, n) == distribution(m, n)
            direct_sequence_checks += 1
    direct_composition_checks = 0
    for m in range(1, 9):
        for n in range(m + 1):
            assert direct_composition_counts(m, n) == counts(m, n)
            direct_composition_checks += 1
    payload = {
        "schema_version": 1,
        "status": "passed",
        "protocol_commit": PROTOCOL_COMMIT,
        "theorem": "conditional support rows admit one pathwise Polya coupling",
        "checked_rows": checked_rows,
        "largest_q": 60,
        "transition_checks": transition_checks,
        "monotonicity_checks": monotonicity_checks,
        "direct_sequence_checks": direct_sequence_checks,
        "direct_composition_checks": direct_composition_checks,
        "sealed_rows": [sealed_record(case) for case in SEALED],
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
