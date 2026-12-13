from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def f(text: str) -> Fraction:
    numerator, denominator = text.split("/")
    return Fraction(int(numerator), int(denominator))


def forward(m: int, price: Fraction) -> dict[str, object]:
    active = {(0, 0): Fraction(1)}
    mean_draws = Fraction(0)
    mean_support = Fraction(0)
    survival = []
    max_draws = 0
    visited = 0
    for n in range(m):
        next_active: dict[tuple[int, int], Fraction] = {}
        active_mass = Fraction(0)
        for (_, r), mass in active.items():
            if mass == 0:
                continue
            p = Fraction(m - r, m + n)
            if p <= price:
                continue
            visited += 1
            active_mass += mass
            mean_support += mass * p
            max_draws = n + 1
            grow = mass * p
            stay = mass * (1 - p)
            if grow:
                target = (n + 1, r + 1)
                next_active[target] = next_active.get(target, Fraction(0)) + grow
            if stay:
                target = (n + 1, r)
                next_active[target] = next_active.get(target, Fraction(0)) + stay
        survival.append(active_mass)
        mean_draws += active_mass
        active = next_active
    return {
        "mean_draws": mean_draws, "mean_support": mean_support,
        "value": mean_support - price * mean_draws,
        "survival": survival[:max_draws], "max_draws": max_draws,
        "visited": visited,
    }


def bellman(m: int, price: Fraction) -> tuple[Fraction, int, int]:
    states = 0
    action_checks = 0

    @lru_cache(None)
    def value(n: int, r: int) -> Fraction:
        nonlocal states, action_checks
        states += 1
        if n == m:
            return Fraction(0)
        p = Fraction(m - r, m + n)
        take = -price + p * (1 + value(n + 1, r + 1)) + (1 - p) * value(n + 1, r)
        predicted_continue = p > price
        actual_continue = take > 0
        actual_tie = take == 0
        assert actual_continue == predicted_continue
        assert actual_tie == (p == price)
        action_checks += 1
        return max(Fraction(0), take)

    start = value(0, 0)
    return start, states, action_checks


def main() -> None:
    source_path = Path("results/qary_height_two_adaptive_fixed_q_cap/results.json")
    source = json.loads(source_path.read_text())
    sealed_audit = []
    total_states = total_actions = total_forward = 0
    digest = hashlib.sha256()
    for case in source["sealed"]:
        m = case["m"]
        price = f(case["price"])
        run = forward(m, price)
        capped = case["fixed_q"]
        assert run["max_draws"] == capped["horizon"]
        assert run["mean_draws"] == f(capped["expected_draws"])
        assert run["mean_support"] == f(capped["expected_support"])
        assert run["value"] == f(capped["value"])
        assert [f(x) for x in capped["survival"]] == run["survival"]
        bvalue, states, actions = bellman(m, price)
        assert bvalue == run["value"]
        total_states += states
        total_actions += actions
        total_forward += run["visited"]
        sealed_audit.append({
            "case": case["case"], "q": case["q"], "price": case["price"],
            "max_draws": run["max_draws"], "value": capped["value"],
            "forward_states": run["visited"], "bellman_states": states,
            "action_checks": actions,
        })
    exhaustive_settings = 0
    for m in range(2, 71):
        prices = [Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5),
                  Fraction(1, 2), Fraction(3, 5), Fraction(3, 4), Fraction(4, 5),
                  Fraction(1), Fraction(6, 5), Fraction(3, 2)]
        for price in prices:
            exhaustive_settings += 1
            run = forward(m, price)
            bvalue, states, actions = bellman(m, price)
            assert bvalue == run["value"]
            total_states += states
            total_actions += actions
            total_forward += run["visited"]
            digest.update(f"{m}|{price}|{run['max_draws']}|{run['value']}\n".encode())
    audit = {
        "schema": "theorica.qary_height_two_adaptive_fixed_q_cap.audit.v1",
        "method": (
            "independent forward state-mass propagation plus finite-cap "
            "Bellman recursion"
        ),
        "sealed": sealed_audit,
        "exhaustive_settings": exhaustive_settings,
        "forward_active_states": total_forward,
        "bellman_states": total_states,
        "action_checks": total_actions,
        "audit_grid_digest_sha256": digest.hexdigest(),
        "status": "pass",
    }
    path = Path("results/qary_height_two_adaptive_fixed_q_cap/audit.json")
    path.write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
    keys = [
        "exhaustive_settings",
        "forward_active_states",
        "bellman_states",
        "action_checks",
        "status",
    ]
    print(json.dumps({key: audit[key] for key in keys}, sort_keys=True))


if __name__ == "__main__":
    main()
