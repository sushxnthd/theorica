from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from functools import cache
from pathlib import Path


class AuditError(ValueError):
    pass


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def parse(value: str) -> Fraction:
    numerator, denominator = value.split("/")
    return Fraction(int(numerator), int(denominator))


def bellman_value(m: int, eta: Fraction) -> tuple[Fraction, int, int]:
    states = 0
    comparisons = 0

    @cache
    def future(n: int, r: int) -> Fraction:
        nonlocal states, comparisons
        states += 1
        if n == m:
            return Fraction(0)
        p = Fraction(m - r, m + n)
        continuation = -eta + p * (1 + future(n + 1, r + 1)) + (1 - p) * future(n + 1, r)
        comparisons += 1
        return max(Fraction(0), continuation)

    return future(0, 0), states, comparisons


@cache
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


def fixed_values(m: int, eta: Fraction) -> list[Fraction]:
    values = []
    for n in range(m + 1):
        reward = sum(Fraction(r) * mass for r, mass in row_by_recurrence(m, n).items())
        values.append(reward - eta * n)
    return values


def state_signatures(m: int, eta: Fraction) -> tuple[list[list[int]], list[list[int]]]:
    negative: list[list[int]] = []
    tied: list[list[int]] = []
    for n in range(m):
        for r, mass in row_by_recurrence(m, n).items():
            if not mass:
                continue
            p = Fraction(m - r, m + n)
            if p < eta:
                negative.append([n, r])
            elif p == eta:
                tied.append([n, r])
    return sorted(negative), sorted(tied)


def audit_entry(entry: dict[str, object]) -> tuple[int, int, int, int]:
    m = int(entry["m"])
    eta = parse(str(entry["eta"]))
    adaptive, states, comparisons = bellman_value(m, eta)
    values = fixed_values(m, eta)
    best = max(values)
    budgets = [n for n, value in enumerate(values) if value == best]
    gap = adaptive - best

    denominator = math.comb(2 * m - 2, m - 1)
    first_mass = Fraction(m, denominator)
    second_mass = Fraction(m * (m - 1) * (m - 2), 2 * denominator)
    third_mass = Fraction(m * (m - 1), denominator)
    fourth_mass = Fraction(
        m * (m - 1) * (m - 2) ** 2 * (m - 3),
        12 * denominator,
    )
    lower = Fraction(1, 2 * m - 1)
    second = Fraction(2, 2 * m - 1)
    third = Fraction(1, m - 1)
    fourth = Fraction(3, 2 * m - 1)
    prediction = (
        first_mass * (eta - lower)
        + second_mass * (eta - second)
        + third_mass * (eta - third)
        + fourth_mass * (eta - fourth)
    )
    negative, tied = state_signatures(m, eta)

    check(adaptive == parse(str(entry["adaptive_value"])), "adaptive mismatch")
    check(best == parse(str(entry["best_fixed_value"])), "fixed mismatch")
    check(budgets == entry["best_fixed_budgets"] == [m], "budget mismatch")
    check(gap == parse(str(entry["gap"])) == prediction, "gap mismatch")
    check(row_by_recurrence(m, m - 1)[m - 1] == first_mass, "first mass mismatch")
    check(row_by_recurrence(m, m - 1)[m - 2] == second_mass, "second mass mismatch")
    check(row_by_recurrence(m, m - 2)[m - 2] == third_mass, "third mass mismatch")
    check(row_by_recurrence(m, m - 1)[m - 3] == fourth_mass, "fourth mass mismatch")
    check(first_mass == parse(str(entry["first_state_mass"])), "reported first mass mismatch")
    check(second_mass == parse(str(entry["second_state_mass"])), "reported second mass mismatch")
    check(third_mass == parse(str(entry["third_state_mass"])), "reported third mass mismatch")
    check(fourth_mass == parse(str(entry["fourth_state_mass"])), "reported fourth mass mismatch")
    check(negative == entry["negative_states"], "negative-state mismatch")
    check(tied == entry["tied_states"], "tie-state mismatch")
    rows = sum(len(row_by_recurrence(m, n)) for n in range(m + 1))
    return states, comparisons, len(values), rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("primary", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    primary = json.loads(args.primary.read_text())
    check(primary.get("status") == "passed", "primary status mismatch")
    check(
        primary.get("schema") == "theorica.qary-height-two-adaptivity-fourth-chamber/1",
        "primary schema mismatch",
    )
    entries = primary["grid"] + primary["sealed"]
    totals = {"bellman_states": 0, "action_comparisons": 0, "fixed_values": 0, "row_states": 0}
    for entry in entries:
        states, comparisons, fixed, rows = audit_entry(entry)
        totals["bellman_states"] += states
        totals["action_comparisons"] += comparisons
        totals["fixed_values"] += fixed
        totals["row_states"] += rows

    result = {
        "schema": "theorica.qary-height-two-adaptivity-fourth-chamber-audit/1",
        "status": "passed",
        "entries": len(entries),
        "sealed_cases": [entry["case"] for entry in primary["sealed"]],
        "checks": totals,
        "independence": "finite Bellman recursion plus transition-row recurrence; no primary import",
        "optimized_mode_safe": True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
