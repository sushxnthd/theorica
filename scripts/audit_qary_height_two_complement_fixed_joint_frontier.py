#!/usr/bin/env python3
"""Zero-production-import audit of the height-two joint resource frontier."""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

ROOT = Path("results/qary_height_two_complement_fixed_joint_frontier")
PRIMARY = ROOT / "results.json"
OUT = ROOT / "audit.json"
PROTOCOL_COMMIT = "0a318bd436cd3ac0db1d920d8d1d96b2dc5022fd"


def occupancy_dp(m: int) -> list[list[int]]:
    """Count mass/support states by adding coordinates one at a time."""
    table = [[0] * (m + 1) for _ in range(m + 1)]
    table[0][0] = 1
    for _ in range(m):
        updated = [[0] * (m + 1) for _ in range(m + 1)]
        for mass in range(m + 1):
            for support in range(m + 1):
                count = table[mass][support]
                if not count:
                    continue
                for value in range(m - mass + 1):
                    updated[mass + value][support + int(value > 0)] += count
        table = updated
    return table


def direct_small_table(m: int) -> dict[tuple[int, int], int]:
    q = 2 * m
    observed: dict[tuple[int, int], int] = {}
    for bars in itertools.combinations(range(q), m):
        cuts = (-1,) + bars + (q,)
        composition = tuple(cuts[i + 1] - cuts[i] - 1 for i in range(m + 1))
        t = composition[-1]
        r = sum(value > 0 for value in composition[:-1])
        observed[(t, r)] = observed.get((t, r), 0) + 1
    return observed


def fraction_record(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def audit_case(primary: dict[str, object]) -> dict[str, object]:
    q = int(primary["q"])
    m = q // 2
    dp = occupancy_dp(m)
    reconstructed: dict[tuple[int, int], int] = {}
    for t in range(m + 1):
        mass = m - t
        for r, count in enumerate(dp[mass]):
            if count:
                reconstructed[(t, r)] = count

    primary_cells = {
        (int(cell["t"]), int(cell["r"])): int(cell["count"])
        for cell in primary["joint_cells"]
    }
    if reconstructed != primary_cells:
        raise AssertionError(f"independent joint table mismatch q={q}")
    if sum(reconstructed.values()) != math.comb(q, m):
        raise AssertionError(f"independent total mismatch q={q}")

    central = [0] * (m + 1)
    support = [0] * q
    conditional = []
    frontier = 0
    for (t, r), count in reconstructed.items():
        d = 2 * r + int(t > 0)
        central[t] += count
        support[d - 1] += count
        if t > 0 and 2 * t + d == q + 1:
            frontier += count
        if t > 0 and 2 * t + d > q + 1:
            raise AssertionError(f"independent frontier violation q={q}")
    if central != primary["central_marginal"] or support != primary["support_marginal"]:
        raise AssertionError(f"independent marginal mismatch q={q}")
    if frontier != primary["frontier_classes"] or frontier != 2**m - 1:
        raise AssertionError(f"independent frontier count mismatch q={q}")

    for t, subtotal in enumerate(central):
        cells = [
            (2 * r + int(t > 0), count)
            for (cell_t, r), count in reconstructed.items()
            if cell_t == t
        ]
        mean = sum(Fraction(d * count, subtotal) for d, count in cells)
        second = sum(Fraction(d * d * count, subtotal) for d, count in cells)
        conditional.append(
            {
                "t": t,
                "mean_distinct_child_types": fraction_record(mean),
                "variance_distinct_child_types": fraction_record(second - mean * mean),
            }
        )
    if conditional != primary["conditional_moments"]:
        raise AssertionError(f"independent conditional moments mismatch q={q}")

    budgets = {}
    for minimum, maximum in ((4, 5), (8, 9), (12, 13)):
        count = sum(
            cell_count
            for (t, r), cell_count in reconstructed.items()
            if 2 * t >= minimum and 2 * r + int(t > 0) <= maximum
        )
        key = f"L={minimum},B={maximum}"
        if count != primary["dual_budget_catalogues"][key]["count"]:
            raise AssertionError(f"independent dual-budget mismatch q={q}, {key}")
        budgets[key] = count

    return {
        "q": q,
        "fixed_classes": sum(reconstructed.values()),
        "nonempty_joint_cells": len(reconstructed),
        "frontier_classes": frontier,
        "dual_budget_counts": budgets,
        "dynamic_programming_checks_passed": True,
    }


def main() -> None:
    for m in range(1, 7):
        dp = occupancy_dp(m)
        reconstructed = {
            (t, r): count
            for t in range(m + 1)
            for r, count in enumerate(dp[m - t])
            if count
        }
        if reconstructed != direct_small_table(m):
            raise AssertionError(f"small exhaustive audit mismatch q={2*m}")

    primary = json.loads(PRIMARY.read_text(encoding="utf-8"))
    cases = [audit_case(case) for case in primary["cases"]]
    report = {
        "schema": "theorica.height-two-complement-fixed-joint-frontier-audit/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "production_imports": 0,
        "small_arities_exhaustively_checked_through_q": 12,
        "cases": cases,
        "overall_passed": True,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
