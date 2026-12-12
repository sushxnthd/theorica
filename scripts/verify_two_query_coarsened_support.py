from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def state_row(pairs: int, draws: int, support: int, eta: Fraction) -> tuple[Fraction, ...]:
    denominator = pairs + draws
    probability = Fraction(pairs - support, denominator)
    gain0 = probability - eta
    gain_novel = Fraction(pairs - support - 1, denominator + 1) - eta
    gain_repeat = Fraction(pairs - support, denominator + 1) - eta
    oracle = max(
        Fraction(0),
        gain0
        + probability * max(Fraction(0), gain_novel)
        + (1 - probability) * max(Fraction(0), gain_repeat),
    )
    return gain0, probability * gain_novel, (1 - probability) * gain_repeat, oracle


def constraints(
    pairs: int, draws: int, states: tuple[int, ...], eta: Fraction
) -> list[tuple[tuple[Fraction, ...], Fraction, str]]:
    rows = [
        ((-1, 0, 0, 0), Fraction(0), "x>=0"),
        ((1, 0, 0, 0), Fraction(1), "x<=1"),
        ((0, -1, 0, 0), Fraction(0), "y>=0"),
        ((-1, 1, 0, 0), Fraction(0), "y<=x"),
        ((0, 0, -1, 0), Fraction(0), "z>=0"),
        ((-1, 0, 1, 0), Fraction(0), "z<=x"),
        ((0, 0, 0, -1), Fraction(0), "t>=0"),
    ]
    result = [(tuple(Fraction(v) for v in row), bound, name) for row, bound, name in rows]
    for support in states:
        a, b, c, oracle = state_row(pairs, draws, support, eta)
        result.append(((-a, -b, -c, Fraction(-1)), -oracle, f"r={support}"))
    return result


def solve_equalities(rows: tuple[tuple[tuple[Fraction, ...], Fraction, str], ...]):
    matrix = [list(coefficients) + [bound] for coefficients, bound, _ in rows]
    size = 4
    for column in range(size):
        pivot = next((index for index in range(column, size) if matrix[index][column]), None)
        if pivot is None:
            return None
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        divisor = matrix[column][column]
        matrix[column] = [value / divisor for value in matrix[column]]
        for index in range(size):
            if index == column or not matrix[index][column]:
                continue
            factor = matrix[index][column]
            matrix[index] = [
                left - factor * right
                for left, right in zip(matrix[index], matrix[column], strict=True)
            ]
    return tuple(matrix[index][-1] for index in range(size))


def feasible(point: tuple[Fraction, ...], rows) -> bool:
    return all(
        sum(coefficient * value for coefficient, value in zip(coefficients, point, strict=True))
        <= bound
        for coefficients, bound, _ in rows
    )


def vertices(rows) -> list[tuple[tuple[Fraction, ...], tuple[str, ...]]]:
    found = {}
    for active in itertools.combinations(rows, 4):
        point = solve_equalities(active)
        if point is not None and feasible(point, rows):
            found.setdefault(point, tuple(item[2] for item in active))
    return sorted(found.items())


def solve(rows):
    points = vertices(rows)
    require(points, "linear program has no vertex")
    optimum = min(point[3] for point, _ in points)
    return optimum, [(point, active) for point, active in points if point[3] == optimum]


def endpoint_regret(row: tuple[Fraction, ...], point: tuple[Fraction, ...]) -> Fraction:
    a, b, c, oracle = row
    return oracle - a * point[0] - b * point[1] - c * point[2]


def solve_endpoints(
    left: tuple[Fraction, ...], right: tuple[Fraction, ...]
) -> tuple[Fraction, list[tuple[tuple[Fraction, ...], tuple[str, ...]]]]:
    apex = (Fraction(0), Fraction(0), Fraction(0))
    base = tuple(
        (Fraction(1), Fraction(y), Fraction(z))
        for y, z in ((0, 0), (1, 0), (0, 1), (1, 1))
    )
    edges = [(apex, vertex) for vertex in base]
    edges += [(base[0], base[1]), (base[0], base[2]), (base[1], base[3]), (base[2], base[3])]
    candidates = {apex, *base}
    for start, end in edges:
        left_start = endpoint_regret(left, start)
        right_start = endpoint_regret(right, start)
        left_delta = endpoint_regret(left, end) - left_start
        right_delta = endpoint_regret(right, end) - right_start
        divisor = left_delta - right_delta
        if not divisor:
            continue
        mixture = (right_start - left_start) / divisor
        if 0 <= mixture <= 1:
            candidates.add(tuple(
                initial + mixture * (final - initial)
                for initial, final in zip(start, end, strict=True)
            ))
    scored = []
    for point3 in candidates:
        value = max(endpoint_regret(left, point3), endpoint_regret(right, point3))
        scored.append((value, point3 + (value,)))
    optimum = min(value for value, _ in scored)
    solutions = [
        (point, ("endpoint-envelope",))
        for value, point in scored
        if value == optimum
    ]
    return optimum, solutions


def price_grid(pairs: int, draws: int, lower: int, upper: int) -> tuple[Fraction, ...]:
    values = {Fraction(0), Fraction(1)}
    for support in range(lower, upper + 1):
        denominator = pairs + draws
        for numerator, divisor in (
            (pairs - support, denominator),
            (pairs - support, denominator + 1),
            (pairs - support - 1, denominator + 1),
        ):
            if 0 <= numerator <= divisor:
                values.add(Fraction(numerator, divisor))
    ordered = sorted(values)
    values.update((left + right) / 2 for left, right in zip(ordered, ordered[1:]))
    return tuple(sorted(values))


def check_case(pairs: int, draws: int, lower: int, upper: int, eta: Fraction):
    full_rows = constraints(pairs, draws, tuple(range(lower, upper + 1)), eta)
    endpoint_value, endpoint_solutions = solve_endpoints(
        state_row(pairs, draws, lower, eta),
        state_row(pairs, draws, upper, eta),
    )
    certificates = [
        (point, active)
        for point, active in endpoint_solutions
        if feasible(point, full_rows)
    ]
    if certificates:
        point, active = certificates[0]
        regrets = []
        for support in range(lower, upper + 1):
            a, b, c, oracle = state_row(pairs, draws, support, eta)
            regrets.append(oracle - a * point[0] - b * point[1] - c * point[2])
        require(max(regrets) == endpoint_value, "certificate regret mismatch")
        return {
            "transfer": True,
            "optimum": fs(endpoint_value),
            "point": [fs(value) for value in point],
            "active": list(active),
            "regrets": [fs(value) for value in regrets],
        }
    full_value, full_solutions = solve(full_rows)
    require(full_value > endpoint_value, "endpoint optimum missing without strict value gap")
    point, active = full_solutions[0]
    return {
        "transfer": False,
        "endpoint_optimum": fs(endpoint_value),
        "full_optimum": fs(full_value),
        "point": [fs(value) for value in point],
        "active": list(active),
    }


def run() -> dict[str, object]:
    cases = 0
    intervals = 0
    first_certificate = None
    last_certificate = None
    for pairs in range(2, 17):
        for draws in range(13):
            maximum = min(pairs, draws)
            for width in range(2, maximum + 1):
                for lower in range(maximum - width + 1):
                    upper = lower + width
                    intervals += 1
                    for eta in price_grid(pairs, draws, lower, upper):
                        result = check_case(pairs, draws, lower, upper, eta)
                        cases += 1
                        descriptor = {
                            "pairs": pairs,
                            "draws": draws,
                            "lower": lower,
                            "upper": upper,
                            "eta": fs(eta),
                            **result,
                        }
                        if not result["transfer"]:
                            return {
                                "status": "COUNTEREXAMPLE",
                                "opened_intervals": intervals,
                                "opened_cases": cases,
                                "witness": descriptor,
                            }
                        if first_certificate is None:
                            first_certificate = descriptor
                        last_certificate = descriptor

    sealed = []
    for pairs, draws, lower, upper in (
        (31, 17, 0, 17),
        (257, 40, 7, 39),
        (65_537, 40, 0, 40),
        (439_243_762_050_048, 4, 0, 4),
    ):
        for eta in price_grid(pairs, draws, lower, upper):
            result = check_case(pairs, draws, lower, upper, eta)
            require(result["transfer"], "sealed endpoint-transfer failure")
            sealed.append({
                "pairs": pairs,
                "draws": draws,
                "lower": lower,
                "upper": upper,
                "eta": fs(eta),
                "optimum": result["optimum"],
            })
    return {
        "status": "PASS_BOUNDED_TRANSFER",
        "opened_intervals": intervals,
        "opened_cases": cases,
        "sealed_cases": len(sealed),
        "first_certificate": first_certificate,
        "last_certificate": last_certificate,
        "sealed": sealed,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload)
    print(json.dumps({
        "status": result["status"],
        "opened_intervals": result["opened_intervals"],
        "opened_cases": result["opened_cases"],
        "sealed_cases": result.get("sealed_cases", 0),
        "sha256": hashlib.sha256(payload.encode()).hexdigest(),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
