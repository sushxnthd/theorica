from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
from functools import lru_cache
from fractions import Fraction
from pathlib import Path


EXPECTED_PROTOCOL = "66bac93f646c8588cae2ac006791e51f6054ecd7"
EXPECTED_PAIRS = tuple(range(247, 253))
EXPECTED_OFFSETS = tuple(range(-12, 13))
HISTORIES = ("", "N", "R", "NN", "NR", "RN", "RR")
ANCESTRY = ((1, 0), (2, 0), (3, 1), (4, 1), (5, 2), (6, 2))


class AuditError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


@lru_cache(maxsize=None)
def oracle(pairs: int, draws: int, support: int, horizon: int, price: Fraction) -> Fraction:
    if horizon == 0:
        return Fraction(0)
    probability = Fraction(pairs - support, pairs + draws)
    continuation = (
        probability * oracle(pairs, draws + 1, support + 1, horizon - 1, price)
        + (1 - probability) * oracle(pairs, draws + 1, support, horizon - 1, price)
    )
    return max(Fraction(0), probability - price + continuation)


def history_state(pairs: int, draws: int, support: int, history: str) -> tuple[Fraction, int, int]:
    probability = Fraction(1)
    current_support = support
    current_draws = draws
    for outcome in history:
        novel = Fraction(pairs - current_support, pairs + current_draws)
        probability *= novel if outcome == "N" else 1 - novel
        current_support += outcome == "N"
        current_draws += 1
    return probability, current_support, current_draws


def policy_coefficients(pairs: int, draws: int, support: int, price: Fraction) -> tuple[Fraction, ...]:
    values = []
    for history in HISTORIES:
        probability, current_support, current_draws = history_state(pairs, draws, support, history)
        gain = Fraction(pairs - current_support, pairs + current_draws) - price
        values.append(probability * gain)
    return tuple(values)


def regret(pairs: int, draws: int, support: int, price: Fraction, policy: tuple[Fraction, ...]) -> Fraction:
    return oracle(pairs, draws, support, 3, price) - sum(
        coefficient * action
        for coefficient, action in zip(policy_coefficients(pairs, draws, support, price), policy, strict=True)
    )


def lp_rows(pairs: int, draws: int, states: tuple[int, ...], price: Fraction):
    rows = []
    for index, history in enumerate(HISTORIES):
        lower = [Fraction(0)] * 8
        lower[index] = -1
        rows.append((tuple(lower), Fraction(0), f"x_{history or '0'}>=0"))
        upper = [Fraction(0)] * 8
        upper[index] = 1
        rows.append((tuple(upper), Fraction(1), f"x_{history or '0'}<=1"))
    t_lower = [Fraction(0)] * 8
    t_lower[7] = -1
    rows.append((tuple(t_lower), Fraction(0), "t>=0"))
    for child, parent in ANCESTRY:
        coefficients = [Fraction(0)] * 8
        coefficients[child] = 1
        coefficients[parent] = -1
        rows.append((tuple(coefficients), Fraction(0), "ancestry"))
    for support in states:
        coefficients = policy_coefficients(pairs, draws, support, price)
        rows.append((tuple(-value for value in coefficients) + (Fraction(-1),), -oracle(pairs, draws, support, 3, price), f"r={support}"))
    return rows


def coefficients(residue: int, m: int) -> tuple[int, int, int]:
    if residue == 0:
        return (648*m**4-324*m**3+378*m**2-75*m+3, 3456*m**5-3240*m**4+828*m**3+470*m**2-59*m+3, -1944*m**6+3996*m**5-2754*m**4+681*m**3+12*m**2+9*m)
    if residue == 1:
        return (648*m**4+972*m**3+702*m**2+201*m+18, 3456*m**5+1944*m**4+396*m**3+538*m**2+289*m+42, -1944*m**6-1188*m**5-270*m**4-219*m**3-117*m**2-18*m)
    return (648*m**4+1620*m**3+1782*m**2+927*m+180, 3456*m**5+7992*m**4+7236*m**3+3690*m**2+1299*m+248, -1944*m**6-4428*m**5-3942*m**4-1857*m**3-555*m**2-94*m)


def predicted(pairs: int, offset: int) -> tuple[int, int]:
    m, residue = divmod(pairs, 3)
    first = m - 1 if residue == 0 else m
    if offset <= -2:
        return first, first - 1 if residue == 1 else first + 1
    if offset >= 0:
        return 2, 3
    a, b, c = coefficients(residue, m)
    root = math.isqrt(b*b-4*a*c)
    require(root * root != b*b-4*a*c, "radical tie")
    return first, (-b + root) // (2*a) + 1


def validate_certificate(pairs: int, price: Fraction, stage: dict[str, object]) -> None:
    retained = tuple(int(value) for value in stage["retained"])
    certificate = stage["certificate"]
    rows = lp_rows(pairs, pairs - 1, retained, price)
    point = tuple(Fraction(value) for value in certificate["point"])
    require(Fraction(certificate["optimum"]) == point[7], "objective")
    require(all(sum(a*x for a, x in zip(row, point, strict=True)) <= bound for row, bound, _ in rows), "primal")
    basis = tuple(int(value) for value in certificate["basis_indices"])
    dual = tuple(Fraction(value) for value in certificate["dual"])
    require(len(point) == len(basis) == len(dual) == 8, "dimension")
    matrix = tuple(rows[index][0] for index in basis)
    target = tuple(rows[index][1] for index in basis)
    require(all(sum(a*x for a, x in zip(row, point, strict=True)) == bound for row, bound in zip(matrix, target, strict=True)), "basis")
    require(all(value >= 0 for value in dual), "dual sign")
    objective = (Fraction(0),) * 7 + (Fraction(1),)
    for column in range(8):
        require(sum(dual[row] * matrix[row][column] for row in range(8)) == -objective[column], "dual equation")
    require(-sum(value*bound for value, bound in zip(dual, target, strict=True)) == point[7], "duality gap")


def audit(primary_path: Path) -> dict[str, object]:
    raw = gzip.decompress(primary_path.read_bytes())
    primary = json.loads(raw)
    require(primary["protocol_commit"] == EXPECTED_PROTOCOL, "protocol")
    require(tuple(primary["pairs"]) == EXPECTED_PAIRS, "pairs")
    require(tuple(primary["offsets"]) == EXPECTED_OFFSETS, "offsets")
    require(len(primary["cases"]) == 150, "case count")
    omitted = 0
    observed = {}
    stream = hashlib.sha256()
    for case in primary["cases"]:
        pairs, offset = int(case["pairs"]), int(case["offset"])
        price = Fraction(1, 2*pairs+offset)
        require(Fraction(case["price"]) == price, "price")
        first, second = predicted(pairs, offset)
        require((case["predicted_first_pivot"], case["predicted_second_pivot"]) == (first, second), "prediction")
        for name, expected in (("endpoint", first), ("post_first", second)):
            stage = case[name]
            validate_certificate(pairs, price, stage)
            point = tuple(Fraction(value) for value in stage["certificate"]["point"])
            retained = {int(value) for value in stage["retained"]}
            recomputed = []
            for support in range(1, pairs):
                if support not in retained:
                    recomputed.append((support, regret(pairs, pairs - 1, support, price, point[:7]) - point[7]))
            serialized = [(int(row["support"]), Fraction(row["violation"])) for row in stage["omitted_violations"]]
            require(serialized == recomputed, "omitted violation")
            maximum = max(value for _, value in recomputed)
            winners = [support for support, value in recomputed if value == maximum]
            require(winners == stage["maximizers"] == [expected], "maximizer")
            require(Fraction(stage["maximum_violation"]) == maximum, "maximum")
            stream.update(f"{pairs}|{offset}|{name}|{expected}|{maximum}\n".encode())
            omitted += len(recomputed)
        observed[pairs, offset] = (first, second)
    require(omitted == 73_800, "omitted count")
    for pairs in EXPECTED_PAIRS:
        require(len({observed[pairs, k] for k in range(-12, -1)}) == 1, "upper plateau")
        require(len({observed[pairs, k] for k in range(0, 13)}) == 1, "lower plateau")
    return {
        "schema": "theorica.three-query-integer-offset-chambers-audit/1",
        "status": "PASS_INDEPENDENT_INTEGER_OFFSET_CHAMBER_AUDIT",
        "primary_sha256": hashlib.sha256(raw).hexdigest(),
        "cases_reconstructed": 150,
        "certificates_reconstructed": 300,
        "omitted_violations_reconstructed": omitted,
        "audit_stream_sha256": stream.hexdigest(),
        "independent_checker_disagreements": 0,
        "release_authorized": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.primary)
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    print(json.dumps({"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()}, sort_keys=True))


if __name__ == "__main__":
    main()
