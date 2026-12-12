#!/usr/bin/env python3
"""Verify the exact central-multiplicity/support frontier and dual-budget index."""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_complement_fixed_joint_frontier/results.json")
PROTOCOL_COMMIT = "0a318bd436cd3ac0db1d920d8d1d96b2dc5022fd"


def choose(n: int, k: int) -> int:
    """Binomial coefficient with the usual zero extension outside its domain."""
    if n < 0 or k < 0 or k > n:
        return 0
    return math.comb(n, k)


def combination_rank(n: int, values: tuple[int, ...]) -> int:
    """Lexicographic rank of a sorted subset of `range(n)`."""
    k = len(values)
    if any(value < 0 or value >= n for value in values):
        raise ValueError("combination value outside universe")
    if tuple(sorted(set(values))) != values:
        raise ValueError("combination must be strictly increasing")
    rank = 0
    previous = -1
    for index, value in enumerate(values):
        remaining = k - index - 1
        for skipped in range(previous + 1, value):
            rank += choose(n - skipped - 1, remaining)
        previous = value
    return rank


def combination_unrank(n: int, k: int, rank: int) -> tuple[int, ...]:
    count = choose(n, k)
    if not 0 <= rank < count:
        raise ValueError(f"combination rank {rank} outside [0,{count})")
    values: list[int] = []
    previous = -1
    for index in range(k):
        remaining = k - index - 1
        for candidate in range(previous + 1, n):
            block = choose(n - candidate - 1, remaining)
            if rank < block:
                values.append(candidate)
                previous = candidate
                break
            rank -= block
        else:  # pragma: no cover - guarded by the initial rank check
            raise AssertionError("combination rank escaped its universe")
    return tuple(values)


def positive_composition_rank(composition: tuple[int, ...]) -> int:
    if not composition or any(value <= 0 for value in composition):
        raise ValueError("positive composition requires positive parts")
    total = sum(composition)
    cuts: list[int] = []
    cursor = 0
    for value in composition[:-1]:
        cursor += value
        cuts.append(cursor - 1)
    return combination_rank(total - 1, tuple(cuts))


def positive_composition_unrank(total: int, parts: int, rank: int) -> tuple[int, ...]:
    if total < parts or parts < 1:
        raise ValueError("positive composition parameters are infeasible")
    cuts = tuple(value + 1 for value in combination_unrank(total - 1, parts - 1, rank))
    endpoints = (0,) + cuts + (total,)
    return tuple(endpoints[index + 1] - endpoints[index] for index in range(parts))


def cell_count(m: int, t: int, r: int) -> int:
    if t == m and r == 0:
        return 1
    if not (0 <= t < m and 1 <= r <= m - t):
        return 0
    return math.comb(m, r) * math.comb(m - t - 1, r - 1)


def resources(t: int, r: int) -> tuple[int, int]:
    return 2 * t, 2 * r + int(t > 0)


class JointCell:
    """Gap-free rank/unrank for one exact `(T,R)` cell."""

    def __init__(self, m: int, t: int, r: int) -> None:
        self.m = m
        self.t = t
        self.r = r
        self.count = cell_count(m, t, r)
        if self.count == 0:
            raise ValueError("empty joint cell")
        self.composition_count = 1 if r == 0 else math.comb(m - t - 1, r - 1)

    def unrank(self, rank: int) -> tuple[int, ...]:
        if not 0 <= rank < self.count:
            raise ValueError(f"cell rank {rank} outside [0,{self.count})")
        if self.r == 0:
            return (0,) * self.m + (self.m,)
        support_rank, composition_rank = divmod(rank, self.composition_count)
        support = combination_unrank(self.m, self.r, support_rank)
        values = positive_composition_unrank(
            self.m - self.t, self.r, composition_rank
        )
        result = [0] * (self.m + 1)
        for index, value in zip(support, values, strict=True):
            result[index] = value
        result[self.m] = self.t
        return tuple(result)

    def rank(self, composition: tuple[int, ...]) -> int:
        if len(composition) != self.m + 1 or sum(composition) != self.m:
            raise ValueError("composition outside this arity")
        if composition[-1] != self.t:
            raise ValueError("composition outside this central-mass cell")
        support = tuple(index for index, value in enumerate(composition[:-1]) if value)
        if len(support) != self.r:
            raise ValueError("composition outside this support cell")
        if self.r == 0:
            return 0
        values = tuple(composition[index] for index in support)
        return (
            combination_rank(self.m, support) * self.composition_count
            + positive_composition_rank(values)
        )


class DualBudgetCatalogue:
    """Direct catalogue for simultaneous central and child-support constraints."""

    def __init__(self, q: int, min_central: int, max_support: int) -> None:
        if q < 2 or q % 2:
            raise ValueError("catalogue requires even q >= 2")
        if min_central < 0 or min_central > q or min_central % 2:
            raise ValueError("minimum central multiplicity must be even and in [0,q]")
        if max_support < 1 or max_support > q:
            raise ValueError("support budget must lie in [1,q]")
        self.q = q
        self.m = q // 2
        self.min_central = min_central
        self.max_support = max_support
        self.cells: list[JointCell] = []
        for t in range(self.m + 1):
            candidate_rs = (0,) if t == self.m else range(1, self.m - t + 1)
            for r in candidate_rs:
                central, support = resources(t, r)
                if central >= min_central and support <= max_support:
                    self.cells.append(JointCell(self.m, t, r))
        self.offsets: list[int] = []
        self.cell_by_key: dict[tuple[int, int], tuple[int, JointCell]] = {}
        total = 0
        for cell in self.cells:
            self.offsets.append(total)
            self.cell_by_key[(cell.t, cell.r)] = (total, cell)
            total += cell.count
        self.count = total

    def unrank(self, rank: int) -> tuple[int, ...]:
        if not 0 <= rank < self.count:
            raise ValueError(f"catalogue rank {rank} outside [0,{self.count})")
        for offset, cell in zip(self.offsets, self.cells, strict=True):
            if rank < offset + cell.count:
                return cell.unrank(rank - offset)
        raise AssertionError("catalogue rank escaped its cells")  # pragma: no cover

    def rank(self, composition: tuple[int, ...]) -> int:
        if len(composition) != self.m + 1 or sum(composition) != self.m:
            raise ValueError("composition outside this arity")
        if any(value < 0 for value in composition):
            raise ValueError("composition must be nonnegative")
        t = composition[-1]
        r = sum(value > 0 for value in composition[:-1])
        try:
            offset, cell = self.cell_by_key[(t, r)]
        except KeyError as exc:
            raise ValueError("composition violates the dual budget") from exc
        return offset + cell.rank(composition)


def fraction_record(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def conditional_moments(m: int, t: int) -> tuple[Fraction, Fraction]:
    if t == m:
        return Fraction(1), Fraction(0)
    n = m - t
    p = Fraction(n, n + m - 1)
    p2 = (
        Fraction(0)
        if n < 2 or m < 2
        else Fraction(n * (n - 1), (n + m - 1) * (n + m - 2))
    )
    mean_r = m * p
    variance_r = m * p * (1 - p) + m * (m - 1) * (p2 - p * p)
    return 2 * mean_r + int(t > 0), 4 * variance_r


def joint_table(m: int) -> list[dict[str, int]]:
    cells: list[dict[str, int]] = []
    for t in range(m + 1):
        candidate_rs = (0,) if t == m else range(1, m - t + 1)
        for r in candidate_rs:
            central, support = resources(t, r)
            cells.append(
                {
                    "t": t,
                    "r": r,
                    "central_multiplicity": central,
                    "distinct_child_types": support,
                    "count": cell_count(m, t, r),
                }
            )
    return cells


def evaluate(q: int) -> dict[str, object]:
    m = q // 2
    table = joint_table(m)
    total = math.comb(q, m)
    if sum(cell["count"] for cell in table) != total:
        raise AssertionError(f"joint total mismatch q={q}")
    if len(table) != m * (m + 1) // 2 + 1:
        raise AssertionError(f"joint cell-count mismatch q={q}")

    for cell in table:
        t, r, count = cell["t"], cell["r"], cell["count"]
        central, support = resources(t, r)
        if t > 0 and central + support > q + 1:
            raise AssertionError(f"frontier violation q={q}, t={t}, r={r}")
        index = JointCell(m, t, r)
        for rank in sorted({0, count // 2, count - 1}):
            composition = index.unrank(rank)
            if index.rank(composition) != rank:
                raise AssertionError(f"cell round trip failed q={q}, t={t}, r={r}")

    central_marginal = []
    conditional = []
    for t in range(m + 1):
        cells = [cell for cell in table if cell["t"] == t]
        subtotal = sum(cell["count"] for cell in cells)
        expected_subtotal = math.comb(2 * m - t - 1, m - 1)
        if subtotal != expected_subtotal:
            raise AssertionError(f"central marginal mismatch q={q}, t={t}")
        central_marginal.append(subtotal)
        mean = sum(
            Fraction(cell["distinct_child_types"] * cell["count"], subtotal)
            for cell in cells
        )
        second = sum(
            Fraction(cell["distinct_child_types"] ** 2 * cell["count"], subtotal)
            for cell in cells
        )
        variance = second - mean * mean
        expected_mean, expected_variance = conditional_moments(m, t)
        if mean != expected_mean or variance != expected_variance:
            raise AssertionError(f"conditional moments mismatch q={q}, t={t}")
        conditional.append(
            {
                "t": t,
                "mean_distinct_child_types": fraction_record(mean),
                "variance_distinct_child_types": fraction_record(variance),
            }
        )

    support_marginal = [0] * q
    for cell in table:
        support_marginal[cell["distinct_child_types"] - 1] += cell["count"]

    frontier = sum(
        cell["count"]
        for cell in table
        if cell["central_multiplicity"] > 0
        and cell["central_multiplicity"] + cell["distinct_child_types"] == q + 1
    )
    if frontier != 2**m - 1:
        raise AssertionError(f"frontier cardinality mismatch q={q}")

    constraints = ((4, 5), (8, 9), (12, 13))
    catalogues: dict[str, object] = {}
    for minimum, budget in constraints:
        catalogue = DualBudgetCatalogue(q, minimum, budget)
        direct = sum(
            cell["count"]
            for cell in table
            if cell["central_multiplicity"] >= minimum
            and cell["distinct_child_types"] <= budget
        )
        if catalogue.count != direct:
            raise AssertionError(
                f"dual catalogue size mismatch q={q}, L={minimum}, B={budget}"
            )
        ranks = sorted({0, catalogue.count // 3, catalogue.count // 2, catalogue.count - 1})
        for rank in ranks:
            composition = catalogue.unrank(rank)
            if catalogue.rank(composition) != rank:
                raise AssertionError(
                    f"dual catalogue round trip failed q={q}, L={minimum}, B={budget}"
                )
        catalogues[f"L={minimum},B={budget}"] = {
            "count": catalogue.count,
            "sampled_ranks": ranks,
            "round_trips_passed": True,
        }

    return {
        "q": q,
        "m": m,
        "fixed_classes": total,
        "nonempty_joint_cells": len(table),
        "joint_cells": table,
        "central_marginal": central_marginal,
        "support_marginal": support_marginal,
        "conditional_moments": conditional,
        "frontier_classes": frontier,
        "dual_budget_catalogues": catalogues,
        "all_cell_rank_round_trips_passed": True,
    }


def main() -> None:
    expected = {
        28: {
            "total": 40116600,
            "cells": 106,
            "frontier": 16383,
            "budgets": [6175, 258126, 289311],
        },
        30: {
            "total": 155117520,
            "cells": 121,
            "frontier": 32767,
            "budgets": [8386, 531466, 1012924],
        },
        32: {
            "total": 601080390,
            "cells": 137,
            "frontier": 65535,
            "budgets": [11145, 1032213, 3237377],
        },
    }
    cases = []
    keys = ("L=4,B=5", "L=8,B=9", "L=12,B=13")
    for q in (28, 30, 32):
        case = evaluate(q)
        frozen = expected[q]
        observed_budgets = [case["dual_budget_catalogues"][key]["count"] for key in keys]
        if (
            case["fixed_classes"] != frozen["total"]
            or case["nonempty_joint_cells"] != frozen["cells"]
            or case["frontier_classes"] != frozen["frontier"]
            or observed_budgets != frozen["budgets"]
        ):
            raise AssertionError(f"frozen joint-frontier prediction failed q={q}")
        cases.append(case)
    report = {
        "schema": "theorica.height-two-complement-fixed-joint-frontier/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "joint_law": "binom(m,r)*binom(m-t-1,r-1)",
        "positive_central_frontier": "C+D<=q+1",
        "cases": cases,
        "overall_passed": True,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
