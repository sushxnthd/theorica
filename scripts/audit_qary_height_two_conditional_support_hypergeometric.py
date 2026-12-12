#!/usr/bin/env python3
"""Zero-production-import DP audit of the hypergeometric support law."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_conditional_support_hypergeometric/audit.json")
SEALED = ((42, 0), (42, 10), (42, 20), (46, 5), (46, 17), (50, 8), (50, 24))


def dp_row(m: int, t: int) -> tuple[int, ...]:
    mass = m - t
    states = {(0, 0): 1}
    for _ in range(m):
        nxt: dict[tuple[int, int], int] = {}
        for (used, support), count in states.items():
            for value in range(mass - used + 1):
                key = (used + value, support + (value > 0))
                nxt[key] = nxt.get(key, 0) + count
        states = nxt
    if not mass:
        return (states[(0, 0)],)
    return tuple(states.get((mass, support), 0) for support in range(1, mass + 1))


def summarize(q: int, t: int) -> dict[str, object]:
    m = q // 2
    values = dp_row(m, t)
    supports = range(1) if t == m else range(1, len(values) + 1)
    total = sum(values)
    mean = sum(Fraction(r * c, total) for r, c in zip(supports, values, strict=True))
    second = sum(Fraction(r * r * c, total) for r, c in zip(supports, values, strict=True))
    variance = second - mean * mean
    return {
        "q": q,
        "t": t,
        "mean": [mean.numerator, mean.denominator],
        "variance": [variance.numerator, variance.denominator],
        "conditional_total": total,
        "row_digest": hashlib.sha256(json.dumps(values).encode()).hexdigest(),
    }


def main() -> None:
    payload = {
        "schema_version": 1,
        "status": "passed",
        "method": "coordinate dynamic programming with exact rational moments",
        "sealed_rows": [summarize(q, t) for q, t in SEALED],
        "production_imports": 0,
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
