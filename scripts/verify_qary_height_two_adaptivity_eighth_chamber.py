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
        Fraction(4, 2 * m - 2),
        Fraction(4, 2 * m - 3),
        Fraction(m, 2 * (2 * m - 1)),
    )


def sealed_cases() -> tuple[tuple[str, int, Fraction], ...]:
    rows: list[tuple[str, int, Fraction]] = []
    for case, m, numerator in (("A", 173, 1), ("B", 179, 2)):
        *_, lower, upper, _ = thresholds(m)
        rows.append((case, m, lower + numerator * (upper - lower) / 3))
    for case, m in (("C", 181), ("D", 191), ("E", 10)):
        *_, lower, upper, _ = thresholds(m)
        rows.append((case, m, lower if case == "C" else upper))
    *_, lower, upper, fixed_ceiling = thresholds(9)
    require(lower < fixed_ceiling < upper, "sentinel endpoint order")
    rows.append(("F", 9, fixed_ceiling))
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
    total = math.comb(m + n - 1, n)
    return {
        r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), total)
        for r in range(1, min(m, n) + 1)
    }


def state_signatures(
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


def adaptive_forward(m: int, eta: Fraction) -> tuple[Fraction, int]:
    masses = {0: Fraction(1)}
    value = Fraction(0)
    states = 0
    for n in range(m):
        following: dict[int, Fraction] = {}
        for r, mass in masses.items():
            if not mass:
                continue
            states += 1
            discovery = Fraction(m - r, m + n)
            if discovery <= eta:
                continue
            value += mass * (discovery - eta)
            following[r + 1] = following.get(r + 1, Fraction()) + mass * discovery
            following[r] = following.get(r, Fraction()) + mass * (1 - discovery)
        masses = following
    return value, states


def hinge_masses(m: int) -> tuple[Fraction, ...]:
    common = denominator(m)
    return (
        Fraction(m, common),
        Fraction(m * (m - 1) * (m - 2), 2 * common),
        Fraction(m * (m - 1), common),
        Fraction(m * (m - 1) * (m - 2) ** 2 * (m - 3), 12 * common),
        Fraction(m * (m - 1) * (m - 2) * (m - 3), 3 * common),
        Fraction(m * (m - 1) * (2 * m - 3), 3 * common),
        Fraction(
            m * (m - 1) * (m - 2) ** 2 * (m - 3) ** 2 * (m - 4),
            144 * common,
        ),
        Fraction(
            m * (m - 1) * (m - 2) * (m - 3) ** 2 * (m - 4),
            24 * common,
        ),
    )


def predicted_gap(m: int, eta: Fraction) -> Fraction:
    *thresholds_before, lower, upper, _ = thresholds(m)
    require(lower <= eta <= upper, "price outside eighth chamber")
    return sum(
        mass * (eta - threshold)
        for mass, threshold in zip(
            hinge_masses(m), (*thresholds_before, lower), strict=True
        )
    )


def check_setting(m: int, eta: Fraction) -> tuple[dict[str, object], int]:
    require(m >= 10, "scope requires m>=10")
    (
        lower1,
        lower2,
        lower3,
        lower4,
        lower5,
        lower6,
        lower7,
        lower,
        upper,
        fixed_ceiling,
    ) = thresholds(m)
    require(lower <= eta <= upper, "price outside chamber")
    require(lower7 < lower < upper < fixed_ceiling, "endpoint order mismatch")

    adaptive, states = adaptive_forward(m, eta)
    fixed, budgets = best_fixed(m, eta)
    gap = adaptive - fixed
    prediction = predicted_gap(m, eta)
    masses = hinge_masses(m)
    require(support_row(m, m - 1)[m - 1] == masses[0], "first mass")
    require(support_row(m, m - 1)[m - 2] == masses[1], "second mass")
    require(support_row(m, m - 2)[m - 2] == masses[2], "third mass")
    require(support_row(m, m - 1)[m - 3] == masses[3], "fourth mass")
    require(support_row(m, m - 2)[m - 3] == masses[4], "fifth mass")
    require(support_row(m, m - 3)[m - 3] == masses[5], "sixth mass")
    require(support_row(m, m - 1)[m - 4] == masses[6], "seventh mass")
    require(support_row(m, m - 2)[m - 4] == masses[7], "eighth mass")
    require(gap == prediction, "gap formula mismatch")
    require(budgets == [m], "best fixed budget changed")

    negative, tied = state_signatures(m, eta)
    expected_negative = sorted(
        [
            (m - 3, m - 3),
            (m - 2, m - 3),
            (m - 2, m - 2),
            (m - 1, m - 3),
            (m - 1, m - 2),
            (m - 1, m - 1),
            (m - 1, m - 4),
            (m - 2, m - 4),
        ]
    )
    if eta == lower:
        expected_negative.remove((m - 2, m - 4))
    expected_tied: list[tuple[int, int]] = []
    if eta == lower:
        expected_tied.append((m - 2, m - 4))
    if eta == upper:
        expected_tied.append((m - 3, m - 4))
    require(negative == expected_negative, "negative-state signature mismatch")
    require(tied == sorted(expected_tied), "tie-state signature mismatch")

    names = (
        "first",
        "second",
        "third",
        "fourth",
        "fifth",
        "sixth",
        "seventh",
        "eighth",
    )
    entry: dict[str, object] = {
        "m": m,
        "q": 2 * m,
        "eta": fs(eta),
        "lower": fs(lower),
        "upper": fs(upper),
        "fixed_ceiling": fs(fixed_ceiling),
        "negative_states": [list(state) for state in negative],
        "tied_states": [list(state) for state in tied],
        "adaptive_value": fs(adaptive),
        "best_fixed_value": fs(fixed),
        "best_fixed_budgets": budgets,
        "gap": fs(gap),
        "predicted_gap": fs(prediction),
    }
    for name, mass, threshold in zip(
        names,
        masses,
        (lower1, lower2, lower3, lower4, lower5, lower6, lower7, lower),
        strict=True,
    ):
        entry[f"{name}_state_mass"] = fs(mass)
        entry[f"{name}_threshold"] = fs(threshold)
    return entry, states


def collision_sentinel() -> dict[str, object]:
    m = 9
    *_, lower, upper, fixed_ceiling = thresholds(m)
    fixed, budgets = best_fixed(m, fixed_ceiling)
    require(lower < fixed_ceiling < upper, "sentinel endpoint order")
    require(fixed_ceiling == Fraction(9, 34), "sentinel fixed ceiling")
    require(budgets == [8, 9], "sentinel must expose fixed-budget tie")
    return {
        "case": "F",
        "m": m,
        "eta": fs(fixed_ceiling),
        "lower": fs(lower),
        "upper": fs(upper),
        "fixed_ceiling": fs(fixed_ceiling),
        "best_fixed_value": fs(fixed),
        "best_fixed_budgets": budgets,
        "classification": "excluded-scope-fixed-budget-collision",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summary-output", type=Path)
    args = parser.parse_args()

    grid: list[dict[str, object]] = []
    states = 0
    for m in range(10, 169):
        *_, lower, upper, _ = thresholds(m)
        for eta in (lower + k * (upper - lower) / 4 for k in range(5)):
            entry, count = check_setting(m, eta)
            grid.append(entry)
            states += count

    sealed: list[dict[str, object]] = []
    for case, m, eta in sealed_cases()[:-1]:
        entry, count = check_setting(m, eta)
        sealed.append({"case": case, **entry})
        states += count
    sentinel = collision_sentinel()
    grid_bytes = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    result = {
        "schema": "theorica.qary-height-two-adaptivity-eighth-chamber/1",
        "status": "passed",
        "scope": {"min_m": 10, "max_m": 168, "settings": len(grid)},
        "theorem": {
            "interval": "4/(2m-2) <= eta <= 4/(2m-3)",
            "best_fixed_budget": "m uniquely",
            "eighth_hinge_mass": (
                "m(m-1)(m-2)(m-3)^2(m-4)"
                "/(24*binom(2m-2,m-1))"
            ),
        },
        "checks": {
            "forward_states": states,
            "action_comparisons": states,
            "fixed_budget_values": sum(m + 1 for m in range(10, 169)) * 5
            + sum(m + 1 for _, m, _ in sealed_cases()[:-1]),
            "settings": len(grid) + len(sealed),
        },
        "sealed": sealed,
        "excluded_scope_sentinel": sentinel,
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
