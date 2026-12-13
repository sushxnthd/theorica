from __future__ import annotations

import argparse
import hashlib
import itertools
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


def vertices():
    result = tuple(
        tuple(Fraction(bit) for bit in bits)
        for bits in itertools.product((0, 1), repeat=7)
        if all(bits[child] <= bits[parent] for child, parent in PARENTS)
    )
    need(len(result) == 26, "wrong deterministic-policy count")
    return result


VERTICES = vertices()


def endpoint_minimum(
    pairs: int, draws: int, lower: int, upper: int, price: Fraction
):
    pool = set(VERTICES)
    differences = {
        policy: regret(pairs, draws, lower, price, policy)
        - regret(pairs, draws, upper, price, policy)
        for policy in VERTICES
    }
    for first, second in itertools.combinations(VERTICES, 2):
        change = differences[second] - differences[first]
        if not change:
            continue
        amount = -differences[first] / change
        if 0 <= amount <= 1:
            pool.add(
                tuple(
                    left + amount * (right - left)
                    for left, right in zip(first, second, strict=True)
                )
            )
    return min(
        max(
            regret(pairs, draws, lower, price, policy),
            regret(pairs, draws, upper, price, policy),
        )
        for policy in pool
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
    need([case["pairs"] for case in cases] == list(range(6, 13)), "case set changed")
    active_by_pairs = {}
    gaps = {}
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
        endpoint_point = verify_lp(pairs, draws, price, case["endpoint"])
        full_point = verify_lp(pairs, draws, price, case["full"])
        need(
            f(case["endpoint"]["optimum"])
            == endpoint_minimum(pairs, draws, lower, upper, price),
            "endpoint exhaustive minimum mismatch",
        )
        gap = full_point[7] - endpoint_point[7]
        need(gap == f(case["gap"]), "gap mismatch")
        gaps[pairs] = gap
        rows = []
        active = []
        for support in range(lower, upper + 1):
            value = regret(pairs, draws, support, price, full_point[:7])
            slack = full_point[7] - value
            rows.append({"support": support, "regret": fs(value), "slack": fs(slack)})
            if slack == 0:
                active.append(support)
        need(rows == case["full_regrets"], "regret table mismatch")
        need(active == case["active_states"], "active set mismatch")
        active_by_pairs[pairs] = active
        chamber = all(value == 1 for value in full_point[:5]) and all(
            0 < value < 1 for value in full_point[5:7]
        )
        need(chamber == case["fractional_chamber"], "action chamber mismatch")
        if case["endpoint_transfer"]:
            policy = tuple(f(value) for value in case["transfer_policy"])
            need(
                max(
                    regret(pairs, draws, support, price, policy)
                    for support in range(lower, upper + 1)
                )
                <= endpoint_point[7],
                "claimed transfer policy fails",
            )
        else:
            need(gap > 0, "non-transfer case lacks strict gap")

    expected_active = {
        6: [1, 5],
        7: [1, 2, 6],
        8: [1, 2, 7],
        9: [1, 2, 8],
        10: [2, 3, 9],
        11: [2, 3, 10],
        12: [2, 3, 11],
    }
    need(active_by_pairs == expected_active, "unexpected active-support staircase")
    need(gaps[6] == 0 and all(gaps[pairs] > 0 for pairs in range(7, 13)), "threshold mismatch")

    diagnostics = {}
    for record in primary["transition_diagnostics"]:
        pairs = record["pairs"]
        states = tuple(record["states"])
        price = Fraction(1, 2 * pairs - 1)
        point = verify_lp(pairs, pairs - 1, price, record["certificate"])
        slacks = {
            str(support): fs(
                point[7]
                - regret(pairs, pairs - 1, support, price, point[:7])
            )
            for support in range(1, pairs)
        }
        need(slacks == record["full_state_slacks"], "diagnostic slack mismatch")
        feasible = all(f(value) >= 0 for value in slacks.values())
        need(feasible == record["full_feasible"], "diagnostic feasibility mismatch")
        diagnostics[(pairs, states)] = {key: f(value) for key, value in slacks.items()}

    need(diagnostics[(9, (1, 2, 8))]["3"] == Fraction(74454, 101851267), "P=9 old-chamber margin mismatch")
    need(diagnostics[(9, (2, 3, 8))]["1"] == Fraction(-1390, 329137), "P=9 new-chamber violation mismatch")
    need(diagnostics[(10, (1, 2, 9))]["3"] == Fraction(-15, 99617), "P=10 old-chamber violation mismatch")
    need(diagnostics[(10, (2, 3, 9))]["1"] == Fraction(105894, 213825563), "P=10 new-chamber margin mismatch")

    summary = primary["summary"]
    need(summary["transfer_threshold_supported"] is True, "threshold summary mismatch")
    need(summary["all_unseen_strict_gaps"] is True, "unseen gap summary mismatch")
    need(summary["all_unseen_same_action_chamber"] is True, "chamber summary mismatch")
    need(summary["predicted_active_support_rule_supported"] is False, "falsification missing")
    need(summary["sealed_holdouts_opened"] is False, "sealed holdout opened")
    return {
        "status": "PASS_INDEPENDENT_FALSIFICATION_AUDIT",
        "protocol_commit": primary["protocol_commit"],
        "cases_verified": len(cases),
        "prospective_cases_verified": 5,
        "active_supports": {str(key): value for key, value in active_by_pairs.items()},
        "first_transition": "P=9->{1,2,8}; P=10->{2,3,9}",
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
