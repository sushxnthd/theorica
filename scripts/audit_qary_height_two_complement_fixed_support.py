#!/usr/bin/env python3
"""Zero-production-import audit of the height-two child-type support law."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

ROOT = Path("results/qary_height_two_complement_fixed_support")
PRIMARY = ROOT / "results.json"
OUT = ROOT / "audit.json"
PROTOCOL_COMMIT = "8817fffdf8b177168a0e71475c26d3d8894be3a9"


def from_bars(bars: tuple[int, ...], slots: int) -> tuple[int, ...]:
    cuts = (-1,) + bars + (slots,)
    return tuple(cuts[index + 1] - cuts[index] - 1 for index in range(len(cuts) - 1))


def positive_vectors(total: int, parts: int):
    if parts == 1:
        yield (total,)
        return
    for cuts in itertools.combinations(range(1, total), parts - 1):
        endpoints = (0,) + cuts + (total,)
        yield tuple(endpoints[i + 1] - endpoints[i] for i in range(parts))


def cell_stream(m: int, distinct_types: int, digest: hashlib._Hash) -> int:
    r, z = divmod(distinct_types, 2)
    count = 0
    for support in itertools.combinations(range(m), r):
        for values in positive_vectors(m, r + z):
            composition = [0] * (m + 1)
            for index, value in zip(support, values[:r], strict=True):
                composition[index] = value
            if z:
                composition[m] = values[-1]
            digest.update((f"{count}|{','.join(map(str, composition))}\n").encode())
            count += 1
    return count


def audit_case(primary: dict[str, object]) -> dict[str, object]:
    q = int(primary["q"])
    m = q // 2
    total = math.comb(q, m)
    histogram = [0] * q
    for bars in itertools.combinations(range(q), m):
        composition = from_bars(bars, q)
        r = sum(value > 0 for value in composition[:-1])
        z = int(composition[-1] > 0)
        histogram[2 * r + z - 1] += 1
    if histogram != primary["support_histogram"] or sum(histogram) != total:
        raise AssertionError(f"independent histogram mismatch q={q}")

    digest = hashlib.sha256()
    global_rank = 0
    selected: dict[str, str] = {}
    for distinct_types in range(1, q + 1):
        cell_digest = hashlib.sha256()
        cell_total = cell_stream(m, distinct_types, cell_digest)
        if cell_total != histogram[distinct_types - 1]:
            raise AssertionError(f"independent cell mismatch q={q}, d={distinct_types}")
        r, z = divmod(distinct_types, 2)
        for support in itertools.combinations(range(m), r):
            for values in positive_vectors(m, r + z):
                composition = [0] * (m + 1)
                for index, value in zip(support, values[:r], strict=True):
                    composition[index] = value
                if z:
                    composition[m] = values[-1]
                digest.update((f"{global_rank}|{','.join(map(str, composition))}\n").encode())
                global_rank += 1
        if distinct_types in (5, 7, 9, m):
            selected[str(distinct_types)] = digest.copy().hexdigest()
    if global_rank != total:
        raise AssertionError(f"independent stream cardinality mismatch q={q}")
    if digest.hexdigest() != primary["full_catalogue_stream_sha256"]:
        raise AssertionError(f"independent full stream mismatch q={q}")
    if selected != primary["selected_budget_stream_sha256"]:
        raise AssertionError(f"independent budget stream mismatch q={q}")

    mean = sum(Fraction((d + 1) * count, total) for d, count in enumerate(histogram))
    second = sum(
        Fraction((d + 1) ** 2 * count, total) for d, count in enumerate(histogram)
    )
    variance = second - mean * mean
    if mean != Fraction(2 * m + 1, 2):
        raise AssertionError(f"independent mean mismatch q={q}")
    if variance != Fraction(4 * m * m - 2 * m - 1, 4 * (2 * m - 1)):
        raise AssertionError(f"independent variance mismatch q={q}")
    return {
        "q": q,
        "classes_regenerated_from_global_bars": total,
        "support_histogram": histogram,
        "full_catalogue_stream_sha256": digest.hexdigest(),
        "selected_budget_stream_sha256": selected,
        "mean": f"{mean.numerator}/{mean.denominator}",
        "variance": f"{variance.numerator}/{variance.denominator}",
        "all_independent_checks_passed": True,
    }


def main() -> None:
    primary = json.loads(PRIMARY.read_text(encoding="utf-8"))
    cases = [audit_case(case) for case in primary["cases"]]
    report = {
        "schema": "theorica.height-two-complement-fixed-support-audit/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "production_imports": 0,
        "cases": cases,
        "total_classes_regenerated": sum(
            case["classes_regenerated_from_global_bars"] for case in cases
        ),
        "overall_passed": True,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
