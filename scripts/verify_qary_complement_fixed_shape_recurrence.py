#!/usr/bin/env python3
"""Exact two-scalar recurrence for complement-fixed complete-tree shapes."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

OUT = Path("results/qary_complement_fixed_shape_recurrence/results.json")


def weak_compositions(parts: int, total: int) -> int:
    if total == 0:
        return 1
    if parts == 0:
        return 0
    return math.comb(parts + total - 1, total)


def step(q: int, total_shapes: int, fixed_shapes: int) -> tuple[int, int]:
    if (total_shapes - fixed_shapes) % 2:
        raise ArithmeticError("non-fixed shapes do not form complement pairs")
    paired_orbits = (total_shapes - fixed_shapes) // 2
    next_total = math.comb(total_shapes + q - 1, q)
    next_fixed = sum(
        weak_compositions(paired_orbits, paired_multiplicity)
        * weak_compositions(fixed_shapes, q - 2 * paired_multiplicity)
        for paired_multiplicity in range(q // 2 + 1)
    )
    return next_total, next_fixed


def evaluate(q: int, height: int) -> dict[str, object]:
    total_shapes, fixed_shapes = 2, 0
    lineage = [
        {
            "height": 0,
            "total_shape_classes": total_shapes,
            "complement_fixed_shape_classes": fixed_shapes,
        }
    ]
    for level in range(1, height + 1):
        total_shapes, fixed_shapes = step(q, total_shapes, fixed_shapes)
        lineage.append(
            {
                "height": level,
                "total_shape_classes": total_shapes,
                "complement_fixed_shape_classes": fixed_shapes,
            }
        )
    stream = "\n".join(
        f"{item['height']}|{item['total_shape_classes']}|{item['complement_fixed_shape_classes']}"
        for item in lineage
    )
    return {
        "q": q,
        "height": height,
        "leaf_count": q**height,
        "total_shape_classes": total_shapes,
        "complement_fixed_shape_classes": fixed_shapes,
        "lineage": lineage,
        "lineage_sha256": hashlib.sha256(stream.encode()).hexdigest(),
    }


def main() -> None:
    cases = [
        evaluate(2, 4),
        evaluate(2, 5),
        evaluate(2, 6),
        evaluate(4, 2),
        evaluate(6, 2),
        evaluate(3, 4),
    ]
    by_key = {(case["q"], case["height"]): case for case in cases}
    regressions = {(2, 4): 23, (2, 5): 380, (4, 2): 6}
    for key, expected in regressions.items():
        if by_key[key]["complement_fixed_shape_classes"] != expected:
            raise AssertionError(f"regression failed for {key}")
    if by_key[(3, 4)]["complement_fixed_shape_classes"] != 0:
        raise AssertionError("odd-arity structural zero failed")
    report = {
        "schema": "theorica.complement-fixed-shape-recurrence/1",
        "method": "involution-fixed multiset recurrence",
        "protocol_commit": "41f8d75a6781a22f48e573ae1831e4964d8cb289",
        "cases": cases,
        "overall_passed": True,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
