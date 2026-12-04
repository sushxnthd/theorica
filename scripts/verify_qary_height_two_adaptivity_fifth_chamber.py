from __future__ import annotations

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def parse_fraction(value: object) -> Fraction:
    numerator, denominator_value = str(value).split("/")
    return Fraction(int(numerator), int(denominator_value))


def denominator(m: int) -> int:
    return math.comb(2 * m - 2, m - 1)


def thresholds(m: int) -> tuple[Fraction, ...]:
    return (
        Fraction(1, 2 * m - 1),
        Fraction(2, 2 * m - 1),
        Fraction(1, m - 1),
        Fraction(3, 2 * m - 1),
        Fraction(3, 2 * m - 2),
        Fraction(3, 2 * m - 3),
        Fraction(4, 2 * m - 1),
        Fraction(m, 2 * (2 * m - 1)),
    )


def sealed_cases() -> tuple[tuple[str, int, Fraction], ...]:
    rows: list[tuple[str, int, Fraction]] = []
    for case, m, numerator in (("A", 173, 1), ("B", 179, 2)):
        *_, lower, upper, _, _ = thresholds(m)
        rows.append((case, m, lower + numerator * (upper - lower) / 3))
    for case, m in (("C", 181), ("D", 191), ("E", 8)):
        *_, lower, upper, _, _ = thresholds(m)
        rows.append((case, m, lower if case == "C" else upper))
    *_, lower, upper, _, _ = thresholds(9)
    rows.append(("F", 9, lower + (upper - lower) / 2))
    return tuple(rows)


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
    row_denominator = math.comb(m + n - 1, n)
    return {
        r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), row_denominator)
        for r in range(1, min(m, n) + 1)
    }


def full_state_signatures(
    m: int, eta: Fraction
) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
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


def hinge_masses(m: int) -> tuple[Fraction, ...]:
    common = denominator(m)
    return (
        Fraction(m, common),
        Fraction(m * (m - 1) * (m - 2), 2 * common),
        Fraction(m * (m - 1), common),
        Fraction(m * (m - 1) * (m - 2) ** 2 * (m - 3), 12 * common),
        Fraction(m * (m - 1) * (m - 2) * (m - 3), 3 * common),
    )


def predicted_gap(m: int, eta: Fraction) -> Fraction:
    lower, second, third, fourth, fifth, ceiling, _, _ = thresholds(m)
    require(fifth <= eta <= ceiling, "price outside fifth chamber")
    masses = hinge_masses(m)
    return sum(
        mass * (eta - threshold)
        for mass, threshold in zip(
            masses, (lower, second, third, fourth, fifth), strict=True
        )
    )


def check_setting(m: int, eta: Fraction) -> tuple[dict[str, object], int, int, int]:
    require(m >= 8, "scope requires m>=8")
    lower, second, third, fourth, fifth, ceiling, next_final, fixed_ceiling = (
        thresholds(m)
    )
    require(fifth <= eta <= ceiling, "price outside chamber")
    require(
        fourth < fifth < ceiling < next_final <= fixed_ceiling,
        "endpoint order mismatch",
    )
    require((next_final == fixed_ceiling) == (m == 8), "endpoint equality mismatch")

    adaptive, states, actions = adaptive_forward(m, eta)
    fixed, budgets = best_fixed(m, eta)
    gap = adaptive - fixed
    prediction = predicted_gap(m, eta)
    first_mass, second_mass, third_mass, fourth_mass, fifth_mass = hinge_masses(m)

    final_row = support_row(m, m - 1)
    earlier_row = support_row(m, m - 2)
    require(final_row[m - 1] == first_mass, "first state mass mismatch")
    require(final_row[m - 2] == second_mass, "second state mass mismatch")
    require(earlier_row[m - 2] == third_mass, "third state mass mismatch")
    require(final_row[m - 3] == fourth_mass, "fourth state mass mismatch")
    require(earlier_row[m - 3] == fifth_mass, "fifth state mass mismatch")
    require(gap == prediction, "gap formula mismatch")
    require(budgets == [m], "best fixed budget changed")

    negative, tied = full_state_signatures(m, eta)
    expected_negative = [
        (m - 2, m - 2),
        (m - 1, m - 3),
        (m - 1, m - 2),
        (m - 1, m - 1),
    ]
    if eta > fifth:
        expected_negative.append((m - 2, m - 3))
    expected_negative.sort()
    expected_tied: list[tuple[int, int]] = []
    if eta == fifth:
        expected_tied.append((m - 2, m - 3))
    if eta == ceiling:
        expected_tied.append((m - 3, m - 3))
    expected_tied.sort()
    require(negative == expected_negative, "negative-state signature mismatch")
    require(tied == expected_tied, "tie-state signature mismatch")

    return (
        {
            "m": m,
            "q": 2 * m,
            "eta": fs(eta),
            "lower": fs(lower),
            "second_threshold": fs(second),
            "third_threshold": fs(third),
            "fourth_threshold": fs(fourth),
            "fifth_threshold": fs(fifth),
            "state_ceiling": fs(ceiling),
            "next_final_threshold": fs(next_final),
            "fixed_ceiling": fs(fixed_ceiling),
            "first_state_mass": fs(first_mass),
            "second_state_mass": fs(second_mass),
            "third_state_mass": fs(third_mass),
            "fourth_state_mass": fs(fourth_mass),
            "fifth_state_mass": fs(fifth_mass),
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
    parser.add_argument("--summary-output", type=Path)
    args = parser.parse_args()

    grid: list[dict[str, object]] = []
    totals = {"forward_states": 0, "action_comparisons": 0, "fixed_budget_values": 0}
    for m in range(8, 168):
        *_, lower, upper, _, _ = thresholds(m)
        for eta in (lower + k * (upper - lower) / 4 for k in range(5)):
            entry, states, actions, fixed = check_setting(m, eta)
            grid.append(entry)
            totals["forward_states"] += states
            totals["action_comparisons"] += actions
            totals["fixed_budget_values"] += fixed

    sealed = []
    for case, m, eta in sealed_cases():
        entry, states, actions, fixed = check_setting(m, eta)
        sealed.append({"case": case, **entry})
        totals["forward_states"] += states
        totals["action_comparisons"] += actions
        totals["fixed_budget_values"] += fixed

    grid_bytes = (
        json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n"
    ).encode()
    result = {
        "schema": "theorica.qary-height-two-adaptivity-fifth-chamber/1",
        "status": "passed",
        "scope": {"min_m": 8, "max_m": 167, "settings": len(grid)},
        "theorem": {
            "interval": "3/(2m-2) <= eta <= 3/(2m-3)",
            "best_fixed_budget": "m uniquely",
            "fifth_hinge_mass": "m(m-1)(m-2)(m-3)/(3*binom(2m-2,m-1))",
        },
        "checks": {**totals, "support_rows": len(grid) + len(sealed)},
        "sealed": sealed,
        "grid_sha256": hashlib.sha256(grid_bytes).hexdigest(),
        "grid": grid,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    summary = {key: value for key, value in result.items() if key != "grid"}
    if args.summary_output is not None:
        args.summary_output.parent.mkdir(parents=True, exist_ok=True)
        args.summary_output.write_text(
            json.dumps(summary, indent=2, sort_keys=True) + "\n"
        )
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
