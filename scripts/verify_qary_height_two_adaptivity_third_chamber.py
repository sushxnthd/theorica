from __future__ import annotations

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


SEALED_M = (149, 151, 157, 163, 5, 6)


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


def thresholds(m: int) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]:
    lower = Fraction(1, 2 * m - 1)
    second = Fraction(2, 2 * m - 1)
    third = Fraction(1, m - 1)
    state_ceiling = Fraction(3, 2 * m - 1)
    fixed_ceiling = Fraction(m, 2 * (2 * m - 1))
    ceiling = min(state_ceiling, fixed_ceiling)
    return lower, second, third, state_ceiling, fixed_ceiling, ceiling


def sealed_cases() -> tuple[tuple[str, int, Fraction], ...]:
    rows: list[tuple[str, int, Fraction]] = []
    for case, m, numerator in (("A", 149, 1), ("B", 151, 2)):
        _, _, third, _, _, ceiling = thresholds(m)
        rows.append((case, m, third + numerator * (ceiling - third) / 3))
    for case, m in (("C", 157), ("D", 163), ("E", 5), ("F", 6)):
        _, _, third, _, fixed, ceiling = thresholds(m)
        eta = third if case == "C" else fixed if case in {"E", "F"} else ceiling
        rows.append((case, m, eta))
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


def masses(m: int) -> tuple[Fraction, Fraction, Fraction]:
    common_denominator = denominator(m)
    first = Fraction(m, common_denominator)
    second = Fraction(m * (m - 1) * (m - 2), 2 * common_denominator)
    third = Fraction(m * (m - 1), common_denominator)
    return first, second, third


def predicted_gap(m: int, eta: Fraction) -> Fraction:
    lower, second, third, _, _, ceiling = thresholds(m)
    require(third <= eta <= ceiling, "price outside third chamber")
    first_mass, second_mass, third_mass = masses(m)
    return (
        first_mass * (eta - lower)
        + second_mass * (eta - second)
        + third_mass * (eta - third)
    )


def expected_budgets(m: int, eta: Fraction) -> list[int]:
    *_, fixed_ceiling, _ = thresholds(m)
    return [m - 1, m] if eta == fixed_ceiling else [m]


def check_setting(m: int, eta: Fraction) -> tuple[dict[str, object], int, int, int]:
    require(m >= 5, "scope requires m>=5")
    lower, second, third, state_ceiling, fixed_ceiling, ceiling = thresholds(m)
    require(third <= eta <= ceiling, "price outside chamber")
    require(second < third <= ceiling, "third chamber is empty")
    if m == 5:
        require(fixed_ceiling < state_ceiling, "m=5 ceiling mechanism mismatch")
    elif m == 6:
        require(fixed_ceiling == state_ceiling, "m=6 ceiling mechanism mismatch")
    else:
        require(state_ceiling < fixed_ceiling, "m>=7 ceiling mechanism mismatch")

    adaptive, states, actions = adaptive_forward(m, eta)
    fixed, budgets = best_fixed(m, eta)
    gap = adaptive - fixed
    prediction = predicted_gap(m, eta)
    first_mass, second_mass, third_mass = masses(m)

    final_row = support_row(m, m - 1)
    earlier_row = support_row(m, m - 2)
    require(final_row[m - 1] == first_mass, "first state mass mismatch")
    require(final_row[m - 2] == second_mass, "second state mass mismatch")
    require(earlier_row[m - 2] == third_mass, "third state mass mismatch")
    require(gap == prediction, "gap formula mismatch")
    require(budgets == expected_budgets(m, eta), "best fixed budgets changed")

    negative, tied = full_state_signatures(m, eta)
    expected_negative = [(m - 1, m - 2), (m - 1, m - 1)]
    if eta > third:
        expected_negative.insert(0, (m - 2, m - 2))
    expected_tied: list[tuple[int, int]] = []
    if eta == third:
        expected_tied.append((m - 2, m - 2))
    if eta == state_ceiling:
        expected_tied.append((m - 1, m - 3))
    require(negative == expected_negative, "negative-state signature mismatch")
    require(tied == expected_tied, "tie-state signature mismatch")

    mechanism = "fixed-marginal" if m == 5 else "simultaneous" if m == 6 else "state-threshold"
    return (
        {
            "m": m,
            "q": 2 * m,
            "eta": fs(eta),
            "lower": fs(lower),
            "second_threshold": fs(second),
            "third_threshold": fs(third),
            "state_ceiling": fs(state_ceiling),
            "fixed_ceiling": fs(fixed_ceiling),
            "ceiling": fs(ceiling),
            "ceiling_mechanism": mechanism,
            "first_state_mass": fs(first_mass),
            "second_state_mass": fs(second_mass),
            "third_state_mass": fs(third_mass),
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
    for m in range(5, 161):
        _, _, third, _, _, ceiling = thresholds(m)
        prices = [third + k * (ceiling - third) / 4 for k in range(5)]
        for eta in prices:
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

    grid_bytes = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    result = {
        "schema": "theorica.qary-height-two-adaptivity-third-chamber/1",
        "status": "passed",
        "scope": {"min_m": 5, "max_m": 160, "settings": len(grid)},
        "theorem": {
            "interval": "1/(m-1) <= eta <= min(3/(2m-1),m/(2(2m-1)))",
            "best_fixed_budget": "m, with m-1 tie at the fixed-marginal endpoint",
            "third_hinge_mass": "m(m-1)/binom(2m-2,m-1)",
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
        args.summary_output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
