#!/usr/bin/env python3
"""Constructively rank every even-arity height-two complement-fixed shape."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

OUT = Path("results/qary_height_two_complement_fixed_indexing/results.json")
PROTOCOL_COMMIT = "043c9f23de9252679255742f87c968b3300fc3e3"


def combination_rank(combination: tuple[int, ...], universe: int) -> int:
    """Zero-based lexicographic rank of a fixed-size combination."""
    rank = 0
    previous = -1
    size = len(combination)
    for index, value in enumerate(combination):
        remaining = size - index - 1
        for candidate in range(previous + 1, value):
            rank += math.comb(universe - candidate - 1, remaining)
        previous = value
    return rank


def combination_unrank(rank: int, universe: int, size: int) -> tuple[int, ...]:
    """Inverse of :func:`combination_rank`."""
    total = math.comb(universe, size)
    if not 0 <= rank < total:
        raise ValueError(f"rank {rank} outside [0,{total})")
    values: list[int] = []
    lower = 0
    for index in range(size):
        remaining = size - index - 1
        maximum = universe - remaining
        for candidate in range(lower, maximum):
            block = math.comb(universe - candidate - 1, remaining)
            if rank < block:
                values.append(candidate)
                lower = candidate + 1
                break
            rank -= block
        else:  # pragma: no cover - guarded by the rank range
            raise AssertionError("combination unrank exhausted its universe")
    return tuple(values)


def bars_to_composition(bars: tuple[int, ...], total_slots: int) -> tuple[int, ...]:
    previous = -1
    parts: list[int] = []
    for bar in bars:
        parts.append(bar - previous - 1)
        previous = bar
    parts.append(total_slots - previous - 1)
    return tuple(parts)


def composition_to_bars(composition: tuple[int, ...]) -> tuple[int, ...]:
    cumulative = 0
    bars: list[int] = []
    for index, part in enumerate(composition[:-1]):
        cumulative += part
        bars.append(cumulative + index)
    return tuple(bars)


def composition_to_multiplicities(composition: tuple[int, ...]) -> tuple[int, ...]:
    m = len(composition) - 1
    q = 2 * m
    multiplicities = [0] * (q + 1)
    for child_type, count in enumerate(composition[:-1]):
        multiplicities[child_type] = count
        multiplicities[q - child_type] = count
    multiplicities[m] = 2 * composition[-1]
    return tuple(multiplicities)


def multiplicities_to_shape(multiplicities: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        child_type
        for child_type, count in enumerate(multiplicities)
        for _ in range(count)
    )


def evaluate_even(q: int, role: str) -> dict[str, object]:
    if q % 2:
        raise ValueError("constructive indexing requires even q")
    m = q // 2
    cardinality = math.comb(q, m)
    digest = hashlib.sha256()
    shapes: set[tuple[int, ...]] = set()
    for rank in range(cardinality):
        bars = combination_unrank(rank, q, m)
        if combination_rank(bars, q) != rank:
            raise AssertionError(f"rank round trip failed for q={q}, rank={rank}")
        composition = bars_to_composition(bars, q)
        if composition_to_bars(composition) != bars or sum(composition) != m:
            raise AssertionError(f"composition round trip failed for q={q}, rank={rank}")
        multiplicities = composition_to_multiplicities(composition)
        if sum(multiplicities) != q or multiplicities != multiplicities[::-1]:
            raise AssertionError(f"non-fixed image for q={q}, rank={rank}")
        shape = multiplicities_to_shape(multiplicities)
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
    if len(shapes) != cardinality:
        raise AssertionError(f"constructive image collision for q={q}")
    return {
        "q": q,
        "height": 2,
        "role": role,
        "ambient_shape_classes": math.comb(2 * q, q),
        "indexed_fixed_shape_classes": cardinality,
        "rank_min": 0,
        "rank_max": cardinality - 1,
        "rank_shape_stream_sha256": digest.hexdigest(),
        "all_rank_round_trips_passed": True,
        "all_images_complement_fixed": True,
    }


def main() -> None:
    cases = [
        evaluate_even(8, "regression"),
        evaluate_even(10, "regression"),
        evaluate_even(12, "sealed-exhaustive-holdout"),
        evaluate_even(14, "sealed-indexing-holdout"),
    ]
    expected = {8: 70, 10: 252, 12: 924, 14: 3432}
    for case in cases:
        q = int(case["q"])
        if case["indexed_fixed_shape_classes"] != expected[q]:
            raise AssertionError(f"sealed cardinality failed for q={q}")
    report = {
        "schema": "theorica.height-two-complement-fixed-indexing/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "bijection": "weak compositions of q/2 into q/2+1 parts",
        "ranking": "lexicographic combinatorial rank of q/2 bars among q slots",
        "odd_q_boundary": {"q": 11, "predicted_fixed_shape_classes": 0},
        "cases": cases,
        "overall_passed": True,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
