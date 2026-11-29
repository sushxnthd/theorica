#!/usr/bin/env python3
"""Zero-production-import explicit audit of the height-two closed form."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path

OUT = Path("results/qary_height_two_complement_fixed_closed_form/audit.json")
PROTOCOL_COMMIT = "794efc52d4babe622283d09572c927af7a22cff1"


def enumerate_shapes(q: int) -> dict[str, object]:
    all_stream = hashlib.sha256()
    fixed_stream = hashlib.sha256()
    visited = 0
    fixed = 0
    for shape in itertools.combinations_with_replacement(range(q + 1), q):
        encoded = ",".join(map(str, shape)).encode()
        all_stream.update(encoded + b"\n")
        visited += 1
        complement = tuple(sorted(q - child for child in shape))
        if shape == complement:
            fixed += 1
            fixed_stream.update(encoded + b"\n")
    expected_total = math.comb(2 * q, q)
    expected_fixed = 0 if q % 2 else math.comb(q, q // 2)
    if visited != expected_total:
        raise AssertionError(f"enumeration size mismatch for q={q}")
    if fixed != expected_fixed:
        raise AssertionError(f"fixed count mismatch for q={q}")
    return {
        "q": q,
        "height": 2,
        "explicit_shapes_visited": visited,
        "explicit_complement_fixed_shapes": fixed,
        "expected_total": expected_total,
        "expected_fixed": expected_fixed,
        "all_shape_stream_sha256": all_stream.hexdigest(),
        "fixed_shape_stream_sha256": fixed_stream.hexdigest(),
        "passed": True,
    }


def main() -> None:
    cases = [enumerate_shapes(q) for q in (8, 9, 10)]
    report = {
        "schema": "theorica.height-two-complement-fixed-explicit-audit/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "method": "explicit unordered child-type multisets; zero production imports",
        "cases": cases,
        "total_explicit_shapes_visited": sum(
            int(case["explicit_shapes_visited"]) for case in cases
        ),
        "overall_passed": all(bool(case["passed"]) for case in cases),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
