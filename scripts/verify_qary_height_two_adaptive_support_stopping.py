from __future__ import annotations

import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_adaptive_support_stopping/results.json")


def reachable(m: int, n: int, r: int) -> bool:
    return (n == 0 and r == 0) or (n >= 1 and 1 <= r <= min(m, n))


def discovery_probability(m: int, n: int, r: int) -> Fraction:
    if not reachable(m, n, r):
        raise ValueError((m, n, r))
    return Fraction(m - r, m + n)


def threshold_actions(m: int, n: int, r: int, eta: Fraction) -> tuple[str, ...]:
    p = discovery_probability(m, n, r)
    if p > eta:
        return ("continue",)
    if p < eta:
        return ("stop",)
    return ("continue", "stop")


def stopping_boundary(m: int, eta: Fraction) -> int:
    if eta <= 0:
        raise ValueError("positive price required")
    # For n >= this bound, p <= m/(m+n) < eta.
    return max(1, math.floor(Fraction(m, eta) - m) + 2)


def forward_policy(m: int, eta: Fraction) -> dict[str, object]:
    if eta <= 0:
        raise ValueError("positive price required")
    active = {(0, 0): Fraction(1)}
    stopped: dict[tuple[int, int], Fraction] = defaultdict(Fraction)
    action_checks = 0
    while active:
        nxt: dict[tuple[int, int], Fraction] = defaultdict(Fraction)
        for (n, r), mass in active.items():
            actions = threshold_actions(m, n, r, eta)
            action_checks += 1
            # Conservative canonical policy stops on an exact tie.
            if "stop" in actions:
                stopped[(n, r)] += mass
                continue
            p = discovery_probability(m, n, r)
            if p:
                nxt[(n + 1, r + 1)] += mass * p
            if p < 1:
                nxt[(n + 1, r)] += mass * (1 - p)
        active = dict(nxt)
    assert sum(stopped.values(), Fraction()) == 1
    expected_draws = sum(Fraction(n) * mass for (n, _), mass in stopped.items())
    expected_support = sum(Fraction(r) * mass for (_, r), mass in stopped.items())
    value = expected_support - eta * expected_draws
    return {
        "expected_draws": expected_draws,
        "expected_support": expected_support,
        "value": value,
        "terminal_states": len(stopped),
        "action_checks": action_checks,
        "max_draws": max(n for n, _ in stopped),
    }


def fixed_mean(m: int, n: int) -> Fraction:
    return Fraction() if n == 0 else Fraction(m * n, m + n - 1)


def best_fixed(m: int, eta: Fraction) -> dict[str, object]:
    values = [fixed_mean(m, n) - eta * n for n in range(m + 1)]
    best = max(values)
    return {
        "value": best,
        "budgets": tuple(n for n, value in enumerate(values) if value == best),
    }


def bellman_table(m: int, eta: Fraction) -> dict[tuple[int, int], tuple[Fraction, tuple[str, ...]]]:
    if eta <= 0:
        raise ValueError("positive price required")
    horizon = stopping_boundary(m, eta)
    values: dict[tuple[int, int], tuple[Fraction, tuple[str, ...]]] = {}
    for r in range(0, m + 1):
        if reachable(m, horizon, r):
            values[(horizon, r)] = (Fraction(), ("stop",))
    for n in range(horizon - 1, -1, -1):
        for r in range(0, min(m, n) + 1):
            if not reachable(m, n, r):
                continue
            p = discovery_probability(m, n, r)
            grow = values[(n + 1, r + 1)][0] if p else Fraction()
            stay = values[(n + 1, r)][0] if p < 1 else Fraction()
            continuation = -eta
            if p:
                continuation += p * (1 + grow)
            if p < 1:
                continuation += (1 - p) * stay
            best = max(Fraction(), continuation)
            actions = []
            if continuation == best:
                actions.append("continue")
            if best == 0:
                actions.append("stop")
            values[(n, r)] = (best, tuple(actions))
    return values


def frac(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def audit_grid() -> dict[str, int]:
    state_checks = 0
    value_checks = 0
    adaptive_dominance_checks = 0
    exact_tie_states = 0
    strict_gain_cases = 0
    zero_price_checks = 0
    for m in range(2, 61):
        for n in range(0, 2 * m + 1):
            for r in range(0, min(m, n) + 1):
                if not reachable(m, n, r):
                    continue
                p = discovery_probability(m, n, r)
                assert (p > 0) == (r < m)
                zero_price_checks += 1
        prices = {Fraction(1, 4), Fraction(2, 5), Fraction(1), Fraction(3, 2)}
        sample_states = {(0, 0)}
        for n in {1, max(1, m // 2), m, 2 * m}:
            for r in {1, min(m, n), max(1, min(m, n) // 2)}:
                if reachable(m, n, r):
                    sample_states.add((n, r))
                    price = discovery_probability(m, n, r)
                    if price > 0:
                        prices.add(price)
        for eta in sorted(prices):
            table = bellman_table(m, eta)
            for (n, r), (value, actions) in table.items():
                expected_actions = threshold_actions(m, n, r, eta)
                assert actions == expected_actions, (m, eta, n, r, value, actions, expected_actions)
                state_checks += 1
                if len(actions) == 2:
                    exact_tie_states += 1
            forward = forward_policy(m, eta)
            assert forward["value"] == table[(0, 0)][0]
            value_checks += 1
            fixed = best_fixed(m, eta)
            assert forward["value"] >= fixed["value"]
            adaptive_dominance_checks += 1
            if forward["value"] > fixed["value"]:
                strict_gain_cases += 1
    return {
        "state_checks": state_checks,
        "value_checks": value_checks,
        "adaptive_dominance_checks": adaptive_dominance_checks,
        "exact_tie_states": exact_tie_states,
        "strict_gain_cases": strict_gain_cases,
        "zero_price_checks": zero_price_checks,
    }


def sealed() -> list[dict[str, object]]:
    cases = [
        ("A", 98, Fraction(1, 4), [((0, 0), ("continue",)), ((40, 30), ("stop",))]),
        ("B", 102, Fraction(3, 2), [((0, 0), ("stop",))]),
        ("C", 106, Fraction(2, 5), [((20, 10), ("continue",)), ((40, 20), ("stop",))]),
        ("D", 110, Fraction(12, 17), [((13, 7), ("continue", "stop"))]),
    ]
    rows = []
    for name, q, eta, expected in cases:
        m = q // 2
        observed = []
        table = bellman_table(m, eta)
        for (n, r), actions in expected:
            got = threshold_actions(m, n, r, eta)
            assert got == actions
            assert table[(n, r)][1] == actions
            observed.append({
                "state": [n, r],
                "discovery_probability": frac(discovery_probability(m, n, r)),
                "optimal_actions": list(actions),
                "bellman_value": frac(table[(n, r)][0]),
            })
        forward = forward_policy(m, eta)
        fixed = best_fixed(m, eta)
        assert forward["value"] >= fixed["value"]
        rows.append({
            "case": name,
            "q": q,
            "price": frac(eta),
            "state_checks": observed,
            "start_value": frac(forward["value"]),
            "expected_draws": frac(forward["expected_draws"]),
            "expected_final_support": frac(forward["expected_support"]),
            "terminal_states": forward["terminal_states"],
            "max_draws": forward["max_draws"],
            "best_fixed_value": frac(fixed["value"]),
            "best_fixed_budgets": list(fixed["budgets"]),
            "adaptive_gain": frac(forward["value"] - fixed["value"]),
        })
    return rows


if __name__ == "__main__":
    payload = {
        "schema_version": 1,
        "status": "passed",
        "protocol_commit": "5b6042b37cd242a90675744351fc7158c08ec0a7",
        "theorem": "exact adaptive support-discovery stopping threshold",
        "audit": audit_grid(),
        "sealed_cases": sealed(),
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))
