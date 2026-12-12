#!/usr/bin/env python3
"""Verify the exact child-type support law and budgeted catalogue."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_complement_fixed_support/results.json")
PROTOCOL_COMMIT = "8817fffdf8b177168a0e71475c26d3d8894be3a9"


def weak_compositions(total: int, parts: int) -> list[tuple[int, ...]]:
    if parts < 1 or total < 0:
        return []
    if parts == 1:
        return [(total,)]
    slots = total + parts - 1
    result: list[tuple[int, ...]] = []
    for bars in itertools.combinations(range(slots), parts - 1):
        cuts = (-1,) + bars + (slots,)
        result.append(
            tuple(cuts[index + 1] - cuts[index] - 1 for index in range(parts))
        )
    return result


def positive_compositions(total: int, parts: int) -> list[tuple[int, ...]]:
    return [
        tuple(value + 1 for value in composition)
        for composition in weak_compositions(total - parts, parts)
    ]


def cell_parameters(distinct_types: int) -> tuple[int, int]:
    if distinct_types < 1:
        raise ValueError("distinct child-type support must be positive")
    return distinct_types // 2, distinct_types % 2


def cell_count(m: int, distinct_types: int) -> int:
    r, z = cell_parameters(distinct_types)
    if r > m or r + z > m:
        return 0
    return math.comb(m, r) * math.comb(m - 1, r + z - 1)


def support_histogram(q: int) -> list[int]:
    if q < 2 or q % 2:
        raise ValueError("support law requires even q >= 2")
    m = q // 2
    return [cell_count(m, distinct_types) for distinct_types in range(1, q + 1)]


class SupportCell:
    """Factorized rank/unrank data for one `(R,Z)` support cell."""

    def __init__(self, m: int, distinct_types: int) -> None:
        self.m = m
        self.distinct_types = distinct_types
        self.r, self.z = cell_parameters(distinct_types)
        self.supports = list(itertools.combinations(range(m), self.r))
        self.positive = positive_compositions(m, self.r + self.z)
        self.support_ranks = {support: rank for rank, support in enumerate(self.supports)}
        self.positive_ranks = {
            composition: rank for rank, composition in enumerate(self.positive)
        }
        self.count = len(self.supports) * len(self.positive)
        if self.count != cell_count(m, distinct_types):
            raise AssertionError("factorized support-cell cardinality mismatch")

    def unrank(self, rank: int) -> tuple[int, ...]:
        if not 0 <= rank < self.count:
            raise ValueError(f"cell rank {rank} outside [0,{self.count})")
        positive_count = len(self.positive)
        support_rank, positive_rank = divmod(rank, positive_count)
        support = self.supports[support_rank]
        values = self.positive[positive_rank]
        composition = [0] * (self.m + 1)
        for index, value in zip(support, values[: self.r], strict=True):
            composition[index] = value
        if self.z:
            composition[self.m] = values[-1]
        return tuple(composition)

    def rank(self, composition: tuple[int, ...]) -> int:
        if len(composition) != self.m + 1 or sum(composition) != self.m:
            raise ValueError("composition outside this arity")
        support = tuple(index for index in range(self.m) if composition[index] > 0)
        z = int(composition[self.m] > 0)
        if len(support) != self.r or z != self.z:
            raise ValueError("composition outside this support cell")
        values = tuple(composition[index] for index in support)
        if z:
            values += (composition[self.m],)
        try:
            support_rank = self.support_ranks[support]
            positive_rank = self.positive_ranks[values]
        except KeyError as exc:  # pragma: no cover - guarded by positivity and sum
            raise ValueError("composition outside factorized cell image") from exc
        return support_rank * len(self.positive) + positive_rank


class BudgetCatalogue:
    """Direct rank/unrank catalogue for classes with at most `budget` types."""

    def __init__(self, q: int, budget: int) -> None:
        if q < 2 or q % 2:
            raise ValueError("catalogue requires even q >= 2")
        if not 1 <= budget <= q:
            raise ValueError("budget must lie in [1,q]")
        self.q = q
        self.m = q // 2
        self.budget = budget
        self.cells = [SupportCell(self.m, d) for d in range(1, budget + 1)]
        self.offsets: list[int] = []
        total = 0
        for cell in self.cells:
            self.offsets.append(total)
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
        r = sum(value > 0 for value in composition[:-1])
        z = int(composition[-1] > 0)
        distinct_types = 2 * r + z
        if distinct_types > self.budget:
            raise ValueError("composition exceeds the child-type budget")
        cell = self.cells[distinct_types - 1]
        return self.offsets[distinct_types - 1] + cell.rank(composition)


def fraction_record(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def evaluate(q: int) -> dict[str, object]:
    m = q // 2
    histogram = support_histogram(q)
    total = math.comb(q, m)
    if sum(histogram) != total or histogram != histogram[::-1]:
        raise AssertionError(f"support histogram identity failed q={q}")

    mean = sum(
        Fraction(distinct_types * count, total)
        for distinct_types, count in enumerate(histogram, start=1)
    )
    second = sum(
        Fraction(distinct_types**2 * count, total)
        for distinct_types, count in enumerate(histogram, start=1)
    )
    variance = second - mean * mean
    expected_mean = Fraction(2 * m + 1, 2)
    expected_variance = Fraction(4 * m * m - 2 * m - 1, 4 * (2 * m - 1))
    if mean != expected_mean or variance != expected_variance:
        raise AssertionError(f"support moment identity failed q={q}")

    catalogue = BudgetCatalogue(q, q)
    if catalogue.count != total:
        raise AssertionError(f"full catalogue cardinality failed q={q}")
    stream = hashlib.sha256()
    budget_digests: dict[str, str] = {}
    budget_counts: dict[str, int] = {}
    next_budget = 1
    for rank in range(total):
        composition = catalogue.unrank(rank)
        if catalogue.rank(composition) != rank:
            raise AssertionError(f"catalogue rank round trip failed q={q}, rank={rank}")
        realized = 2 * sum(value > 0 for value in composition[:-1]) + int(
            composition[-1] > 0
        )
        stream.update((f"{rank}|{','.join(map(str, composition))}\n").encode())
        while next_budget <= q and rank + 1 == sum(histogram[:next_budget]):
            budget_counts[str(next_budget)] = rank + 1
            budget_digests[str(next_budget)] = stream.copy().hexdigest()
            next_budget += 1
        if realized < 1 or realized > q:
            raise AssertionError(f"invalid realized support q={q}, rank={rank}")

    checks = {str(budget): sum(histogram[:budget]) for budget in (5, 7, 9, m)}
    if checks[str(m)] * 2 != total:
        raise AssertionError(f"half-catalogue boundary failed q={q}")
    return {
        "q": q,
        "m": m,
        "fixed_classes": total,
        "support_histogram": histogram,
        "budget_counts": checks,
        "half_catalogue_budget": m,
        "mean_distinct_child_types": fraction_record(mean),
        "variance_distinct_child_types": fraction_record(variance),
        "full_catalogue_stream_sha256": stream.hexdigest(),
        "selected_budget_stream_sha256": {
            str(budget): budget_digests[str(budget)] for budget in (5, 7, 9, m)
        },
        "all_rank_round_trips_passed": True,
        "histogram_symmetric": True,
    }


def main() -> None:
    expected = {
        22: [1, 11, 110, 550, 2475, 7425, 19800, 39600, 69300, 97020, 116424, 116424, 97020, 69300, 39600, 19800, 7425, 2475, 550, 110, 11, 1],
        24: [1, 12, 132, 726, 3630, 12100, 36300, 81675, 163350, 261360, 365904, 426888, 426888, 365904, 261360, 163350, 81675, 36300, 12100, 3630, 726, 132, 12, 1],
        26: [1, 13, 156, 936, 5148, 18876, 62920, 157300, 353925, 637065, 1019304, 1359072, 1585584, 1585584, 1359072, 1019304, 637065, 353925, 157300, 62920, 18876, 5148, 936, 156, 13, 1],
    }
    cases = []
    for q in (22, 24, 26):
        case = evaluate(q)
        if case["support_histogram"] != expected[q]:
            raise AssertionError(f"frozen support histogram failed q={q}")
        cases.append(case)
    report = {
        "schema": "theorica.height-two-complement-fixed-support/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "joint_law": {
            "z=0": "binom(m,r)*binom(m-1,r-1)",
            "z=1": "binom(m,r)*binom(m-1,r)",
        },
        "cases": cases,
        "total_classes_round_tripped": sum(case["fixed_classes"] for case in cases),
        "overall_passed": True,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
