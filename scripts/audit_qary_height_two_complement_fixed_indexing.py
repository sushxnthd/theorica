#!/usr/bin/env python3
"""Independent exhaustive audit of constructive height-two indexing."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path

ROOT = Path("results/qary_height_two_complement_fixed_indexing")
PRIMARY = ROOT / "results.json"
OUT = ROOT / "audit.json"
PROTOCOL_COMMIT = "043c9f23de9252679255742f87c968b3300fc3e3"


def exhaustive_fixed(q: int) -> tuple[int, set[tuple[int, ...]]]:
    visited = 0
    fixed: set[tuple[int, ...]] = set()
    for shape in itertools.combinations_with_replacement(range(q + 1), q):
        visited += 1
        complement = tuple(q - value for value in reversed(shape))
        if shape == complement:
            fixed.add(shape)
    return visited, fixed


def independent_stream(q: int) -> tuple[str, set[tuple[int, ...]]]:
    m = q // 2
    digest = hashlib.sha256()
    shapes: set[tuple[int, ...]] = set()
    for rank, bars in enumerate(itertools.combinations(range(q), m)):
        previous = -1
        composition: list[int] = []
        for bar in bars:
            composition.append(bar - previous - 1)
            previous = bar
        composition.append(q - previous - 1)
        multiplicities = [0] * (q + 1)
        for child_type, count in enumerate(composition[:-1]):
            multiplicities[child_type] = count
            multiplicities[q - child_type] = count
        multiplicities[m] = 2 * composition[-1]
        shape = tuple(
            child_type
            for child_type, count in enumerate(multiplicities)
            for _ in range(count)
        )
        shapes.add(shape)
        line = "|".join(
            (
                str(rank),
                ",".join(map(str, bars)),
                ",".join(map(str, composition)),
                ",".join(map(str, multiplicities)),
            )
        )
        digest.update((line + "\n").encode())
    return digest.hexdigest(), shapes


def main() -> None:
    primary = json.loads(PRIMARY.read_text(encoding="utf-8"))
    primary_cases = {int(case["q"]): case for case in primary["cases"]}
    audits: list[dict[str, object]] = []

    for q in (11, 12):
        visited, exhaustive = exhaustive_fixed(q)
        expected_visited = math.comb(2 * q, q)
        expected_fixed = 0 if q % 2 else math.comb(q, q // 2)
        if visited != expected_visited or len(exhaustive) != expected_fixed:
            raise AssertionError(f"sealed exhaustive prediction failed for q={q}")
        case: dict[str, object] = {
            "q": q,
            "ambient_shapes_visited": visited,
            "explicit_complement_fixed_shapes": len(exhaustive),
            "ambient_prediction_matched": True,
        }
        if q == 12:
            digest, constructed = independent_stream(q)
            if constructed != exhaustive:
                raise AssertionError("q=12 constructive image differs from exhaustive fixed set")
            if digest != primary_cases[q]["rank_shape_stream_sha256"]:
                raise AssertionError("q=12 primary and audit stream digests differ")
            case.update(
                {
                    "constructive_image_equals_exhaustive_set": True,
                    "rank_shape_stream_sha256": digest,
                    "primary_digest_matched": True,
                }
            )
        audits.append(case)

    digest14, shapes14 = independent_stream(14)
    if len(shapes14) != 3432:
        raise AssertionError("q=14 independent image cardinality failed")
    if digest14 != primary_cases[14]["rank_shape_stream_sha256"]:
        raise AssertionError("q=14 primary and audit stream digests differ")
    audits.append(
        {
            "q": 14,
            "independent_constructive_shapes": len(shapes14),
            "rank_shape_stream_sha256": digest14,
            "primary_digest_matched": True,
        }
    )

    report = {
        "schema": "theorica.height-two-complement-fixed-indexing-audit/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "production_imports": 0,
        "cases": audits,
        "total_ambient_shapes_exhaustively_visited": sum(
            int(case.get("ambient_shapes_visited", 0)) for case in audits
        ),
        "overall_passed": True,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
