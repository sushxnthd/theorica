from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from functools import lru_cache
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


HISTORIES = ("", "N", "R", "NN", "NR", "RN", "RR")
ANCESTRY = ((1, 0), (2, 0), (3, 1), (4, 1), (5, 2), (6, 2))


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def parse_fraction(value: str) -> Fraction:
    return Fraction(value)


@lru_cache(maxsize=None)
def oracle(
    pairs: int, draws: int, support: int, horizon: int, price: Fraction
) -> Fraction:
    if horizon == 0:
        return Fraction(0)
    probability = Fraction(pairs - support, pairs + draws)
    continuation = (
        probability * oracle(pairs, draws + 1, support + 1, horizon - 1, price)
        + (1 - probability)
        * oracle(pairs, draws + 1, support, horizon - 1, price)
    )
    return max(Fraction(0), probability - price + continuation)


def history_probability_and_state(
    pairs: int, draws: int, support: int, history: str
) -> tuple[Fraction, int, int]:
    probability = Fraction(1)
    current_support = support
    current_draws = draws
    for outcome in history:
        novel = Fraction(pairs - current_support, pairs + current_draws)
        if outcome == "N":
            probability *= novel
            current_support += 1
        else:
            probability *= 1 - novel
        current_draws += 1
    return probability, current_support, current_draws


def policy_coefficients(
    pairs: int, draws: int, support: int, price: Fraction
) -> tuple[Fraction, ...]:
    coefficients = []
    for history in HISTORIES:
        probability, current_support, current_draws = history_probability_and_state(
            pairs, draws, support, history
        )
        gain = Fraction(pairs - current_support, pairs + current_draws) - price
        coefficients.append(probability * gain)
    return tuple(coefficients)


def regret(
    pairs: int,
    draws: int,
    support: int,
    price: Fraction,
    policy: tuple[Fraction, ...],
) -> Fraction:
    coefficients = policy_coefficients(pairs, draws, support, price)
    return oracle(pairs, draws, support, 3, price) - sum(
        coefficient * action
        for coefficient, action in zip(coefficients, policy, strict=True)
    )


def deterministic_policies() -> tuple[tuple[Fraction, ...], ...]:
    policies = []
    for bits in itertools.product((0, 1), repeat=7):
        if all(bits[child] <= bits[parent] for child, parent in ANCESTRY):
            policies.append(tuple(Fraction(bit) for bit in bits))
    require(len(policies) == 26, "depth-three order polytope must have 26 vertices")
    return tuple(policies)


POLICIES = deterministic_policies()


def endpoint_candidates(
    pairs: int, draws: int, lower: int, upper: int, price: Fraction
) -> tuple[Fraction, tuple[tuple[Fraction, ...], ...]]:
    def losses(policy: tuple[Fraction, ...]) -> tuple[Fraction, Fraction]:
        return (
            regret(pairs, draws, lower, price, policy),
            regret(pairs, draws, upper, price, policy),
        )

    candidates = set(POLICIES)
    vertex_losses = {policy: losses(policy) for policy in POLICIES}
    for left, right in itertools.combinations(POLICIES, 2):
        left_difference = vertex_losses[left][0] - vertex_losses[left][1]
        right_difference = vertex_losses[right][0] - vertex_losses[right][1]
        slope = right_difference - left_difference
        if not slope:
            continue
        mixture = -left_difference / slope
        if 0 <= mixture <= 1:
            candidates.add(
                tuple(
                    a + mixture * (b - a)
                    for a, b in zip(left, right, strict=True)
                )
            )
    scored = tuple(
        (max(losses(policy)), policy)
        for policy in candidates
    )
    optimum = min(value for value, _ in scored)
    return optimum, tuple(policy for value, policy in scored if value == optimum)


def endpoint_transfer_certificate(
    pairs: int, draws: int, lower: int, upper: int, price: Fraction
) -> tuple[Fraction, tuple[Fraction, ...]] | None:
    optimum, candidates = endpoint_candidates(pairs, draws, lower, upper, price)
    for policy in candidates:
        if max(
            regret(pairs, draws, support, price, policy)
            for support in range(lower, upper + 1)
        ) <= optimum:
            return optimum, policy
    return None


def lp_rows(
    pairs: int,
    draws: int,
    states: tuple[int, ...],
    price: Fraction,
) -> list[tuple[tuple[Fraction, ...], Fraction, str]]:
    rows: list[tuple[tuple[Fraction, ...], Fraction, str]] = []
    for index, history in enumerate(HISTORIES):
        lower = [Fraction(0)] * 8
        lower[index] = Fraction(-1)
        rows.append((tuple(lower), Fraction(0), f"x_{history or '0'}>=0"))
        upper = [Fraction(0)] * 8
        upper[index] = Fraction(1)
        rows.append((tuple(upper), Fraction(1), f"x_{history or '0'}<=1"))
    t_lower = [Fraction(0)] * 8
    t_lower[7] = Fraction(-1)
    rows.append((tuple(t_lower), Fraction(0), "t>=0"))
    for child, parent in ANCESTRY:
        coefficients = [Fraction(0)] * 8
        coefficients[child] = Fraction(1)
        coefficients[parent] = Fraction(-1)
        rows.append(
            (
                tuple(coefficients),
                Fraction(0),
                f"x_{HISTORIES[child]}<=x_{HISTORIES[parent] or '0'}",
            )
        )
    for support in states:
        coefficients = policy_coefficients(pairs, draws, support, price)
        rows.append(
            (
                tuple(-value for value in coefficients) + (Fraction(-1),),
                -oracle(pairs, draws, support, 3, price),
                f"r={support}",
            )
        )
    return rows


def solve_square(
    matrix: tuple[tuple[Fraction, ...], ...], target: tuple[Fraction, ...]
) -> tuple[Fraction, ...] | None:
    size = len(target)
    augmented = [list(matrix[row]) + [target[row]] for row in range(size)]
    for column in range(size):
        pivot = next(
            (row for row in range(column, size) if augmented[row][column]), None
        )
        if pivot is None:
            return None
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        augmented[column] = [value / divisor for value in augmented[column]]
        for row in range(size):
            if row == column or not augmented[row][column]:
                continue
            factor = augmented[row][column]
            augmented[row] = [
                value - factor * pivot_value
                for value, pivot_value in zip(
                    augmented[row], augmented[column], strict=True
                )
            ]
    return tuple(augmented[row][-1] for row in range(size))


def exact_lp_certificate(
    pairs: int,
    draws: int,
    states: tuple[int, ...],
    price: Fraction,
) -> dict[str, object]:
    rows = lp_rows(pairs, draws, states, price)
    float_a = np.array([[float(value) for value in row] for row, _, _ in rows])
    float_b = np.array([float(bound) for _, bound, _ in rows])
    nomination = linprog(
        [0.0] * 7 + [1.0],
        A_ub=float_a,
        b_ub=float_b,
        bounds=[(None, None)] * 8,
        method="highs",
    )
    require(nomination.success, f"active-set nomination failed: {nomination.message}")
    active = tuple(
        index
        for index in range(len(rows))
        if abs(float_a[index] @ nomination.x - float_b[index]) < 2e-7
    )
    objective = (Fraction(0),) * 7 + (Fraction(1),)
    for basis_indices in itertools.combinations(active, 8):
        matrix = tuple(rows[index][0] for index in basis_indices)
        target = tuple(rows[index][1] for index in basis_indices)
        point = solve_square(matrix, target)
        if point is None:
            continue
        if any(
            sum(value * coordinate for value, coordinate in zip(row, point, strict=True))
            > bound
            for row, bound, _ in rows
        ):
            continue
        transpose = tuple(
            tuple(matrix[row][column] for row in range(8))
            for column in range(8)
        )
        dual = solve_square(transpose, tuple(-value for value in objective))
        if dual is None or any(value < 0 for value in dual):
            continue
        dual_value = -sum(
            multiplier * bound
            for multiplier, bound in zip(dual, target, strict=True)
        )
        if dual_value != point[7]:
            continue
        return {
            "states": list(states),
            "optimum": fs(point[7]),
            "point": [fs(value) for value in point],
            "basis_indices": list(basis_indices),
            "basis_names": [rows[index][2] for index in basis_indices],
            "dual": [fs(value) for value in dual],
        }
    raise VerificationError("no exact primal/dual certificate recovered")


def price_grid(
    pairs: int, draws: int, lower: int, upper: int
) -> tuple[Fraction, ...]:
    thresholds = {Fraction(0), Fraction(1)}
    for support in range(lower, upper + 1):
        for history in HISTORIES:
            probability, current_support, current_draws = history_probability_and_state(
                pairs, draws, support, history
            )
            if probability > 0:
                thresholds.add(
                    Fraction(pairs - current_support, pairs + current_draws)
                )
    ordered = sorted(thresholds)
    thresholds.update(
        (left + right) / 2 for left, right in zip(ordered, ordered[1:])
    )
    return tuple(sorted(thresholds))


def describe_regrets(
    pairs: int,
    draws: int,
    lower: int,
    upper: int,
    price: Fraction,
    point: list[str],
) -> list[dict[str, object]]:
    policy = tuple(parse_fraction(value) for value in point[:7])
    return [
        {
            "support": support,
            "oracle": fs(oracle(pairs, draws, support, 3, price)),
            "regret": fs(regret(pairs, draws, support, price, policy)),
        }
        for support in range(lower, upper + 1)
    ]


def run() -> dict[str, object]:
    opened_cases = 0
    opened_intervals = 0
    transfer_digest = hashlib.sha256()
    for pairs in range(2, 11):
        for draws in range(9):
            maximum = 0 if draws == 0 else min(pairs, draws)
            for width in range(2, maximum):
                for lower in range(1, maximum - width + 1):
                    upper = lower + width
                    opened_intervals += 1
                    for price in price_grid(pairs, draws, lower, upper):
                        opened_cases += 1
                        certificate = endpoint_transfer_certificate(
                            pairs, draws, lower, upper, price
                        )
                        if certificate is not None:
                            optimum, policy = certificate
                            transfer_digest.update(
                                (
                                    f"{pairs},{draws},{lower},{upper},{price},"
                                    f"{optimum},{','.join(map(str, policy))}\n"
                                ).encode()
                            )
                            continue
                        endpoint = exact_lp_certificate(
                            pairs, draws, (lower, upper), price
                        )
                        full = exact_lp_certificate(
                            pairs, draws, tuple(range(lower, upper + 1)), price
                        )
                        endpoint_value = parse_fraction(endpoint["optimum"])
                        full_value = parse_fraction(full["optimum"])
                        require(
                            full_value > endpoint_value,
                            "missing transfer certificate without strict optimum gap",
                        )
                        witness = {
                            "pairs": pairs,
                            "draws": draws,
                            "lower": lower,
                            "upper": upper,
                            "width": width,
                            "price": fs(price),
                            "endpoint": endpoint,
                            "full": full,
                            "gap": fs(full_value - endpoint_value),
                            "endpoint_regrets": describe_regrets(
                                pairs, draws, lower, upper, price, endpoint["point"]
                            ),
                            "full_regrets": describe_regrets(
                                pairs, draws, lower, upper, price, full["point"]
                            ),
                        }
                        return {
                            "status": "COUNTEREXAMPLE",
                            "opened_intervals": opened_intervals,
                            "opened_cases": opened_cases,
                            "preceding_transfer_cases": opened_cases - 1,
                            "preceding_certificate_digest": transfer_digest.hexdigest(),
                            "sealed_holdouts_opened": False,
                            "witness": witness,
                        }
    return {
        "status": "OPENED_GRID_TRANSFERRED",
        "opened_intervals": opened_intervals,
        "opened_cases": opened_cases,
        "preceding_certificate_digest": transfer_digest.hexdigest(),
        "sealed_holdouts_opened": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload)
    print(
        json.dumps(
            {
                "status": result["status"],
                "opened_intervals": result["opened_intervals"],
                "opened_cases": result["opened_cases"],
                "sha256": hashlib.sha256(payload.encode()).hexdigest(),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
