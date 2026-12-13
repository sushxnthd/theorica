#!/usr/bin/env python3
"""Independent wreath-cycle and explicit-shape audit of the scalar recurrence."""
from __future__ import annotations

import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

SOURCE = Path("results/qary_complement_fixed_shape_recurrence/results.json")
OUT = Path("results/qary_complement_fixed_shape_recurrence/audit.json")


def cycle_type(permutation: tuple[int, ...]) -> tuple[int, ...]:
    unseen = set(range(len(permutation)))
    cycles: list[int] = []
    while unseen:
        node = min(unseen)
        length = 0
        while node in unseen:
            unseen.remove(node)
            node = permutation[node]
            length += 1
        cycles.append(length)
    return tuple(sorted(cycles))


def symmetric_types(q: int) -> Counter[tuple[int, ...]]:
    return Counter(cycle_type(item) for item in itertools.permutations(range(q)))


def convolve(
    left: Counter[tuple[int, ...]], right: Counter[tuple[int, ...]]
) -> Counter[tuple[int, ...]]:
    result: Counter[tuple[int, ...]] = Counter()
    for first, first_count in left.items():
        for second, second_count in right.items():
            result[tuple(sorted(first + second))] += first_count * second_count
    return result


def wreath_fixed_count(q: int, height: int) -> dict[str, int]:
    distribution: Counter[tuple[int, ...]] = Counter({(1,): 1})
    group_order = 1
    roots = symmetric_types(q)
    factorial = sum(roots.values())
    for _ in range(height):
        next_distribution: Counter[tuple[int, ...]] = Counter()
        for root_cycles, root_count in roots.items():
            partial: Counter[tuple[int, ...]] = Counter({(): root_count})
            for root_length in root_cycles:
                branch = Counter(
                    {
                        tuple(root_length * value for value in child_cycles):
                        count * group_order ** (root_length - 1)
                        for child_cycles, count in distribution.items()
                    }
                )
                partial = convolve(partial, branch)
            next_distribution.update(partial)
        group_order = factorial * group_order**q
        if sum(next_distribution.values()) != group_order:
            raise AssertionError("independent wreath mass mismatch")
        distribution = next_distribution
    twisted_weight = sum(
        count * (0 if any(value % 2 for value in cycles) else 2 ** len(cycles))
        for cycles, count in distribution.items()
    )
    if twisted_weight % group_order:
        raise AssertionError("independent twisted quotient is not integral")
    return {
        "group_order": group_order,
        "distinct_cycle_types": len(distribution),
        "twisted_weight": twisted_weight,
        "complement_fixed_shape_classes": twisted_weight // group_order,
    }


def explicit_senary_height_two() -> dict[str, int]:
    height_one = tuple(range(7))
    shapes = tuple(itertools.combinations_with_replacement(height_one, 6))
    fixed = sum(
        tuple(sorted(6 - value for value in shape)) == shape for shape in shapes
    )
    return {"total_shape_classes": len(shapes), "complement_fixed_shape_classes": fixed}


def main() -> None:
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    primary = {(case["q"], case["height"]): case for case in source["cases"]}
    wreath_cases = {
        "binary_height_six": wreath_fixed_count(2, 6),
        "senary_height_two": wreath_fixed_count(6, 2),
        "ternary_height_four": wreath_fixed_count(3, 4),
    }
    expected = {
        "binary_height_six": primary[(2, 6)]["complement_fixed_shape_classes"],
        "senary_height_two": primary[(6, 2)]["complement_fixed_shape_classes"],
        "ternary_height_four": primary[(3, 4)]["complement_fixed_shape_classes"],
    }
    senary_shapes = explicit_senary_height_two()
    passed = (
        all(
            wreath_cases[name]["complement_fixed_shape_classes"] == value
            for name, value in expected.items()
        )
        and senary_shapes["total_shape_classes"] == 924
        and senary_shapes["complement_fixed_shape_classes"] == expected["senary_height_two"]
    )
    report = {
        "schema": "theorica.complement-fixed-shape-recurrence-audit/1",
        "production_imports": 0,
        "method": "independent wreath cycles plus explicit senary height-two shapes",
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "wreath_cases": wreath_cases,
        "senary_height_two_explicit_shapes": senary_shapes,
        "overall_passed": passed,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
