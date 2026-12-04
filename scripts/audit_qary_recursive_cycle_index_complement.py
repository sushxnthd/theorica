#!/usr/bin/env python3
"""Independent canonical-shape audit for complement-fixed tree orbits."""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

SOURCE = Path("results/qary_recursive_cycle_index_complement/results.json")
OUT = Path("results/qary_recursive_cycle_index_complement/audit.json")


def shape_counts(q: int, height: int) -> dict[str, object]:
    weights = {0: 0, 1: 1}
    complements = {0: 1, 1: 0}
    shapes = (0, 1)
    digest = hashlib.sha256()
    for _ in range(height):
        multisets = tuple(itertools.combinations_with_replacement(shapes, q))
        ids = {shape: index for index, shape in enumerate(multisets)}
        next_weights: dict[int, int] = {}
        next_complements: dict[int, int] = {}
        for shape in multisets:
            identifier = ids[shape]
            next_weights[identifier] = sum(weights[child] for child in shape)
            dual = tuple(sorted(complements[child] for child in shape))
            next_complements[identifier] = ids[dual]
            digest.update(f"{shape}|{identifier}|{next_weights[identifier]}|{next_complements[identifier]}\n".encode())
        shapes = tuple(range(len(multisets)))
        weights = next_weights
        complements = next_complements
    half = q**height // 2
    half_shapes = tuple(shape for shape in shapes if weights[shape] == half)
    fixed = tuple(shape for shape in half_shapes if complements[shape] == shape)
    return {
        "q": q,
        "height": height,
        "total_shape_classes": len(shapes),
        "half_density_shape_classes": len(half_shapes),
        "complement_fixed_shape_classes": len(fixed),
        "shape_stream_sha256": digest.hexdigest(),
    }


def main() -> None:
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    cases = [shape_counts(2, 4), shape_counts(2, 5), shape_counts(4, 2)]
    primary = {(case["q"], case["height"]): case for case in source["cases"]}
    for case in cases:
        key = (case["q"], case["height"])
        if case["complement_fixed_shape_classes"] != primary[key]["complement_fixed_orbits"]:
            raise AssertionError(f"independent mismatch for {key}")
    if cases[0]["total_shape_classes"] != 231 or cases[1]["total_shape_classes"] != 26796 or cases[2]["total_shape_classes"] != 70:
        raise AssertionError("frozen total-shape prediction failed")
    report = {
        "schema": "theorica.recursive-cycle-index-complement-audit/1",
        "method": "zero-production-import canonical unordered child multisets",
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "cases": cases,
        "overall_passed": True,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
