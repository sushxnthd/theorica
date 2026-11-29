#!/usr/bin/env python3
"""Verify the exact height-two complement-fixed closed form."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_complement_fixed_closed_form/results.json")
PROTOCOL_COMMIT = "794efc52d4babe622283d09572c927af7a22cff1"


def weak_compositions(parts: int, total: int) -> int:
    if total == 0:
        return 1
    if parts == 0:
        return 0
    return math.comb(parts + total - 1, total)


def closed_form(q: int) -> tuple[int, int]:
    total = math.comb(2 * q, q)
    fixed = 0 if q % 2 else math.comb(q, q // 2)
    return total, fixed


def recurrence_fixed(q: int) -> int:
    fixed_children = 1 if q % 2 == 0 else 0
    paired_children = (q + 1 - fixed_children) // 2
    return sum(
        weak_compositions(paired_children, r)
        * weak_compositions(fixed_children, q - 2 * r)
        for r in range(q // 2 + 1)
    )


def evaluate(q: int, role: str) -> dict[str, object]:
    total, fixed = closed_form(q)
    recurrence = recurrence_fixed(q)
    if fixed != recurrence:
        raise AssertionError(f"closed form and recurrence disagree for q={q}")
    ratio = Fraction(fixed, total)
    return {
        "q": q,
        "height": 2,
        "role": role,
        "total_shape_classes": total,
        "closed_form_fixed_shape_classes": fixed,
        "recurrence_fixed_shape_classes": recurrence,
        "fixed_fraction_numerator": ratio.numerator,
        "fixed_fraction_denominator": ratio.denominator,
        "parity_boundary": "zero" if q % 2 else "central-binomial",
    }


def main() -> None:
    cases = [
        evaluate(4, "regression"),
        evaluate(6, "regression"),
        evaluate(8, "sealed-holdout"),
        evaluate(9, "sealed-holdout"),
        evaluate(10, "sealed-holdout"),
    ]
    expected = {4: (70, 6), 6: (924, 20), 8: (12870, 70), 9: (48620, 0), 10: (184756, 252)}
    for case in cases:
        q = int(case["q"])
        observed = (
            case["total_shape_classes"],
            case["closed_form_fixed_shape_classes"],
        )
        if observed != expected[q]:
            raise AssertionError(f"sealed expectation failed for q={q}: {observed}")
    stream = "\n".join(
        f"{c['q']}|{c['total_shape_classes']}|{c['closed_form_fixed_shape_classes']}"
        for c in cases
    )
    report = {
        "schema": "theorica.height-two-complement-fixed-closed-form/1",
        "protocol_commit": PROTOCOL_COMMIT,
        "theorem": {
            "total": "binom(2q,q)",
            "fixed_even_q": "binom(q,q/2)",
            "fixed_odd_q": 0,
            "even_fraction_asymptotic": "sqrt(2)*2^(-q)",
        },
        "cases": cases,
        "case_stream_sha256": hashlib.sha256(stream.encode()).hexdigest(),
        "overall_passed": True,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
