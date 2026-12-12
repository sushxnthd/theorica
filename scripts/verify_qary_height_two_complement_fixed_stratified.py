#!/usr/bin/env python3
"""Verify exact central-multiplicity strata for reusable height-two classes."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_complement_fixed_stratified/results.json")
PROTOCOL_COMMIT = "b9e4447eaae7a7484604199f3ec129b35d7896ec"


def combination_unrank(rank: int, universe: int, size: int) -> tuple[int, ...]:
    total = math.comb(universe, size)
    if not 0 <= rank < total:
        raise ValueError(f"rank {rank} outside [0,{total})")
    values: list[int] = []
    lower = 0
    for index in range(size):
        remaining = size - index - 1
        for candidate in range(lower, universe - remaining):
            block = math.comb(universe - candidate - 1, remaining)
            if rank < block:
                values.append(candidate)
                lower = candidate + 1
                break
            rank -= block
        else:  # pragma: no cover
            raise AssertionError("combination unrank exhausted its universe")
    return tuple(values)


def bars_to_composition(bars: tuple[int, ...], slots: int) -> tuple[int, ...]:
    previous = -1
    parts: list[int] = []
    for bar in bars:
        parts.append(bar - previous - 1)
        previous = bar
    parts.append(slots - previous - 1)
    return tuple(parts)


def composition_to_shape(composition: tuple[int, ...]) -> tuple[int, ...]:
    m = len(composition) - 1
    q = 2 * m
    multiplicities = [0] * (q + 1)
    for child_type, count in enumerate(composition[:-1]):
        multiplicities[child_type] = count
        multiplicities[q - child_type] = count
    multiplicities[m] = 2 * composition[-1]
    return tuple(
        child_type
        for child_type, count in enumerate(multiplicities)
        for _ in range(count)
    )


def global_composition(q: int, rank: int) -> tuple[int, ...]:
    m = q // 2
    return bars_to_composition(combination_unrank(rank, q, m), q)


def stratum_composition(q: int, central_half: int, rank: int) -> tuple[int, ...]:
    m = q // 2
    remaining = m - central_half
    slots = remaining + m - 1
    bars = combination_unrank(rank, slots, m - 1)
    return bars_to_composition(bars, slots) + (central_half,)


def digest_shapes(shapes: set[tuple[int, ...]]) -> str:
    digest = hashlib.sha256()
    for shape in sorted(shapes):
        digest.update((",".join(map(str, shape)) + "\n").encode())
    return digest.hexdigest()


def fraction_record(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def evaluate(q: int, role: str) -> dict[str, object]:
    m = q // 2
    total = math.comb(q, m)
    global_shapes: set[tuple[int, ...]] = set()
    global_histogram = [0] * (m + 1)
    for rank in range(total):
        composition = global_composition(q, rank)
        global_histogram[composition[-1]] += 1
        global_shapes.add(composition_to_shape(composition))
    if len(global_shapes) != total:
        raise AssertionError(f"global image collision for q={q}")

    strata: list[dict[str, object]] = []
    union: set[tuple[int, ...]] = set()
    for central_half in range(m + 1):
        predicted = math.comb(2 * m - central_half - 1, m - 1)
        local: set[tuple[int, ...]] = set()
        stream = hashlib.sha256()
        for rank in range(predicted):
            composition = stratum_composition(q, central_half, rank)
            if sum(composition) != m or composition[-1] != central_half:
                raise AssertionError(f"bad stratum image q={q}, t={central_half}")
            shape = composition_to_shape(composition)
            local.add(shape)
            stream.update(
                (
                    f"{rank}|{','.join(map(str, composition))}|"
                    f"{','.join(map(str, shape))}\n"
                ).encode()
            )
        if len(local) != predicted or union.intersection(local):
            raise AssertionError(f"stratum collision for q={q}, t={central_half}")
        union.update(local)
        tail = Fraction(math.comb(2 * m - central_half, m), total)
        strata.append(
            {
                "central_half_multiplicity": central_half,
                "central_multiplicity": 2 * central_half,
                "classes": predicted,
                "tail_probability": fraction_record(tail),
                "local_rank_min": 0,
                "local_rank_max": predicted - 1,
                "rank_shape_stream_sha256": stream.hexdigest(),
            }
        )
    if union != global_shapes or global_histogram != [s["classes"] for s in strata]:
        raise AssertionError(f"stratified image mismatch for q={q}")

    mean = sum(Fraction(2 * t * count, total) for t, count in enumerate(global_histogram))
    second = sum(
        Fraction((2 * t) ** 2 * count, total)
        for t, count in enumerate(global_histogram)
    )
    variance = second - mean * mean
    predicted_mean = Fraction(2 * m, m + 1)
    predicted_variance = Fraction(4 * m * m * (2 * m + 1), (m + 1) ** 2 * (m + 2))
    if mean != predicted_mean or variance != predicted_variance:
        raise AssertionError(f"moment mismatch for q={q}")
    return {
        "q": q,
        "role": role,
        "fixed_classes": total,
        "stratum_counts": global_histogram,
        "strata": strata,
        "mean_central_multiplicity": fraction_record(mean),
        "variance_central_multiplicity": fraction_record(variance),
        "canonical_shape_set_sha256": digest_shapes(global_shapes),
        "strata_partition_global_image": True,
        "all_local_ranks_gap_free": True,
    }


def main() -> None:
    cases = [
        evaluate(16, "sealed-distribution-holdout"),
        evaluate(18, "sealed-distribution-holdout"),
        evaluate(20, "sealed-stratified-index-holdout"),
    ]
    expected = {
        16: [6435, 3432, 1716, 792, 330, 120, 36, 8, 1],
        18: [24310, 12870, 6435, 3003, 1287, 495, 165, 45, 9, 1],
    }
    for case in cases:
        q = int(case["q"])
        if q in expected and case["stratum_counts"] != expected[q]:
            raise AssertionError(f"sealed stratum counts failed for q={q}")
    report = {
        "schema": "theorica.height-two-complement-fixed-stratified/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "exact_stratum_law": "binom(2m-t-1,m-1)",
        "exact_tail_law": "binom(2m-t,m)/binom(2m,m)",
        "limit_law": "P(T=t) -> 2^(-t-1)",
        "cases": cases,
        "total_fixed_classes_checked": sum(int(case["fixed_classes"]) for case in cases),
        "overall_passed": True,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
