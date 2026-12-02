#!/usr/bin/env python3
"""Zero-production-import audit of adaptive stopping row-tail formulas."""
from __future__ import annotations

import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_adaptive_stopping_hypergeometric/audit.json")


def keep(m: int, n: int, r: int, cost: Fraction) -> bool:
    return cost.denominator * (m - r) > cost.numerator * (m + n)


def forward(m: int, cost: Fraction):
    dead = defaultdict(Fraction)
    if keep(m, 0, 0, cost):
        live = {(0, 0): Fraction(1)}
    else:
        live = {}
        dead[0, 0] = Fraction(1)
    attempted = Fraction()
    discovered = Fraction()
    transitions = 0
    while live:
        nxt = defaultdict(Fraction)
        for (n, r), weight in live.items():
            assert keep(m, n, r, cost)
            chance = Fraction(m - r, m + n)
            attempted += weight
            discovered += weight * chance
            transitions += 1
            if chance:
                nxt[n + 1, r + 1] += weight * chance
            if chance < 1:
                nxt[n + 1, r] += weight * (1 - chance)
        live = {}
        for state, weight in nxt.items():
            n, r = state
            if keep(m, n, r, cost):
                live[state] = weight
            else:
                dead[state] += weight
    assert sum(dead.values(), Fraction()) == 1
    mean_n = sum(Fraction(n) * w for (n, _), w in dead.items())
    mean_r = sum(Fraction(r) * w for (_, r), w in dead.items())
    assert attempted == mean_n
    assert discovered == mean_r
    return {
        "max_draws": max((n for n, _ in dead), default=0),
        "mean_draws": mean_n,
        "mean_support": mean_r,
        "value": mean_r - cost * mean_n,
        "transitions": transitions,
    }


def predicted_horizon(m: int, cost: Fraction) -> int:
    if cost >= 1:
        return 0
    top = cost.denominator * (m - 1) - cost.numerator * m
    return max(1, math.ceil(Fraction(top, cost.numerator)))


def bellman(m: int, cost: Fraction, horizon: int) -> Fraction:
    if horizon == 0:
        return Fraction(), 1
    end = horizon + 1
    values = {(end, r): Fraction() for r in range(1, min(m, end) + 1)}
    states = 0
    for n in range(end - 1, -1, -1):
        supports = [0] if n == 0 else range(1, min(m, n) + 1)
        for r in supports:
            chance = Fraction(m - r, m + n)
            option = -cost
            if chance:
                option += chance * (1 + values[n + 1, r + 1])
            if chance < 1:
                option += (1 - chance) * values[n + 1, r]
            values[n, r] = max(Fraction(), option)
            states += 1
    return values[0, 0], states


def pair(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def main() -> None:
    cases = 0
    forward_transitions = 0
    bellman_states = 0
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
        for cost in prices:
            result = forward(m, cost)
            expected_h = predicted_horizon(m, cost)
            assert result["max_draws"] == expected_h
            value, states = bellman(m, cost, expected_h)
            assert value == result["value"]
            cases += 1
            forward_transitions += result["transitions"]
            bellman_states += states

    sealed_specs = (
        ("A", 114, Fraction(1, 3), 111),
        ("B", 118, Fraction(3, 5), 38),
        ("C", 122, Fraction(6, 5), 0),
        ("D", 126, Fraction(31, 40), 17),
    )
    sealed = []
    for name, q, cost, h in sealed_specs:
        result = forward(q // 2, cost)
        assert result["max_draws"] == h
        value, _ = bellman(q // 2, cost, h)
        assert value == result["value"]
        sealed.append(
            {
                "case": name,
                "q": q,
                "price": pair(cost),
                "horizon": h,
                "expected_draws": pair(result["mean_draws"]),
                "expected_terminal_support": pair(result["mean_support"]),
                "optimal_value": pair(result["value"]),
            }
        )

    payload = {
        "schema_version": 1,
        "status": "passed",
        "method": "zero-production-import forward mass propagation plus backward Bellman recursion",
        "production_imports": 0,
        "cases": cases,
        "forward_transition_states": forward_transitions,
        "bellman_states": bellman_states,
        "sealed_cases": sealed,
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
