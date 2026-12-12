from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


class AuditError(ValueError):
    pass


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def terms(pairs: int, draws: int, support: int, price: Fraction):
    total = pairs + draws
    p = Fraction(pairs - support, total)
    now = p - price
    after_new = Fraction(pairs - support - 1, total + 1) - price
    after_old = Fraction(pairs - support, total + 1) - price
    perfect = max(Fraction(0), now + p * max(Fraction(0), after_new) + (1 - p) * max(Fraction(0), after_old))
    return now, p * after_new, (1 - p) * after_old, perfect


def loss(row, decision):
    now, new, old, perfect = row
    x, y, z = decision
    return perfect - now * x - new * y - old * z


def endpoint_vertices(left, right):
    # The feasible policy region 0<=y,z<=x<=1 is a square pyramid.  The
    # minimum of the upper envelope of two affine losses lies at a pyramid
    # vertex or where their equality plane cuts one of its eight edges.
    apex = (Fraction(0), Fraction(0), Fraction(0))
    square = tuple(
        (Fraction(1), Fraction(y), Fraction(z))
        for y, z in ((0, 0), (1, 0), (0, 1), (1, 1))
    )
    edges = [(apex, corner) for corner in square]
    edges.extend(
        (square[first], square[second])
        for first, second in ((0, 1), (0, 2), (1, 3), (2, 3))
    )
    decisions = {apex, *square}
    for start, finish in edges:
        difference_at_start = loss(left, start) - loss(right, start)
        difference_at_finish = loss(left, finish) - loss(right, finish)
        slope = difference_at_finish - difference_at_start
        if not slope:
            continue
        fraction = -difference_at_start / slope
        if 0 <= fraction <= 1:
            decisions.add(
                tuple(a + fraction * (b - a) for a, b in zip(start, finish, strict=True))
            )
    scored = tuple((max(loss(left, decision), loss(right, decision)), decision) for decision in decisions)
    value = min(score for score, _ in scored)
    return value, tuple(decision + (score,) for score, decision in scored if score == value)


def prices(pairs: int, draws: int, lower: int, upper: int):
    boundary = {Fraction(0), Fraction(1)}
    for support in range(lower, upper + 1):
        total = pairs + draws
        for numerator, denominator in (
            (pairs - support, total),
            (pairs - support, total + 1),
            (pairs - support - 1, total + 1),
        ):
            if 0 <= numerator <= denominator:
                boundary.add(Fraction(numerator, denominator))
    ordered = sorted(boundary)
    return tuple(sorted(boundary | {(left + right) / 2 for left, right in zip(ordered, ordered[1:])}))


def verify(pairs: int, draws: int, lower: int, upper: int, price: Fraction):
    rows = tuple(terms(pairs, draws, support, price) for support in range(lower, upper + 1))
    value, candidates = endpoint_vertices(rows[0], rows[-1])
    for point in candidates:
        x, y, z, _ = point
        regrets = tuple(perfect - now * x - new * y - old * z for now, new, old, perfect in rows)
        if max(regrets) == value:
            return value
    raise AuditError(f"interior state raises regret at {(pairs, draws, lower, upper, price)}")


def execute():
    digest = hashlib.sha256()
    cases = 0
    intervals = 0
    for pairs in range(2, 17):
        for draws in range(13):
            maximum = min(pairs, draws)
            for width in range(2, maximum + 1):
                for lower in range(maximum - width + 1):
                    upper = lower + width
                    intervals += 1
                    for price in prices(pairs, draws, lower, upper):
                        value = verify(pairs, draws, lower, upper, price)
                        digest.update(f"{pairs},{draws},{lower},{upper},{price},{value}\n".encode())
                        cases += 1
    sealed_cases = 0
    for pairs, draws, lower, upper in (
        (31, 17, 0, 17),
        (257, 40, 7, 39),
        (65_537, 40, 0, 40),
        (439_243_762_050_048, 4, 0, 4),
    ):
        for price in prices(pairs, draws, lower, upper):
            value = verify(pairs, draws, lower, upper, price)
            digest.update(f"sealed:{pairs},{draws},{lower},{upper},{price},{value}\n".encode())
            sealed_cases += 1
    return {
        "status": "PASS_INDEPENDENT_RECONSTRUCTION",
        "opened_intervals": intervals,
        "opened_cases": cases,
        "sealed_cases": sealed_cases,
        "certificate_digest": digest.hexdigest(),
        "production_imports": [],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = execute()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload)
    print(json.dumps({"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()}))


if __name__ == "__main__":
    main()
