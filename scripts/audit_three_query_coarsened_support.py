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


def fraction_string(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def walk(P: int, n: int, r: int, path: str):
    weight = Fraction(1)
    for symbol in path:
        novel = Fraction(P - r, P + n)
        if symbol == "N":
            weight *= novel
            r += 1
        else:
            weight *= 1 - novel
        n += 1
    return weight, r, n


def perfect(P: int, n: int, r: int, remaining: int, eta: Fraction) -> Fraction:
    if remaining == 0:
        return Fraction(0)
    novel = Fraction(P - r, P + n)
    continuation = novel * perfect(P, n + 1, r + 1, remaining - 1, eta)
    continuation += (1 - novel) * perfect(P, n + 1, r, remaining - 1, eta)
    return max(Fraction(0), novel - eta + continuation)


def coefficients(P: int, n: int, r: int, eta: Fraction):
    answer = []
    for path in PATHS:
        weight, state_r, state_n = walk(P, n, r, path)
        answer.append(weight * (Fraction(P - state_r, P + state_n) - eta))
    return tuple(answer)


def loss(P: int, n: int, r: int, eta: Fraction, policy) -> Fraction:
    return perfect(P, n, r, 3, eta) - sum(
        a * b for a, b in zip(coefficients(P, n, r, eta), policy, strict=True)
    )


def vertices():
    return tuple(
        tuple(Fraction(bit) for bit in bits)
        for bits in itertools.product((0, 1), repeat=7)
        if all(bits[child] <= bits[parent] for child, parent in PARENTS)
    )


VERTICES = vertices()
need(len(VERTICES) == 26, "wrong deterministic-policy count")


def endpoint_minima(P: int, n: int, lower: int, upper: int, eta: Fraction):
    pool = set(VERTICES)
    differences = {
        policy: loss(P, n, lower, eta, policy) - loss(P, n, upper, eta, policy)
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
    scored = tuple(
        (
            max(loss(P, n, lower, eta, policy), loss(P, n, upper, eta, policy)),
            policy,
        )
        for policy in pool
    )
    value = min(item[0] for item in scored)
    return value, tuple(policy for score, policy in scored if score == value)


def price_set(P: int, n: int, lower: int, upper: int):
    boundaries = {Fraction(0), Fraction(1)}
    for r in range(lower, upper + 1):
        for path in PATHS:
            probability, state_r, state_n = walk(P, n, r, path)
            if probability:
                boundaries.add(Fraction(P - state_r, P + state_n))
    ordered = sorted(boundaries)
    boundaries.update((a + b) / 2 for a, b in zip(ordered, ordered[1:]))
    return tuple(sorted(boundaries))


def constraints(P: int, n: int, states: tuple[int, ...], eta: Fraction):
    rows = []
    for index in range(7):
        lower = [Fraction(0)] * 8
        lower[index] = -1
        rows.append((tuple(lower), Fraction(0)))
        upper = [Fraction(0)] * 8
        upper[index] = 1
        rows.append((tuple(upper), Fraction(1)))
    trow = [Fraction(0)] * 8
    trow[7] = -1
    rows.append((tuple(trow), Fraction(0)))
    for child, parent in PARENTS:
        row = [Fraction(0)] * 8
        row[child] = 1
        row[parent] = -1
        rows.append((tuple(row), Fraction(0)))
    for r in states:
        row = tuple(-value for value in coefficients(P, n, r, eta)) + (Fraction(-1),)
        rows.append((row, -perfect(P, n, r, 3, eta)))
    return tuple(rows)


def verify_lp(P: int, n: int, eta: Fraction, payload: dict):
    states = tuple(payload["states"])
    rows = constraints(P, n, states, eta)
    point = tuple(f(value) for value in payload["point"])
    basis = tuple(payload["basis_indices"])
    dual = tuple(f(value) for value in payload["dual"])
    optimum = f(payload["optimum"])
    need(len(point) == 8 and point[7] == optimum, "primal objective mismatch")
    need(len(basis) == len(dual) == 8, "certificate dimension mismatch")
    need(
        all(sum(a * x for a, x in zip(row, point, strict=True)) <= bound for row, bound in rows),
        "primal infeasible",
    )
    need(
        all(
            sum(a * x for a, x in zip(rows[index][0], point, strict=True))
            == rows[index][1]
            for index in basis
        ),
        "basis not active",
    )
    need(all(value >= 0 for value in dual), "negative dual multiplier")
    objective = (Fraction(0),) * 7 + (Fraction(1),)
    for column in range(8):
        need(
            sum(dual[k] * rows[index][0][column] for k, index in enumerate(basis))
            == -objective[column],
            "dual stationarity mismatch",
        )
    dual_value = -sum(dual[k] * rows[index][1] for k, index in enumerate(basis))
    need(dual_value == optimum, "dual objective mismatch")


def execute(primary: dict):
    witness = primary["witness"]
    P = witness["pairs"]
    n = witness["draws"]
    lower = witness["lower"]
    upper = witness["upper"]
    eta = f(witness["price"])
    need((P, n, lower, upper, eta) == (7, 6, 1, 6, Fraction(1, 13)), "unexpected witness")

    cases = 0
    intervals = 0
    digest = hashlib.sha256()
    found = None
    for test_P in range(2, 11):
        for test_n in range(9):
            maximum = 0 if test_n == 0 else min(test_P, test_n)
            for width in range(2, maximum):
                for test_lower in range(1, maximum - width + 1):
                    test_upper = test_lower + width
                    intervals += 1
                    for test_eta in price_set(test_P, test_n, test_lower, test_upper):
                        cases += 1
                        value, policies = endpoint_minima(
                            test_P, test_n, test_lower, test_upper, test_eta
                        )
                        feasible = next(
                            (
                                policy
                                for policy in policies
                                if max(
                                    loss(test_P, test_n, r, test_eta, policy)
                                    for r in range(test_lower, test_upper + 1)
                                )
                                <= value
                            ),
                            None,
                        )
                        if feasible is None:
                            found = (test_P, test_n, test_lower, test_upper, test_eta)
                            break
                        digest.update(
                            (
                                f"{test_P},{test_n},{test_lower},{test_upper},{test_eta},"
                                f"{value},{','.join(map(str, feasible))}\n"
                            ).encode()
                        )
                    if found:
                        break
                if found:
                    break
            if found:
                break
        if found:
            break
    need(found == (P, n, lower, upper, eta), "lexicographic witness mismatch")
    need(cases == primary["opened_cases"] == 2652, "opened-case count mismatch")
    need(intervals == primary["opened_intervals"] == 110, "interval count mismatch")
    need(
        digest.hexdigest() == primary["preceding_certificate_digest"],
        "preceding-certificate digest mismatch",
    )

    endpoint_value, endpoint_policies = endpoint_minima(P, n, lower, upper, eta)
    need(endpoint_value == f(witness["endpoint"]["optimum"]), "endpoint optimum mismatch")
    need(
        not any(
            max(loss(P, n, r, eta, policy) for r in range(lower, upper + 1))
            <= endpoint_value
            for policy in endpoint_policies
        ),
        "endpoint policy unexpectedly transfers",
    )
    verify_lp(P, n, eta, witness["endpoint"])
    verify_lp(P, n, eta, witness["full"])
    endpoint = f(witness["endpoint"]["optimum"])
    full = f(witness["full"]["optimum"])
    need(full - endpoint == f(witness["gap"]) == Fraction(63, 13_785_200), "gap mismatch")

    return {
        "status": "PASS_INDEPENDENT_COUNTEREXAMPLE_AUDIT",
        "witness": [P, n, lower, upper, fraction_string(eta)],
        "opened_cases": cases,
        "opened_intervals": intervals,
        "endpoint_optimum": fraction_string(endpoint),
        "full_optimum": fraction_string(full),
        "strict_gap": fraction_string(full - endpoint),
        "preceding_certificate_digest": digest.hexdigest(),
        "production_imports": [],
        "sealed_holdouts_opened": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    primary = json.loads(args.primary.read_text())
    result = execute(primary)
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload)
    print(json.dumps({"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()}))


if __name__ == "__main__":
    main()
