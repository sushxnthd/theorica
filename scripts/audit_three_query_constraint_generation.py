from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


PATHS = ("", "N", "R", "NN", "NR", "RN", "RR")
PARENTS = ((1, 0), (2, 0), (3, 1), (4, 1), (5, 2), (6, 2))


class AuditError(ValueError):
    pass


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def f(value: str | int) -> Fraction:
    return Fraction(value)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def walk(pairs: int, draws: int, support: int, path: str):
    weight = Fraction(1)
    for symbol in path:
        novel = Fraction(pairs - support, pairs + draws)
        weight *= novel if symbol == "N" else 1 - novel
        if symbol == "N":
            support += 1
        draws += 1
    return weight, support, draws


def oracle(
    pairs: int, draws: int, support: int, horizon: int, price: Fraction
) -> Fraction:
    if horizon == 0:
        return Fraction(0)
    novel = Fraction(pairs - support, pairs + draws)
    continuation = novel * oracle(
        pairs, draws + 1, support + 1, horizon - 1, price
    )
    continuation += (1 - novel) * oracle(
        pairs, draws + 1, support, horizon - 1, price
    )
    return max(Fraction(0), novel - price + continuation)


def coefficients(pairs: int, draws: int, support: int, price: Fraction):
    result = []
    for path in PATHS:
        weight, state_support, state_draws = walk(pairs, draws, support, path)
        novel = Fraction(pairs - state_support, pairs + state_draws)
        result.append(weight * (novel - price))
    return tuple(result)


def regret(pairs: int, draws: int, support: int, price: Fraction, policy):
    return oracle(pairs, draws, support, 3, price) - sum(
        left * right
        for left, right in zip(
            coefficients(pairs, draws, support, price), policy, strict=True
        )
    )


def constraints(
    pairs: int, draws: int, states: tuple[int, ...], price: Fraction
):
    rows = []
    for index in range(7):
        lower = [Fraction(0)] * 8
        lower[index] = -1
        rows.append((tuple(lower), Fraction(0)))
        upper = [Fraction(0)] * 8
        upper[index] = 1
        rows.append((tuple(upper), Fraction(1)))
    t_lower = [Fraction(0)] * 8
    t_lower[7] = -1
    rows.append((tuple(t_lower), Fraction(0)))
    for child, parent in PARENTS:
        row = [Fraction(0)] * 8
        row[child] = 1
        row[parent] = -1
        rows.append((tuple(row), Fraction(0)))
    for support in states:
        row = tuple(
            -value for value in coefficients(pairs, draws, support, price)
        ) + (Fraction(-1),)
        rows.append((row, -oracle(pairs, draws, support, 3, price)))
    return tuple(rows)


def verify_lp(
    pairs: int,
    draws: int,
    price: Fraction,
    payload: dict[str, object],
) -> tuple[Fraction, ...]:
    rows = constraints(pairs, draws, tuple(payload["states"]), price)
    point = tuple(f(value) for value in payload["point"])
    basis = tuple(payload["basis_indices"])
    dual = tuple(f(value) for value in payload["dual"])
    optimum = f(payload["optimum"])
    need(len(point) == 8 and point[7] == optimum, "primal objective mismatch")
    need(len(basis) == len(dual) == 8, "certificate dimension mismatch")
    need(
        all(
            sum(a * x for a, x in zip(row, point, strict=True)) <= bound
            for row, bound in rows
        ),
        "primal infeasible",
    )
    need(
        all(
            sum(a * x for a, x in zip(rows[index][0], point, strict=True))
            == rows[index][1]
            for index in basis
        ),
        "inactive basis row",
    )
    need(all(value >= 0 for value in dual), "negative dual multiplier")
    objective = (Fraction(0),) * 7 + (Fraction(1),)
    for column in range(8):
        need(
            sum(
                dual[position] * rows[index][0][column]
                for position, index in enumerate(basis)
            )
            == -objective[column],
            "dual stationarity mismatch",
        )
    dual_value = -sum(
        dual[position] * rows[index][1]
        for position, index in enumerate(basis)
    )
    need(dual_value == optimum, "dual objective mismatch")
    return point


def execute(primary: dict[str, object]) -> dict[str, object]:
    cases = primary["cases"]
    need([case["pairs"] for case in cases] == list(range(7, 19)), "case set changed")
    sequences = {}
    active_sets = {}
    p16_violations = []
    for case in cases:
        pairs = case["pairs"]
        draws = pairs - 1
        lower, upper = 1, pairs - 1
        price = Fraction(1, 2 * pairs - 1)
        need(
            (case["draws"], case["lower"], case["upper"], f(case["price"]))
            == (draws, lower, upper, price),
            "family parameter mismatch",
        )
        retained = [lower, upper]
        selected_sequence = []
        first_objective = None
        terminal_point = None
        for iteration in case["iterations"]:
            need(iteration["retained_states"] == sorted(retained), "retained set mismatch")
            point = verify_lp(pairs, draws, price, iteration["certificate"])
            if first_objective is None:
                first_objective = point[7]
            omitted = []
            for support in range(lower, upper + 1):
                if support in retained:
                    continue
                violation = regret(pairs, draws, support, price, point[:7]) - point[7]
                omitted.append({"support": support, "violation": fs(violation)})
            need(omitted == iteration["omitted_violations"], "violation table mismatch")
            positive = [row for row in omitted if f(row["violation"]) > 0]
            if not positive:
                need(iteration["selected"] is None, "terminal iteration selected a state")
                need(iteration["maximizers"] == [], "terminal maximizers not empty")
                need(f(iteration["maximum_positive_violation"]) == 0, "terminal violation positive")
                terminal_point = point
                continue
            maximum = max(f(row["violation"]) for row in positive)
            maximizers = sorted(
                row["support"] for row in positive if f(row["violation"]) == maximum
            )
            selected = maximizers[0]
            need(f(iteration["maximum_positive_violation"]) == maximum, "maximum mismatch")
            need(iteration["maximizers"] == maximizers, "maximizer set mismatch")
            need(iteration["selected"] == selected, "lexicographic selection mismatch")
            selected_sequence.append(selected)
            if pairs == 16:
                p16_violations.append(maximum)
            retained.append(selected)
        need(terminal_point is not None, "trace lacks terminal certificate")
        need(selected_sequence == case["selected_sequence"], "sequence mismatch")
        need(len(selected_sequence) == case["addition_count"], "addition count mismatch")
        full_point = verify_lp(pairs, draws, price, case["full_certificate"])
        need(
            terminal_point == tuple(f(value) for value in case["terminal_certificate"]["point"]),
            "terminal certificate mismatch",
        )
        need(terminal_point[7] == full_point[7], "terminal/full objective mismatch")
        need(case["terminal_equals_full"] is True, "terminal equality flag false")
        need(f(case["endpoint_gap"]) == full_point[7] - first_objective, "gap mismatch")
        active = [
            support
            for support in range(lower, upper + 1)
            if regret(pairs, draws, support, price, full_point[:7]) == full_point[7]
        ]
        need(active == case["active_states"], "active set mismatch")
        need(
            case["transient_selected_states"]
            == [support for support in selected_sequence if support not in active],
            "transient-state mismatch",
        )
        k = (pairs - 4) // 3
        need(case["predicted_k"] == k, "predicted k mismatch")
        need(case["predicted_active_states"] == [k, k + 1, upper], "prediction encoding mismatch")
        chamber = all(value == 1 for value in full_point[:5]) and all(
            0 < value < 1 for value in full_point[5:7]
        )
        need(chamber == case["fractional_chamber"], "action chamber mismatch")
        sequences[pairs] = selected_sequence
        active_sets[pairs] = active

    need(sequences[13] == sequences[14] == sequences[15] == [4, 3], "first unseen block mismatch")
    need(sequences[16] == sequences[17] == sequences[18] == [5, 3, 4], "transient block mismatch")
    need(p16_violations == [Fraction(1976, 3391927), Fraction(4934934, 38123146985), Fraction(135437, 3676056043)], "P=16 violation sequence mismatch")
    summary = primary["summary"]
    need(summary["generic_exchange_returned_full_optimum"] is True, "generic theorem evidence failed")
    need(summary["all_unseen_endpoint_gaps_strict"] is True, "unseen gaps not strict")
    need(summary["unseen_active_staircase_supported"] is True, "active staircase failed")
    need(summary["unseen_two_addition_prediction_supported"] is False, "falsification missing")
    need(summary["sealed_holdouts_opened"] is False, "sealed holdout opened")
    return {
        "status": "PASS_INDEPENDENT_CONSTRAINT_GENERATION_AUDIT",
        "protocol_commit": primary["protocol_commit"],
        "cases_verified": len(cases),
        "prospective_cases_verified": 6,
        "selected_sequences": {str(key): value for key, value in sequences.items()},
        "active_supports": {str(key): value for key, value in active_sets.items()},
        "first_transient_constraint": {"pairs": 16, "state": 3},
        "production_imports": [],
        "sealed_holdouts_opened": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    primary = json.loads(args.primary.read_text(encoding="utf-8"))
    result = execute(primary)
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    print(
        json.dumps(
            {
                "status": result["status"],
                "sha256": hashlib.sha256(payload.encode()).hexdigest(),
            }
        )
    )


if __name__ == "__main__":
    main()
