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


def fixed_ceiling(m: int) -> Fraction:
    require(m >= 2, "scope requires m>=2")
    return Fraction(m, 2 * (2 * m - 1))


def discovery(m: int, n: int, r: int) -> Fraction:
    return Fraction(m - r, m + n)


def support_row(m: int, n: int) -> dict[int, Fraction]:
    if n == 0:
        return {0: Fraction(1)}
    total = math.comb(m + n - 1, n)
    return {
        r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), total)
        for r in range(1, min(m, n) + 1)
    }


def fixed_value(m: int, n: int, eta: Fraction) -> Fraction:
    if n == 0:
        return Fraction(0)
    return Fraction(m * n, m + n - 1) - eta * n


def best_fixed(m: int, eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [fixed_value(m, n, eta) for n in range(m + 1)]
    optimum = max(values)
    return optimum, [n for n, value in enumerate(values) if value == optimum]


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
            p = discovery(m, n, r)
            if p <= eta:
                continue
            value += mass * (p - eta)
            following[r + 1] = following.get(r + 1, Fraction()) + mass * p
            following[r] = following.get(r, Fraction()) + mass * (1 - p)
        masses = following
    return value, states


def hinge_gap(m: int, eta: Fraction) -> Fraction:
    return sum(
        mass * (eta - discovery(m, n, r))
        for n in range(m)
        for r, mass in support_row(m, n).items()
        if discovery(m, n, r) < eta
    )


def state_signature(m: int, eta: Fraction) -> tuple[int, int, str]:
    negative: list[tuple[int, int]] = []
    tied: list[tuple[int, int]] = []
    for n in range(m):
        for r, mass in support_row(m, n).items():
            if not mass:
                continue
            p = discovery(m, n, r)
            if p < eta:
                negative.append((n, r))
            elif p == eta:
                tied.append((n, r))
    payload = json.dumps(
        {"negative": negative, "tied": tied}, sort_keys=True, separators=(",", ":")
    ).encode()
    return len(negative), len(tied), hashlib.sha256(payload).hexdigest()


def check_pathwise_monotonicity(m: int) -> int:
    checks = 0
    for n in range(m - 1):
        for r, mass in support_row(m, n).items():
            if not mass:
                continue
            p = discovery(m, n, r)
            repeat = discovery(m, n + 1, r)
            found = discovery(m, n + 1, r + 1)
            require(repeat < p and found < p, "discovery probability did not decrease")
            checks += 2
    return checks


def check_setting(m: int, eta: Fraction) -> tuple[dict[str, object], int]:
    ceiling = fixed_ceiling(m)
    require(Fraction(0) <= eta <= ceiling, "price outside global theorem scope")
    adaptive, states = adaptive_forward(m, eta)
    fixed, budgets = best_fixed(m, eta)
    expected_budgets = [m - 1, m] if eta == ceiling else [m]
    require(budgets == expected_budgets, "fixed comparator mismatch")
    gap = adaptive - fixed
    prediction = hinge_gap(m, eta)
    require(gap == prediction, "global hinge sum mismatch")
    negative_count, tied_count, signature_sha256 = state_signature(m, eta)
    return {
        "m": m,
        "q": 2 * m,
        "eta": fs(eta),
        "fixed_ceiling": fs(ceiling),
        "adaptive_value": fs(adaptive),
        "best_fixed_value": fs(fixed),
        "best_fixed_budgets": budgets,
        "gap": fs(gap),
        "predicted_gap": fs(prediction),
        "negative_state_count": negative_count,
        "tied_state_count": tied_count,
        "state_signature_sha256": signature_sha256,
    }, states


def exhaustive_prices(m: int) -> tuple[Fraction, ...]:
    ceiling = fixed_ceiling(m)
    boundaries = {Fraction(0), ceiling}
    for n in range(m):
        for r, mass in support_row(m, n).items():
            if mass:
                p = discovery(m, n, r)
                if 0 <= p <= ceiling:
                    boundaries.add(p)
    ordered = sorted(boundaries)
    prices = set(ordered)
    prices.update((left + right) / 2 for left, right in zip(ordered, ordered[1:]))
    return tuple(sorted(prices))


def coarse_prices(m: int) -> tuple[Fraction, ...]:
    ceiling = fixed_ceiling(m)
    return (
        Fraction(0),
        ceiling / 7,
        2 * ceiling / 5,
        ceiling / 2,
        3 * ceiling / 4,
        ceiling,
    )


def prior_nine_recovery() -> dict[str, object]:
    checks = 0
    for m in range(10, 41):
        states = (
            (m - 1, m - 1),
            (m - 1, m - 2),
            (m - 2, m - 2),
            (m - 1, m - 3),
            (m - 2, m - 3),
            (m - 3, m - 3),
            (m - 1, m - 4),
            (m - 2, m - 4),
            (m - 3, m - 4),
        )
        thresholds = tuple(discovery(m, n, r) for n, r in states)
        upper = discovery(m, m - 4, m - 4)
        require(tuple(sorted(thresholds)) == thresholds, "prior threshold order")
        for index, lower in enumerate(thresholds):
            next_threshold = thresholds[index + 1] if index + 1 < 9 else upper
            eta = (lower + next_threshold) / 2
            expected = sum(
                support_row(m, n)[r] * (eta - discovery(m, n, r))
                for n, r in states[: index + 1]
            )
            require(hinge_gap(m, eta) == expected, "prior chamber recovery")
            checks += 1
    return {"arities": 31, "chambers_per_arity": 9, "checks": checks}


def sealed_cases() -> tuple[tuple[str, int, Fraction], ...]:
    rows = []
    for case, m, numerator, denominator in (
        ("A", 131, 13, 29),
        ("B", 137, 17, 31),
        ("C", 149, 1, 1),
        ("D", 163, 5, 11),
        ("E", 197, 23, 47),
        ("F", 2, 1, 1),
    ):
        rows.append((case, m, Fraction(numerator, denominator) * fixed_ceiling(m)))
    return tuple(rows)


def out_of_scope_control() -> dict[str, object]:
    m = 23
    ceiling = fixed_ceiling(m)
    eta = ceiling + Fraction(1, 100 * (2 * m - 1))
    fixed, budgets = best_fixed(m, eta)
    require(m not in budgets, "maximal fixed budget unexpectedly remained optimal")
    return {
        "m": m,
        "eta": fs(eta),
        "fixed_ceiling": fs(ceiling),
        "best_fixed_value": fs(fixed),
        "best_fixed_budgets": budgets,
        "classification": "refused-best-fixed-comparator-changed",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summary-output", type=Path, required=True)
    args = parser.parse_args()

    grid: list[dict[str, object]] = []
    forward_states = 0
    monotonicity_checks = 0
    exhaustive_settings = 0
    coarse_settings = 0
    for m in range(2, 129):
        monotonicity_checks += check_pathwise_monotonicity(m)
        prices = exhaustive_prices(m) if m <= 40 else coarse_prices(m)
        for eta in prices:
            entry, states = check_setting(m, eta)
            grid.append(entry)
            forward_states += states
        if m <= 40:
            exhaustive_settings += len(prices)
        else:
            coarse_settings += len(prices)

    sealed: list[dict[str, object]] = []
    for case, m, eta in sealed_cases():
        entry, states = check_setting(m, eta)
        sealed.append({"case": case, **entry})
        forward_states += states

    grid_bytes = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    result = {
        "schema": "theorica.qary-height-two-global-adaptivity-hinge-sum/1",
        "status": "passed",
        "theorem": {
            "scope": "m>=2 and 0<=eta<=m/[2(2m-1)]",
            "gap": "sum_(n,r) pi(m,n,r)*[eta-(m-r)/(m+n)]_+",
            "policy": "continue iff current discovery probability is strictly above eta",
            "fixed_boundary": "m unique below F_m; [m-1,m] at F_m",
        },
        "checks": {
            "grid_settings": len(grid),
            "exhaustive_chamber_settings": exhaustive_settings,
            "coarse_settings": coarse_settings,
            "sealed_settings": len(sealed),
            "forward_states": forward_states,
            "pathwise_monotonicity_checks": monotonicity_checks,
        },
        "prior_nine_chambers": prior_nine_recovery(),
        "sealed": sealed,
        "out_of_scope_control": out_of_scope_control(),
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
