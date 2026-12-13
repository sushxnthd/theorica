#!/usr/bin/env python3
"""Zero-production-import audit of stratified reusable height-two classes."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

ROOT = Path("results/qary_height_two_complement_fixed_stratified")
PRIMARY = ROOT / "results.json"
OUT = ROOT / "audit.json"
PROTOCOL_COMMIT = "b9e4447eaae7a7484604199f3ec129b35d7896ec"


def from_bars(bars: tuple[int, ...], slots: int) -> tuple[int, ...]:
    cuts = (-1,) + bars + (slots,)
    return tuple(cuts[index + 1] - cuts[index] - 1 for index in range(len(cuts) - 1))


def to_shape(composition: tuple[int, ...]) -> tuple[int, ...]:
    m = len(composition) - 1
    q = 2 * m
    counts = [0] * (q + 1)
    for index, value in enumerate(composition[:-1]):
        counts[index] = value
        counts[q - index] = value
    counts[m] = 2 * composition[-1]
    return tuple(index for index, count in enumerate(counts) for _ in range(count))


def shape_digest(shapes: set[tuple[int, ...]]) -> str:
    digest = hashlib.sha256()
    for shape in sorted(shapes):
        digest.update((",".join(map(str, shape)) + "\n").encode())
    return digest.hexdigest()


def stream_digest(compositions: list[tuple[int, ...]]) -> str:
    digest = hashlib.sha256()
    for rank, composition in enumerate(compositions):
        shape = to_shape(composition)
        digest.update(
            (
                f"{rank}|{','.join(map(str, composition))}|"
                f"{','.join(map(str, shape))}\n"
            ).encode()
        )
    return digest.hexdigest()


def audit_case(primary: dict[str, object]) -> dict[str, object]:
    q = int(primary["q"])
    m = q // 2
    total = math.comb(q, m)
    histogram = [0] * (m + 1)
    global_shapes: set[tuple[int, ...]] = set()
    for bars in itertools.combinations(range(q), m):
        composition = from_bars(bars, q)
        histogram[composition[-1]] += 1
        global_shapes.add(to_shape(composition))
    if len(global_shapes) != total or histogram != primary["stratum_counts"]:
        raise AssertionError(f"independent global reconstruction failed q={q}")

    primary_strata = {int(item["central_half_multiplicity"]): item for item in primary["strata"]}
    union: set[tuple[int, ...]] = set()
    stream_digests: list[str] = []
    for t in range(m + 1):
        slots = 2 * m - t - 1
        compositions = [from_bars(bars, slots) + (t,) for bars in itertools.combinations(range(slots), m - 1)]
        local = {to_shape(composition) for composition in compositions}
        expected = math.comb(2 * m - t - 1, m - 1)
        if len(local) != expected or union.intersection(local):
            raise AssertionError(f"independent stratum collision q={q}, t={t}")
        digest = stream_digest(compositions)
        if digest != primary_strata[t]["rank_shape_stream_sha256"]:
            raise AssertionError(f"stratum stream mismatch q={q}, t={t}")
        stream_digests.append(digest)
        union.update(local)
    if union != global_shapes:
        raise AssertionError(f"independent partition mismatch q={q}")

    mean = sum(Fraction(2 * t * count, total) for t, count in enumerate(histogram))
    second = sum(Fraction((2 * t) ** 2 * count, total) for t, count in enumerate(histogram))
    variance = second - mean * mean
    if mean != Fraction(2 * m, m + 1):
        raise AssertionError(f"mean mismatch q={q}")
    if variance != Fraction(4 * m * m * (2 * m + 1), (m + 1) ** 2 * (m + 2)):
        raise AssertionError(f"variance mismatch q={q}")
    canonical = shape_digest(global_shapes)
    if canonical != primary["canonical_shape_set_sha256"]:
        raise AssertionError(f"canonical image mismatch q={q}")
    return {
        "q": q,
        "global_classes_regenerated": len(global_shapes),
        "stratum_counts": histogram,
        "stratum_stream_sha256": stream_digests,
        "canonical_shape_set_sha256": canonical,
        "mean_central_multiplicity": f"{mean.numerator}/{mean.denominator}",
        "variance_central_multiplicity": f"{variance.numerator}/{variance.denominator}",
        "partition_and_moments_matched": True,
    }


def main() -> None:
    primary = json.loads(PRIMARY.read_text(encoding="utf-8"))
    cases = [audit_case(case) for case in primary["cases"]]
    report = {
        "schema": "theorica.height-two-complement-fixed-stratified-audit/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "production_imports": 0,
        "cases": cases,
        "total_fixed_classes_regenerated": sum(case["global_classes_regenerated"] for case in cases),
        "overall_passed": True,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
