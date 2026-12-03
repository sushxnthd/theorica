from __future__ import annotations

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


SEALED = (
    ("A", 127, Fraction(505, 63756)),
    ("B", 131, Fraction(1043, 135720)),
    ("C", 137, Fraction(2, 273)),
    ("D", 139, Fraction(1, 138)),
    ("E", 5, Fraction(17, 72)),
    ("F", 6, Fraction(31, 165)),
)


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def thresholds(m: int) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction]:
    lower = Fraction(1, 2 * m - 1)
    second = Fraction(2, 2 * m - 1)
    third = Fraction(1, m - 1)
    same_level_third = Fraction(3, 2 * m - 1)
    fixed_marginal = Fraction(m, 2 * (2 * m - 1))
    return lower, second, third, same_level_third, fixed_marginal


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


def full_state_signatures(m: int, eta: Fraction) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    negative: list[tuple[int, int]] = []
    tied: list[tuple[int, int]] = []
    for n in range(m):
        for r, mass in support_row(m, n).items():
            if not mass:
                continue
            discovery = Fraction(m - r, m + n)
            if discovery < eta:
                negative.append((n, r))
            elif discovery == eta:
                tied.append((n, r))
    return negative, tied


def adaptive_forward(m: int, eta: Fraction) -> tuple[Fraction, int, int]:
    masses = {0: Fraction(1)}
    value = Fraction(0)
    states = 0
    actions = 0
    for n in range(m):
        following: dict[int, Fraction] = {}
        for r, mass in masses.items():
            if not mass:
                continue
            states += 1
            discovery = Fraction(m - r, m + n)
            actions += 1
            if discovery <= eta:
                continue
            value += mass * (discovery - eta)
            following[r + 1] = following.get(r + 1, Fraction(0)) + mass * discovery
            following[r] = following.get(r, Fraction(0)) + mass * (1 - discovery)
        masses = following
    return value, states, actions


def predicted_gap(m: int, eta: Fraction) -> Fraction:
    lower, second, third, _, _ = thresholds(m)
    require(second <= eta <= third, "price outside second chamber")
    denominator = math.comb(2 * m - 2, m - 1)
    first_mass = Fraction(m, denominator)
    second_mass = Fraction(m * (m - 1) * (m - 2), 2 * denominator)
    return first_mass * (eta - lower) + second_mass * (eta - second)


def check_setting(m: int, eta: Fraction) -> tuple[dict[str, object], int, int, int]:
    require(m >= 5, "scope requires m>=5")
    lower, second, third, same_level_third, fixed_marginal = thresholds(m)
    require(second <= eta <= third, "price outside chamber")
    require(second < third < same_level_third, "state thresholds out of order")
    require(third < fixed_marginal, "fixed marginal binds too early")

    adaptive, states, actions = adaptive_forward(m, eta)
    fixed, budgets = best_fixed(m, eta)
    gap = adaptive - fixed
    prediction = predicted_gap(m, eta)

    row = support_row(m, m - 1)
    denominator = math.comb(2 * m - 2, m - 1)
    first_mass = row[m - 1]
    second_mass = row[m - 2]
    require(first_mass == Fraction(m, denominator), "first state mass mismatch")
    require(
        second_mass == Fraction(m * (m - 1) * (m - 2), 2 * denominator),
        "second state mass mismatch",
    )
    require(gap == prediction, "gap formula mismatch")
    require(budgets == [m], "best fixed budget changed")

    negative, tied = full_state_signatures(m, eta)
    expected_negative = [(m - 1, m - 1)]
    if eta > second:
        expected_negative = [(m - 1, m - 2), (m - 1, m - 1)]
    expected_tied: list[tuple[int, int]] = []
    if eta == second:
        expected_tied.append((m - 1, m - 2))
    if eta == third:
        expected_tied.append((m - 2, m - 2))
    require(negative == expected_negative, "negative-state signature mismatch")
    require(tied == expected_tied, "tie-state signature mismatch")

    return (
        {
            "m": m,
            "q": 2 * m,
            "eta": fs(eta),
            "lower": fs(lower),
            "second_threshold": fs(second),
            "ceiling": fs(third),
            "same_level_third": fs(same_level_third),
            "fixed_marginal": fs(fixed_marginal),
            "first_state_mass": fs(first_mass),
            "second_state_mass": fs(second_mass),
            "negative_states": [list(state) for state in negative],
            "tied_states": [list(state) for state in tied],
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
    totals = {"forward_states": 0, "action_comparisons": 0, "fixed_budget_values": 0}
    for m in range(5, 141):
        _, second, third, _, _ = thresholds(m)
        prices = [
            second,
            second + (third - second) / 4,
            second + (third - second) / 2,
            second + 3 * (third - second) / 4,
            third,
        ]
        for eta in prices:
            entry, states, actions, fixed = check_setting(m, eta)
            grid.append(entry)
            totals["forward_states"] += states
            totals["action_comparisons"] += actions
            totals["fixed_budget_values"] += fixed

    sealed = []
    for case, m, eta in SEALED:
        entry, states, actions, fixed = check_setting(m, eta)
        sealed.append({"case": case, **entry})
        totals["forward_states"] += states
        totals["action_comparisons"] += actions
        totals["fixed_budget_values"] += fixed

    grid_bytes = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    result = {
        "schema": "theorica.qary-height-two-adaptivity-second-chamber/1",
        "status": "passed",
        "scope": {"min_m": 5, "max_m": 140, "settings": len(grid)},
        "theorem": {
            "interval": "2/(2m-1) <= eta <= 1/(m-1)",
            "gap": (
                "m/binom(2m-2,m-1)*(eta-1/(2m-1)) + "
                "m(m-1)(m-2)/(2binom(2m-2,m-1))*(eta-2/(2m-1))"
            ),
            "best_fixed_budget": "m",
        },
        "checks": {**totals, "support_rows": len(grid) + len(sealed)},
        "sealed": sealed,
        "grid_sha256": hashlib.sha256(grid_bytes).hexdigest(),
        "grid": grid,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "grid"}, sort_keys=True))


if __name__ == "__main__":
    main()
