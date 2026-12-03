from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def f(text: str) -> Fraction:
    a, b = text.split("/")
    return Fraction(int(a), int(b))


def boundaries(m: int) -> tuple[Fraction, Fraction]:
    return Fraction(1, 2 * m - 1), Fraction(m - 1, 2 * m)


def audit_prices(m: int) -> list[Fraction]:
    low, high = boundaries(m)
    return sorted({
        low / 2, low, (low + high) / 2, high, (high + 1) / 2,
        Fraction(1, 4), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5),
        Fraction(4, 5), Fraction(1), Fraction(6, 5),
    })


def forward(m: int, price: Fraction) -> dict[str, object]:
    active = {(0, 0): Fraction(1)}
    draws = support = Fraction(0)
    survival: list[Fraction] = []
    visited = 0
    max_draws = 0
    for n in range(m):
        next_active: dict[tuple[int, int], Fraction] = {}
        active_mass = Fraction(0)
        for (_, r), mass in active.items():
            p = Fraction(m - r, m + n)
            if p <= price:
                continue
            visited += 1
            active_mass += mass
            support += mass * p
            max_draws = n + 1
            grow = mass * p
            stay = mass - grow
            if grow:
                next_active[(n + 1, r + 1)] = next_active.get((n + 1, r + 1), Fraction(0)) + grow
            if stay:
                next_active[(n + 1, r)] = next_active.get((n + 1, r), Fraction(0)) + stay
        survival.append(active_mass)
        draws += active_mass
        active = next_active
    return {
        "value": support - price * draws,
        "draws": draws,
        "support": support,
        "survival": survival[:max_draws],
        "max_draws": max_draws,
        "visited": visited,
    }


def bellman(m: int, price: Fraction) -> tuple[Fraction, int, int]:
    states = actions = 0

    @lru_cache(None)
    def value(n: int, r: int) -> Fraction:
        nonlocal states, actions
        states += 1
        if n == m:
            return Fraction(0)
        p = Fraction(m - r, m + n)
        take = -price + p * (1 + value(n + 1, r + 1)) + (1 - p) * value(n + 1, r)
        assert (take > 0) == (p > price)
        assert (take == 0) == (p == price)
        actions += 1
        return max(Fraction(0), take)

    return value(0, 0), states, actions


def fixed_values(m: int, price: Fraction) -> list[Fraction]:
    return [
        Fraction(0) if n == 0 else Fraction(m * n, m + n - 1) - price * n
        for n in range(m + 1)
    ]


def main() -> None:
    source = json.loads(Path("results.json").read_text())
    sealed = []
    total_forward = total_states = total_actions = 0
    for case in source["sealed"]:
        m = case["m"]
        price = f(case["price"])
        run = forward(m, price)
        value, states, actions = bellman(m, price)
        fixed_q = case["fixed_q"]
        assert value == run["value"] == f(fixed_q["value"])
        assert run["draws"] == f(fixed_q["expected_draws"])
        assert run["support"] == f(fixed_q["expected_support"])
        assert run["max_draws"] == fixed_q["horizon"]
        assert run["survival"] == [f(x) for x in fixed_q["survival"]]
        total_forward += run["visited"]
        total_states += states
        total_actions += actions
        sealed.append({
            "case": case["case"], "q": case["q"], "price": case["price"],
            "phase": case["phase"], "value": fixed_q["value"],
            "forward_states": run["visited"], "bellman_states": states,
            "action_checks": actions,
        })

    digest = hashlib.sha256()
    settings = 0
    for m in range(2, 81):
        low, high = boundaries(m)
        for price in audit_prices(m):
            run = forward(m, price)
            value, states, actions = bellman(m, price)
            assert value == run["value"]
            fixed = fixed_values(m, price)
            if m == 2:
                assert value == max(fixed)
            elif price <= low:
                assert value == fixed[m] == max(fixed)
            if m >= 3 and low < price < high:
                assert all(value > x for x in fixed)
            if price < high:
                assert Fraction(m - 1, 2 * m) - price > 0
            else:
                a, b = price.numerator, price.denominator
                horizon = 0 if price >= 1 else max(1, -(-(b * (m - 1) - a * m) // a))
                assert horizon <= m
            settings += 1
            total_forward += run["visited"]
            total_states += states
            total_actions += actions
            digest.update(f"{m}|{price}|{run['max_draws']}|{run['value']}\n".encode())

    audit = {
        "schema": "theorica.qary_height_two_fixed_q_price_phase.audit.v1",
        "method": "zero-primary-import forward state masses plus finite Bellman recursion",
        "sealed": sealed,
        "exhaustive_settings": settings,
        "forward_active_states": total_forward,
        "bellman_states": total_states,
        "action_checks": total_actions,
        "audit_grid_digest_sha256": digest.hexdigest(),
        "status": "pass",
    }
    Path("audit.json").write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: audit[k] for k in ["exhaustive_settings", "forward_active_states", "bellman_states", "action_checks", "status"]}, sort_keys=True))


if __name__ == "__main__":
    main()
