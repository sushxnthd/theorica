from __future__ import annotations

import argparse
import ast
import hashlib
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any


class AuditError(ValueError):
    pass


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def frac(text: object) -> Fraction:
    numerator, denominator = str(text).split("/")
    return Fraction(int(numerator), int(denominator))


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def limits(m: int) -> tuple[Fraction, ...]:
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


def fixed_optimum(
    rows: list[dict[int, Fraction]], eta: Fraction
) -> tuple[Fraction, list[int]]:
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
        continuation = (
            discovery
            - eta
            + discovery * value(n + 1, r + 1)
            + (1 - discovery) * value(n + 1, r)
        )
        return max(Fraction(), continuation)

    return value(0, 0), states


def signatures(
    m: int, eta: Fraction, rows: list[dict[int, Fraction]]
) -> tuple[list[list[int]], list[list[int]]]:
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


def expected_entry(m: int, eta: Fraction) -> tuple[dict[str, Any], int, int]:
    (
        first,
        second,
        third,
        fourth,
        fifth,
        sixth,
        seventh,
        lower,
        upper,
        fixed_ceiling,
    ) = limits(m)
    check(m >= 10 and lower <= eta <= upper, "scope")
    check(seventh < lower < upper < fixed_ceiling, "endpoint order")
    rows = transition_rows(m)
    adaptive, bellman_states = backward_value(m, eta)
    fixed, budgets = fixed_optimum(rows, eta)
    masses = (
        rows[m - 1][m - 1],
        rows[m - 1][m - 2],
        rows[m - 2][m - 2],
        rows[m - 1][m - 3],
        rows[m - 2][m - 3],
        rows[m - 3][m - 3],
        rows[m - 1][m - 4],
        rows[m - 2][m - 4],
    )
    formula_masses = (
        Fraction(m, __import__("math").comb(2 * m - 2, m - 1)),
        Fraction(m * (m - 1) * (m - 2), 2 * __import__("math").comb(2 * m - 2, m - 1)),
        Fraction(m * (m - 1), __import__("math").comb(2 * m - 2, m - 1)),
        Fraction(m * (m - 1) * (m - 2) ** 2 * (m - 3), 12 * __import__("math").comb(2 * m - 2, m - 1)),
        Fraction(m * (m - 1) * (m - 2) * (m - 3), 3 * __import__("math").comb(2 * m - 2, m - 1)),
        Fraction(m * (m - 1) * (2 * m - 3), 3 * __import__("math").comb(2 * m - 2, m - 1)),
        Fraction(
            m * (m - 1) * (m - 2) ** 2 * (m - 3) ** 2 * (m - 4),
            144 * __import__("math").comb(2 * m - 2, m - 1),
        ),
        Fraction(
            m * (m - 1) * (m - 2) * (m - 3) ** 2 * (m - 4),
            24 * __import__("math").comb(2 * m - 2, m - 1),
        ),
    )
    check(masses == formula_masses, "closed mass identity")
    gap = adaptive - fixed
    prediction = sum(
        mass * (eta - threshold)
        for mass, threshold in zip(
            masses,
            (first, second, third, fourth, fifth, sixth, seventh, lower),
            strict=True,
        )
    )
    check(gap == prediction and budgets == [m], "decision theorem")
    negative, tied = signatures(m, eta, rows)
    expected_negative = sorted(
        [
            [m - 3, m - 3],
            [m - 2, m - 3],
            [m - 2, m - 2],
            [m - 1, m - 4],
            [m - 1, m - 3],
            [m - 1, m - 2],
            [m - 1, m - 1],
            [m - 2, m - 4],
        ]
    )
    if eta == lower:
        expected_negative.remove([m - 2, m - 4])
    expected_tied: list[list[int]] = []
    if eta == lower:
        expected_tied.append([m - 2, m - 4])
    if eta == upper:
        expected_tied.append([m - 3, m - 4])
    check(negative == expected_negative, "negative-state signature")
    check(tied == sorted(expected_tied), "tied-state signature")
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
    entry: dict[str, Any] = {
        "m": m,
        "q": 2 * m,
        "eta": fs(eta),
        "lower": fs(lower),
        "upper": fs(upper),
        "fixed_ceiling": fs(fixed_ceiling),
        "negative_states": negative,
        "tied_states": tied,
        "adaptive_value": fs(adaptive),
        "best_fixed_value": fs(fixed),
        "best_fixed_budgets": budgets,
        "gap": fs(gap),
        "predicted_gap": fs(prediction),
    }
    for name, mass, threshold in zip(
        names,
        masses,
        (first, second, third, fourth, fifth, sixth, seventh, lower),
        strict=True,
    ):
        entry[f"{name}_state_mass"] = fs(mass)
        entry[f"{name}_threshold"] = fs(threshold)
    transition_states = sum(len(row) for row in rows)
    return entry, bellman_states, transition_states


def sealed_prices() -> tuple[tuple[str, int, Fraction], ...]:
    rows: list[tuple[str, int, Fraction]] = []
    for case, m, numerator in (("A", 173, 1), ("B", 179, 2)):
        *_, lower, upper, _ = limits(m)
        rows.append((case, m, lower + numerator * (upper - lower) / 3))
    for case, m in (("C", 181), ("D", 191), ("E", 10)):
        *_, lower, upper, _ = limits(m)
        rows.append((case, m, lower if case == "C" else upper))
    return tuple(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = json.loads(args.result.read_text())
    check(result["schema"] == "theorica.qary-height-two-adaptivity-eighth-chamber/1", "schema")
    check(result["status"] == "passed", "status")
    check(result["scope"] == {"min_m": 10, "max_m": 168, "settings": 795}, "scope")
    grid = result["grid"]
    check(len(grid) == 795, "grid length")
    canonical = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    check(hashlib.sha256(canonical).hexdigest() == result["grid_sha256"], "grid digest")

    index = 0
    bellman_states = 0
    transition_states = 0
    for m in range(10, 169):
        *_, lower, upper, _ = limits(m)
        for k in range(5):
            eta = lower + k * (upper - lower) / 4
            expected, bstates, tstates = expected_entry(m, eta)
            check(grid[index] == expected, f"grid mismatch {m}:{k}")
            index += 1
            bellman_states += bstates
            transition_states += tstates

    sealed = result["sealed"]
    check(len(sealed) == 5, "sealed length")
    for observed, (case, m, eta) in zip(sealed, sealed_prices(), strict=True):
        expected, bstates, tstates = expected_entry(m, eta)
        check(observed == {"case": case, **expected}, f"sealed mismatch {case}")
        bellman_states += bstates
        transition_states += tstates

    sentinel = result["excluded_scope_sentinel"]
    rows9 = transition_rows(9)
    fixed9, budgets9 = fixed_optimum(rows9, Fraction(9, 34))
    check(
        sentinel
        == {
            "case": "F",
            "m": 9,
            "eta": "9/34",
            "lower": "1/4",
            "upper": "4/15",
            "fixed_ceiling": "9/34",
            "best_fixed_value": fs(fixed9),
            "best_fixed_budgets": budgets9,
            "classification": "excluded-scope-fixed-budget-collision",
        },
        "sentinel",
    )
    check(budgets9 == [8, 9], "sentinel collision")

    source = Path(__file__).read_text()
    check(not any(isinstance(node, ast.Assert) for node in ast.walk(ast.parse(source))), "assert present")
    audit = {
        "schema": "theorica.qary-height-two-adaptivity-eighth-chamber-audit/1",
        "status": "passed",
        "entries_reconstructed": len(grid) + len(sealed),
        "sealed_cases": len(sealed),
        "excluded_scope_collisions": 1,
        "bellman_states": bellman_states,
        "transition_row_states": transition_states,
        "grid_sha256": result["grid_sha256"],
        "independence": "zero-primary-import backward Bellman and recursive transition rows",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
    print(json.dumps(audit, sort_keys=True))


if __name__ == "__main__":
    main()
