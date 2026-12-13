from __future__ import annotations

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


SEALED = (
    ("A", 83, Fraction(1, 110)),
    ("B", 89, Fraction(2, 177)),
    ("C", 97, Fraction(1, 193)),
    ("D", 101, Fraction(1, 200)),
    ("E", 3, Fraction(3, 10)),
    ("F", 4, Fraction(2, 7)),
)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def thresholds(m: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    lower = Fraction(1, 2 * m - 1)
    next_state = Fraction(2, 2 * m - 1)
    fixed_marginal = Fraction(m, 2 * (2 * m - 1))
    return lower, min(next_state, fixed_marginal), next_state, fixed_marginal


def fixed_value(m: int, n: int, eta: Fraction) -> Fraction:
    if n == 0:
        return Fraction(0)
    return Fraction(m * n, m + n - 1) - eta * n


def best_fixed(m: int, eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [fixed_value(m, n, eta) for n in range(m + 1)]
    optimum = max(values)
    return optimum, [n for n, value in enumerate(values) if value == optimum]


def support_row(m: int, n: int) -> dict[int, Fraction]:
    if n == 0:
        return {0: Fraction(1)}
    denominator = math.comb(m + n - 1, n)
    return {
        r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), denominator)
        for r in range(1, min(m, n) + 1)
    }


def adaptive_forward(m: int, eta: Fraction) -> tuple[Fraction, int, int]:
    masses = {0: Fraction(1)}
    value = Fraction(0)
    state_checks = 0
    action_checks = 0
    for n in range(m):
        following: dict[int, Fraction] = {}
        for r, mass in masses.items():
            if mass == 0:
                continue
            state_checks += 1
            discovery = Fraction(m - r, m + n)
            action_checks += 1
            if discovery <= eta:
                continue
            value += mass * (discovery - eta)
            following[r + 1] = following.get(r + 1, Fraction(0)) + mass * discovery
            following[r] = following.get(r, Fraction(0)) + mass * (1 - discovery)
        masses = following
    return value, state_checks, action_checks


def predicted_gap(m: int, eta: Fraction) -> Fraction:
    lower, ceiling, _, _ = thresholds(m)
    assert lower <= eta <= ceiling
    probability = Fraction(m, math.comb(2 * m - 2, m - 1))
    return probability * (eta - lower)


def check_setting(m: int, eta: Fraction) -> tuple[dict[str, object], int, int, int]:
    lower, ceiling, next_state, fixed_marginal = thresholds(m)
    assert lower <= eta <= ceiling
    adaptive, states, actions = adaptive_forward(m, eta)
    fixed, budgets = best_fixed(m, eta)
    gap = adaptive - fixed
    prediction = predicted_gap(m, eta)
    row_probability = support_row(m, m - 1)[m - 1]
    expected_probability = Fraction(m, math.comb(2 * m - 2, m - 1))
    assert row_probability == expected_probability
    assert gap == prediction
    assert m in budgets
    assert all(budget in {m - 1, m} for budget in budgets)
    return (
        {
            "m": m,
            "q": 2 * m,
            "eta": fs(eta),
            "lower": fs(lower),
            "ceiling": fs(ceiling),
            "next_state_threshold": fs(next_state),
            "fixed_marginal": fs(fixed_marginal),
            "all_distinct_probability": fs(row_probability),
            "adaptive_value": fs(adaptive),
            "best_fixed_value": fs(fixed),
            "best_fixed_budgets": budgets,
            "gap": fs(gap),
            "predicted_gap": fs(prediction),
        },
        states,
        actions,
        m + 1,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    grid: list[dict[str, object]] = []
    total_states = 0
    total_actions = 0
    total_fixed = 0
    for m in range(3, 121):
        lower, ceiling, _, _ = thresholds(m)
        prices = sorted(
            {
                lower,
                lower + (ceiling - lower) / 4,
                lower + (ceiling - lower) / 2,
                lower + 3 * (ceiling - lower) / 4,
                ceiling,
            }
        )
        for eta in prices:
            checked, states, actions, fixed = check_setting(m, eta)
            grid.append(checked)
            total_states += states
            total_actions += actions
            total_fixed += fixed

    sealed = []
    for case, m, eta in SEALED:
        checked, states, actions, fixed = check_setting(m, eta)
        checked = {"case": case, **checked}
        sealed.append(checked)
        total_states += states
        total_actions += actions
        total_fixed += fixed

    grid_bytes = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    result = {
        "schema": "theorica.qary-height-two-adaptivity-onset-gap/1",
        "status": "passed",
        "scope": {"min_m": 3, "max_m": 120, "settings": len(grid)},
        "theorem": {
            "lower": "1/(2m-1)",
            "ceiling": "min(2/(2m-1),m/(2(2m-1)))",
            "gap": "m/binom(2m-2,m-1)*(eta-1/(2m-1))",
        },
        "checks": {
            "forward_states": total_states,
            "action_comparisons": total_actions,
            "fixed_budget_values": total_fixed,
            "support_rows": len(grid) + len(sealed),
        },
        "small_m_boundaries": {
            "m3_ceiling_source": "fixed_marginal",
            "m4_ceiling_source": "coincident",
            "m_ge_5_ceiling_source": "next_state_threshold",
        },
        "sealed": sealed,
        "grid_sha256": hashlib.sha256(grid_bytes).hexdigest(),
        "grid": grid,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "grid"}, sort_keys=True))


if __name__ == "__main__":
    main()
