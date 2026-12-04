from __future__ import annotations

import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_adaptive_stopping_hypergeometric/results.json")
PROTOCOL_COMMIT = "f33a3f8ea52fa0ebffc1b88c3747cf1b516a86b7"


def row(m: int, n: int) -> dict[int, Fraction]:
    if n == 0:
        return {0: Fraction(1)}
    denominator = math.comb(m + n - 1, n)
    return {
        r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), denominator)
        for r in range(1, min(m, n) + 1)
    }


def probability(m: int, n: int, r: int) -> Fraction:
    return Fraction(m - r, m + n)


def continues(m: int, n: int, r: int, price: Fraction) -> bool:
    return (m - r) * price.denominator > price.numerator * (m + n)


def horizon(m: int, price: Fraction) -> int:
    if price <= 0:
        raise ValueError("positive price required")
    if price >= 1:
        return 0
    a, b = price.numerator, price.denominator
    raw = Fraction(b * (m - 1) - a * m, a)
    return max(1, math.ceil(raw))


def closed_policy(m: int, price: Fraction) -> dict[str, object]:
    h = horizon(m, price)
    expected_draws = Fraction()
    expected_support = Fraction()
    value = Fraction()
    survival = []
    row_terms = 0
    for n in range(h):
        active_mass = Fraction()
        for r, mass in row(m, n).items():
            if not continues(m, n, r, price):
                continue
            p = probability(m, n, r)
            active_mass += mass
            expected_draws += mass
            expected_support += mass * p
            value += mass * (p - price)
            row_terms += 1
        survival.append(active_mass)
    assert value == expected_support - price * expected_draws
    return {
        "horizon": h,
        "expected_draws": expected_draws,
        "expected_support": expected_support,
        "value": value,
        "survival": survival,
        "row_terms": row_terms,
    }


def forward_audit(m: int, price: Fraction) -> dict[str, object]:
    active = {(0, 0): Fraction(1)}
    stopped: dict[tuple[int, int], Fraction] = defaultdict(Fraction)
    survival = []
    while active:
        survival.append(sum(active.values(), Fraction()))
        nxt: dict[tuple[int, int], Fraction] = defaultdict(Fraction)
        for (n, r), mass in active.items():
            if not continues(m, n, r, price):
                stopped[n, r] += mass
                continue
            p = probability(m, n, r)
            if p:
                nxt[n + 1, r + 1] += mass * p
            if p < 1:
                nxt[n + 1, r] += mass * (1 - p)
        # States that cross the threshold at this time must be retained as
        # terminal states rather than re-entered on the next loop.
        active = {}
        for state, mass in nxt.items():
            n, r = state
            if continues(m, n, r, price):
                active[state] = mass
            else:
                stopped[state] += mass
    assert sum(stopped.values(), Fraction()) == 1
    expected_draws = sum(Fraction(n) * mass for (n, _), mass in stopped.items())
    expected_support = sum(Fraction(r) * mass for (_, r), mass in stopped.items())
    return {
        "horizon": max((n for n, _ in stopped), default=0),
        "expected_draws": expected_draws,
        "expected_support": expected_support,
        "value": expected_support - price * expected_draws,
        "survival": survival,
    }


def bellman_value(m: int, price: Fraction, h: int) -> Fraction:
    if h == 0:
        return Fraction()
    values: dict[tuple[int, int], Fraction] = {}
    boundary = h + 1
    for r in range(1, min(m, boundary) + 1):
        values[boundary, r] = Fraction()
    for n in range(boundary - 1, -1, -1):
        r_values = [0] if n == 0 else range(1, min(m, n) + 1)
        for r in r_values:
            p = probability(m, n, r)
            continuation = -price
            if p:
                continuation += p * (1 + values[n + 1, r + 1])
            if p < 1:
                continuation += (1 - p) * values[n + 1, r]
            values[n, r] = max(Fraction(), continuation)
    return values[0, 0]


def f(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def regression() -> dict[str, int]:
    cases = 0
    row_checks = 0
    survival_checks = 0
    moment_checks = 0
    value_checks = 0
    sharp_horizon_checks = 0
    for m in range(2, 61):
        prices = {
            Fraction(1, 4),
            Fraction(2, 5),
            Fraction(3, 5),
            Fraction(4, 5),
            Fraction(1),
            Fraction(3, 2),
        }
        for n in {1, max(1, m // 3), max(1, 2 * m // 3), m}:
            prices.add(Fraction(m - 1, m + n))
        for price in sorted(prices):
            closed = closed_policy(m, price)
            forward = forward_audit(m, price)
            assert closed["horizon"] == forward["horizon"]
            assert closed["expected_draws"] == forward["expected_draws"]
            assert closed["expected_support"] == forward["expected_support"]
            assert closed["value"] == forward["value"]
            assert closed["value"] == bellman_value(m, price, closed["horizon"])
            for n, tail in enumerate(closed["survival"]):
                direct_tail = sum(
                    mass
                    for r, mass in row(m, n).items()
                    if continues(m, n, r, price)
                )
                assert tail == direct_tail
                survival_checks += 1
            row_checks += closed["row_terms"]
            moment_checks += 2
            value_checks += 1
            if price < 1:
                assert closed["horizon"] >= 1
                sharp_horizon_checks += 1
            else:
                assert closed["horizon"] == 0
            cases += 1
    return {
        "cases": cases,
        "row_terms": row_checks,
        "survival_checks": survival_checks,
        "moment_checks": moment_checks,
        "value_checks": value_checks,
        "sharp_horizon_checks": sharp_horizon_checks,
    }


def sealed() -> list[dict[str, object]]:
    cases = (
        ("A", 114, Fraction(1, 3), 111),
        ("B", 118, Fraction(3, 5), 38),
        ("C", 122, Fraction(6, 5), 0),
        ("D", 126, Fraction(31, 40), 17),
    )
    out = []
    for name, q, price, expected_horizon in cases:
        m = q // 2
        closed = closed_policy(m, price)
        forward = forward_audit(m, price)
        assert closed["horizon"] == expected_horizon
        assert forward["horizon"] == expected_horizon
        assert closed["value"] == forward["value"]
        assert closed["value"] == bellman_value(m, price, expected_horizon)
        record = {
            "case": name,
            "q": q,
            "price": f(price),
            "horizon": expected_horizon,
            "expected_draws": f(closed["expected_draws"]),
            "expected_terminal_support": f(closed["expected_support"]),
            "optimal_value": f(closed["value"]),
            "row_terms": closed["row_terms"],
        }
        if name == "D":
            assert probability(m, 17, 1) == price
            record["boundary_state"] = [17, 1]
            record["boundary_probability"] = f(price)
        out.append(record)
    return out


def main() -> None:
    payload = {
        "schema_version": 1,
        "status": "passed",
        "protocol_commit": PROTOCOL_COMMIT,
        "theorem": "hypergeometric collapse of adaptive support stopping",
        "regression": regression(),
        "sealed_cases": sealed(),
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
