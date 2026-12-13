from __future__ import annotations

import argparse
import hashlib
import json
import math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


class AuditError(ValueError):
    pass


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def limits(m: int) -> tuple[Fraction, ...]:
    return (
        Fraction(1, 2 * m - 1), Fraction(2, 2 * m - 1), Fraction(1, m - 1),
        Fraction(3, 2 * m - 1), Fraction(3, 2 * m - 2), Fraction(3, 2 * m - 3),
        Fraction(4, 2 * m - 1), Fraction(4, 2 * m - 2), Fraction(4, 2 * m - 3),
        Fraction(4, 2 * m - 4), Fraction(5, 2 * m - 1),
        Fraction(m, 2 * (2 * m - 1)),
    )


def transition_rows(m: int) -> list[dict[int, Fraction]]:
    rows = [{0: Fraction(1)}]
    for n in range(m):
        following: dict[int, Fraction] = {}
        for r, mass in rows[-1].items():
            discovery = Fraction(m - r, m + n)
            following[r + 1] = following.get(r + 1, Fraction()) + mass * discovery
            following[r] = following.get(r, Fraction()) + mass * (1 - discovery)
        rows.append({r: mass for r, mass in following.items() if mass})
    return rows


def fixed_optimum(rows: list[dict[int, Fraction]], eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [sum(Fraction(r) * mass for r, mass in row.items()) - eta * n for n, row in enumerate(rows)]
    best = max(values)
    return best, [n for n, value in enumerate(values) if value == best]


def backward_value(m: int, eta: Fraction) -> tuple[Fraction, int]:
    states = 0

    @lru_cache(maxsize=None)
    def value(n: int, r: int) -> Fraction:
        nonlocal states
        states += 1
        if n == m:
            return Fraction()
        discovery = Fraction(m - r, m + n)
        continuation = discovery - eta + discovery * value(n + 1, r + 1) + (1 - discovery) * value(n + 1, r)
        return max(Fraction(), continuation)

    return value(0, 0), states


def signatures(m: int, eta: Fraction, rows: list[dict[int, Fraction]]) -> tuple[list[list[int]], list[list[int]]]:
    negative: list[list[int]] = []
    tied: list[list[int]] = []
    for n, row in enumerate(rows[:-1]):
        for r in row:
            discovery = Fraction(m - r, m + n)
            if discovery < eta:
                negative.append([n, r])
            elif discovery == eta:
                tied.append([n, r])
    return sorted(negative), sorted(tied)


def expected_entry(m: int, eta: Fraction) -> tuple[dict[str, object], int, int]:
    *thresholds, upper, next_state, fixed_ceiling = limits(m)
    lower = thresholds[-1]
    previous = thresholds[-2]
    check(m >= 10 and lower <= eta <= upper, "scope")
    check(previous < lower < upper < next_state <= fixed_ceiling, "endpoint order")
    check((next_state == fixed_ceiling) == (m == 10), "equality boundary")
    rows = transition_rows(m)
    adaptive, states = backward_value(m, eta)
    fixed, budgets = fixed_optimum(rows, eta)
    masses = (
        rows[m - 1][m - 1], rows[m - 1][m - 2], rows[m - 2][m - 2],
        rows[m - 1][m - 3], rows[m - 2][m - 3], rows[m - 3][m - 3],
        rows[m - 1][m - 4], rows[m - 2][m - 4], rows[m - 3][m - 4],
    )
    closed_ninth = Fraction(
        m * (m - 1) * (m - 3) * (m - 4) * (2 * m - 3),
        12 * math.comb(2 * m - 2, m - 1),
    )
    check(masses[-1] == closed_ninth, "ninth mass")
    prediction = sum(mass * (eta - threshold) for mass, threshold in zip(masses, thresholds, strict=True))
    gap = adaptive - fixed
    check(gap == prediction and budgets == [m], "decision theorem")
    negative, tied = signatures(m, eta, rows)
    expected_negative = sorted([
        [m - 3, m - 3], [m - 2, m - 3], [m - 2, m - 2],
        [m - 1, m - 4], [m - 1, m - 3], [m - 1, m - 2], [m - 1, m - 1],
        [m - 2, m - 4], [m - 3, m - 4],
    ])
    if eta == lower:
        expected_negative.remove([m - 3, m - 4])
    expected_tied: list[list[int]] = []
    if eta == lower:
        expected_tied.append([m - 3, m - 4])
    if eta == upper:
        expected_tied.append([m - 4, m - 4])
    check(negative == expected_negative and tied == sorted(expected_tied), "state signatures")
    return {
        "m": m, "q": 2 * m, "eta": fs(eta), "lower": fs(lower), "upper": fs(upper),
        "next_state_threshold": fs(next_state), "fixed_ceiling": fs(fixed_ceiling),
        "ninth_state_mass": fs(closed_ninth), "adaptive_value": fs(adaptive),
        "best_fixed_value": fs(fixed), "best_fixed_budgets": budgets,
        "gap": fs(gap), "predicted_gap": fs(prediction),
        "negative_states": negative, "tied_states": tied,
    }, states, sum(len(row) for row in rows)


def sealed_cases() -> tuple[tuple[str, int, Fraction], ...]:
    rows: list[tuple[str, int, Fraction]] = []
    for case, m, numerator in (("A", 167, 1), ("B", 173, 2)):
        *_, lower, upper, _, _ = limits(m)
        rows.append((case, m, lower + numerator * (upper - lower) / 3))
    for case, m in (("C", 181), ("D", 191), ("E", 10)):
        *_, lower, upper, _, _ = limits(m)
        rows.append((case, m, lower if case == "C" else upper))
    return tuple(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = json.loads(args.result.read_text())
    check(result["schema"] == "theorica.qary-height-two-adaptivity-ninth-chamber/1", "schema")
    check(result["status"] == "passed", "status")
    check(result["scope"] == {"min_m": 10, "max_m": 160, "settings": 755}, "scope")
    grid = result["grid"]
    canonical = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    check(len(grid) == 755 and hashlib.sha256(canonical).hexdigest() == result["grid_sha256"], "grid digest")
    index = bellman_states = transition_states = 0
    for m in range(10, 161):
        *_, lower, upper, _, _ = limits(m)
        for k in range(5):
            expected, bstates, tstates = expected_entry(m, lower + k * (upper - lower) / 4)
            check(grid[index] == expected, f"grid {m}:{k}")
            index += 1
            bellman_states += bstates
            transition_states += tstates
    sealed = result["sealed"]
    check(len(sealed) == 5, "sealed")
    for observed, (case, m, eta) in zip(sealed, sealed_cases(), strict=True):
        expected, bstates, tstates = expected_entry(m, eta)
        check(observed == {"case": case, **expected}, f"sealed {case}")
        bellman_states += bstates
        transition_states += tstates
    rows9 = transition_rows(9)
    *_, lower9, upper9, _, fixed9 = limits(9)
    value9, budgets9 = fixed_optimum(rows9, lower9)
    check(fixed9 < lower9 < upper9 and budgets9 == [8], "sentinel decision")
    check(result["excluded_scope_sentinel"] == {
        "case": "F", "m": 9, "eta": fs(lower9), "lower": fs(lower9), "upper": fs(upper9),
        "fixed_ceiling": fs(fixed9), "best_fixed_value": fs(value9), "best_fixed_budgets": [8],
        "classification": "excluded-scope-fixed-comparator-changed",
    }, "sentinel")
    audit = {
        "schema": "theorica.qary-height-two-adaptivity-ninth-chamber-audit/1",
        "status": "passed", "entries_reconstructed": len(grid) + len(sealed),
        "bellman_states": bellman_states, "transition_states": transition_states,
        "sealed_cases": 5, "excluded_scope_controls": 1,
        "grid_sha256": result["grid_sha256"], "primary_imported": False,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
    print(json.dumps(audit, sort_keys=True))


if __name__ == "__main__":
    main()
