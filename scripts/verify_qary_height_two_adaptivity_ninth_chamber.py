from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def load_eighth():
    path = Path(__file__).with_name("verify_qary_height_two_adaptivity_eighth_chamber.py")
    spec = importlib.util.spec_from_file_location("theorica_eighth_chamber", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


EIGHTH = load_eighth()


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def limits(m: int) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction]:
    previous = Fraction(4, 2 * m - 2)
    lower = Fraction(4, 2 * m - 3)
    upper = Fraction(4, 2 * m - 4)
    next_state = Fraction(5, 2 * m - 1)
    fixed_ceiling = Fraction(m, 2 * (2 * m - 1))
    return previous, lower, upper, next_state, fixed_ceiling


def ninth_mass(m: int) -> Fraction:
    common = math.comb(2 * m - 2, m - 1)
    return Fraction(m * (m - 1) * (m - 3) * (m - 4) * (2 * m - 3), 12 * common)


def predicted_gap(m: int, eta: Fraction) -> Fraction:
    _, lower, upper, _, _ = limits(m)
    require(lower <= eta <= upper, "price outside ninth chamber")
    thresholds = EIGHTH.thresholds(m)[:9]
    masses = (*EIGHTH.hinge_masses(m), ninth_mass(m))
    return sum(
        mass * (eta - threshold)
        for mass, threshold in zip(masses, thresholds, strict=True)
    )


def expected_signatures(m: int, eta: Fraction) -> tuple[list[list[int]], list[list[int]]]:
    _, lower, upper, _, _ = limits(m)
    negative = [
        [m - 3, m - 3],
        [m - 2, m - 3],
        [m - 2, m - 2],
        [m - 1, m - 4],
        [m - 1, m - 3],
        [m - 1, m - 2],
        [m - 1, m - 1],
        [m - 2, m - 4],
        [m - 3, m - 4],
    ]
    if eta == lower:
        negative.remove([m - 3, m - 4])
    tied: list[list[int]] = []
    if eta == lower:
        tied.append([m - 3, m - 4])
    if eta == upper:
        tied.append([m - 4, m - 4])
    return sorted(negative), sorted(tied)


def check_setting(m: int, eta: Fraction) -> tuple[dict[str, object], int]:
    require(m >= 10, "scope requires m>=10")
    previous, lower, upper, next_state, fixed_ceiling = limits(m)
    require(lower <= eta <= upper, "price outside chamber")
    require(previous < lower < upper < next_state <= fixed_ceiling, "endpoint order")
    require((next_state == fixed_ceiling) == (m == 10), "equality boundary")

    adaptive, states = EIGHTH.adaptive_forward(m, eta)
    fixed, budgets = EIGHTH.best_fixed(m, eta)
    mass = ninth_mass(m)
    enumerated = EIGHTH.support_row(m, m - 3)[m - 4]
    require(mass == enumerated, "ninth mass identity")
    gap = adaptive - fixed
    prediction = predicted_gap(m, eta)
    require(gap == prediction, "gap formula")
    require(budgets == [m], "fixed comparator")

    negative_raw, tied_raw = EIGHTH.state_signatures(m, eta)
    negative = [list(item) for item in negative_raw]
    tied = [list(item) for item in tied_raw]
    expected_negative, expected_tied = expected_signatures(m, eta)
    require(negative == expected_negative, "negative signature")
    require(tied == expected_tied, "tie signature")
    return {
        "m": m,
        "q": 2 * m,
        "eta": fs(eta),
        "lower": fs(lower),
        "upper": fs(upper),
        "next_state_threshold": fs(next_state),
        "fixed_ceiling": fs(fixed_ceiling),
        "ninth_state_mass": fs(mass),
        "adaptive_value": fs(adaptive),
        "best_fixed_value": fs(fixed),
        "best_fixed_budgets": budgets,
        "gap": fs(gap),
        "predicted_gap": fs(prediction),
        "negative_states": negative,
        "tied_states": tied,
    }, states


def sealed_cases() -> tuple[tuple[str, int, Fraction], ...]:
    rows: list[tuple[str, int, Fraction]] = []
    for case, m, numerator in (("A", 167, 1), ("B", 173, 2)):
        _, lower, upper, _, _ = limits(m)
        rows.append((case, m, lower + numerator * (upper - lower) / 3))
    for case, m in (("C", 181), ("D", 191), ("E", 10)):
        _, lower, upper, _, _ = limits(m)
        rows.append((case, m, lower if case == "C" else upper))
    return tuple(rows)


def comparator_sentinel() -> dict[str, object]:
    m = 9
    _, lower, upper, _, fixed_ceiling = limits(m)
    fixed, budgets = EIGHTH.best_fixed(m, lower)
    require(fixed_ceiling < lower < upper, "sentinel order")
    require(budgets == [8], "sentinel comparator")
    return {
        "case": "F",
        "m": m,
        "eta": fs(lower),
        "lower": fs(lower),
        "upper": fs(upper),
        "fixed_ceiling": fs(fixed_ceiling),
        "best_fixed_value": fs(fixed),
        "best_fixed_budgets": budgets,
        "classification": "excluded-scope-fixed-comparator-changed",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summary-output", type=Path, required=True)
    args = parser.parse_args()

    grid: list[dict[str, object]] = []
    states = 0
    for m in range(10, 161):
        _, lower, upper, _, _ = limits(m)
        for k in range(5):
            entry, count = check_setting(m, lower + k * (upper - lower) / 4)
            grid.append(entry)
            states += count
    sealed: list[dict[str, object]] = []
    for case, m, eta in sealed_cases():
        entry, count = check_setting(m, eta)
        sealed.append({"case": case, **entry})
        states += count
    grid_bytes = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    result = {
        "schema": "theorica.qary-height-two-adaptivity-ninth-chamber/1",
        "status": "passed",
        "scope": {"min_m": 10, "max_m": 160, "settings": len(grid)},
        "theorem": {
            "interval": "4/(2m-3) <= eta <= 4/(2m-4)",
            "best_fixed_budget": "m uniquely",
            "ninth_hinge_mass": "m(m-1)(m-3)(m-4)(2m-3)/(12*binom(2m-2,m-1))",
        },
        "checks": {"forward_states": states, "settings": len(grid) + len(sealed)},
        "sealed": sealed,
        "excluded_scope_sentinel": comparator_sentinel(),
        "grid_sha256": hashlib.sha256(grid_bytes).hexdigest(),
        "grid": grid,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    summary = {key: value for key, value in result.items() if key != "grid"}
    args.summary_output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
