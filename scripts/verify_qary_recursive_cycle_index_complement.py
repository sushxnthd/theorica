#!/usr/bin/env python3
"""Exact wreath-cycle evaluator for complement-fixed complete-tree orbits."""
from __future__ import annotations

import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

OUT = Path("results/qary_recursive_cycle_index_complement/results.json")


def permutation_cycle_type(permutation: tuple[int, ...]) -> tuple[int, ...]:
    seen: set[int] = set()
    cycles: list[int] = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        node = start
        length = 0
        while node not in seen:
            seen.add(node)
            length += 1
            node = permutation[node]
        cycles.append(length)
    return tuple(sorted(cycles))


def symmetric_cycle_distribution(q: int) -> Counter[tuple[int, ...]]:
    return Counter(permutation_cycle_type(p) for p in itertools.permutations(range(q)))


def convolve(
    left: Counter[tuple[int, ...]], right: Counter[tuple[int, ...]]
) -> Counter[tuple[int, ...]]:
    out: Counter[tuple[int, ...]] = Counter()
    for a, ca in left.items():
        for b, cb in right.items():
            out[tuple(sorted(a + b))] += ca * cb
    return out


def wreath_cycle_distribution(q: int, height: int) -> tuple[Counter[tuple[int, ...]], int]:
    distribution: Counter[tuple[int, ...]] = Counter({(1,): 1})
    group_order = 1
    root_types = symmetric_cycle_distribution(q)
    for _ in range(height):
        next_distribution: Counter[tuple[int, ...]] = Counter()
        for root_cycles, root_count in root_types.items():
            partial: Counter[tuple[int, ...]] = Counter({(): root_count})
            for length in root_cycles:
                branch = Counter(
                    {
                        tuple(length * size for size in child_cycles):
                        count * group_order ** (length - 1)
                        for child_cycles, count in distribution.items()
                    }
                )
                partial = convolve(partial, branch)
            next_distribution.update(partial)
        group_order = len(list(itertools.permutations(range(q)))) * group_order**q
        if sum(next_distribution.values()) != group_order:
            raise AssertionError("wreath recurrence lost group mass")
        distribution = next_distribution
    return distribution, group_order


def alternating_weight(cycles: tuple[int, ...]) -> int:
    return 0 if any(length % 2 for length in cycles) else 1 << len(cycles)


def evaluate(q: int, height: int) -> dict[str, object]:
    distribution, group_order = wreath_cycle_distribution(q, height)
    twisted_weight = sum(
        count * alternating_weight(cycles) for cycles, count in distribution.items()
    )
    eligible = sum(
        count for cycles, count in distribution.items() if alternating_weight(cycles)
    )
    stream = "\n".join(
        f"{','.join(map(str, cycles))}|{distribution[cycles]}|{alternating_weight(cycles)}"
        for cycles in sorted(distribution)
    )
    if twisted_weight % group_order:
        raise AssertionError("twisted weight is not an orbit count")
    return {
        "q": q,
        "height": height,
        "leaf_count": q**height,
        "group_order": group_order,
        "distinct_cycle_types": len(distribution),
        "all_even_cycle_automorphisms": eligible,
        "odd_cycle_rejections": group_order - eligible,
        "twisted_weight": twisted_weight,
        "complement_fixed_orbits": twisted_weight // group_order,
        "cycle_distribution_sha256": hashlib.sha256(stream.encode()).hexdigest(),
    }


def main() -> None:
    cases = [evaluate(2, 4), evaluate(2, 5), evaluate(4, 2)]
    if cases[0]["twisted_weight"] != 753664 or cases[0]["complement_fixed_orbits"] != 23:
        raise AssertionError("q=2,h=4 regression failed")
    report = {
        "schema": "theorica.recursive-cycle-index-complement/1",
        "method": "exact wreath-product leaf-cycle distribution",
        "cases": cases,
        "overall_passed": True,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
