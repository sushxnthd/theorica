from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def parse(value: str) -> Fraction:
    numerator, denominator = value.split("/")
    return Fraction(int(numerator), int(denominator))


def bellman_value(m: int, price: Fraction) -> tuple[Fraction, int, int]:
    states = 0
    comparisons = 0

    @lru_cache(maxsize=None)
    def future(n: int, r: int) -> Fraction:
        nonlocal states, comparisons
        states += 1
        if n == m:
            return Fraction(0)
        p = Fraction(m - r, m + n)
        continuation = -price + p * (1 + future(n + 1, r + 1)) + (1 - p) * future(n + 1, r)
        comparisons += 1
        return max(Fraction(0), continuation)

    return future(0, 0), states, comparisons


@lru_cache(maxsize=None)
def row_by_recurrence(m: int, n: int) -> dict[int, Fraction]:
    row = {0: Fraction(1)}
    for draw in range(n):
        following: dict[int, Fraction] = {}
        for r, mass in row.items():
            p = Fraction(m - r, m + draw)
            following[r + 1] = following.get(r + 1, Fraction(0)) + mass * p
            following[r] = following.get(r, Fraction(0)) + mass * (1 - p)
        row = {r: mass for r, mass in following.items() if mass}
    return row


def fixed_values_from_rows(m: int, price: Fraction) -> list[Fraction]:
    values = []
    for n in range(m + 1):
        row = row_by_recurrence(m, n)
        reward = sum(Fraction(r) * mass for r, mass in row.items())
        values.append(reward - price * n)
    return values


def audit_entry(entry: dict[str, object]) -> tuple[int, int, int, int]:
    m = int(entry["m"])
    price = parse(str(entry["eta"]))
    adaptive, states, comparisons = bellman_value(m, price)
    fixed_values = fixed_values_from_rows(m, price)
    best = max(fixed_values)
    budgets = [n for n, value in enumerate(fixed_values) if value == best]
    gap = adaptive - best
    lower = Fraction(1, 2 * m - 1)
    probability = row_by_recurrence(m, m - 1)[m - 1]
    closed_probability = Fraction(m, math.comb(2 * m - 2, m - 1))
    prediction = closed_probability * (price - lower)

    assert probability == closed_probability
    assert adaptive == parse(str(entry["adaptive_value"]))
    assert best == parse(str(entry["best_fixed_value"]))
    assert budgets == entry["best_fixed_budgets"]
    assert gap == parse(str(entry["gap"])) == prediction
    assert probability == parse(str(entry["all_distinct_probability"]))
    return states, comparisons, m + 1, sum(len(row_by_recurrence(m, n)) for n in range(m + 1))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("primary", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    primary = json.loads(args.primary.read_text())
    assert primary["status"] == "passed"
    assert primary["schema"] == "theorica.qary-height-two-adaptivity-onset-gap/1"
    entries = primary["grid"] + primary["sealed"]
    totals = {"bellman_states": 0, "action_comparisons": 0, "fixed_values": 0, "row_states": 0}
    for entry in entries:
        states, comparisons, fixed, rows = audit_entry(entry)
        totals["bellman_states"] += states
        totals["action_comparisons"] += comparisons
        totals["fixed_values"] += fixed
        totals["row_states"] += rows

    result = {
        "schema": "theorica.qary-height-two-adaptivity-onset-gap-audit/1",
        "status": "passed",
        "entries": len(entries),
        "sealed_cases": [entry["case"] for entry in primary["sealed"]],
        "checks": totals,
        "independence": "finite Bellman recursion plus transition-row recurrence; no primary-code import",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
