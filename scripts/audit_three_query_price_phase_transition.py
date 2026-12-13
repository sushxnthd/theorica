from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts/verify_three_query_coarsened_support.py"
EXPECTED_PROTOCOL = "4f4decd2ade822be5f4c39afff37a01bf8e9465c"
EXPECTED_PAIRS = tuple(range(241, 247))
EXPECTED_OFFSETS = (-2, -1, 0)


class AuditError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def load_source():
    spec = importlib.util.spec_from_file_location("price_phase_audit_source", SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load exact oracle")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coefficients(residue: int, m: int) -> tuple[int, int, int]:
    if residue == 0:
        return (
            648 * m**4 - 324 * m**3 + 378 * m**2 - 75 * m + 3,
            3456 * m**5 - 3240 * m**4 + 828 * m**3 + 470 * m**2 - 59 * m + 3,
            -1944 * m**6 + 3996 * m**5 - 2754 * m**4 + 681 * m**3 + 12 * m**2 + 9 * m,
        )
    if residue == 1:
        return (
            648 * m**4 + 972 * m**3 + 702 * m**2 + 201 * m + 18,
            3456 * m**5 + 1944 * m**4 + 396 * m**3 + 538 * m**2 + 289 * m + 42,
            -1944 * m**6 - 1188 * m**5 - 270 * m**4 - 219 * m**3 - 117 * m**2 - 18 * m,
        )
    return (
        648 * m**4 + 1620 * m**3 + 1782 * m**2 + 927 * m + 180,
        3456 * m**5 + 7992 * m**4 + 7236 * m**3 + 3690 * m**2 + 1299 * m + 248,
        -1944 * m**6 - 4428 * m**5 - 3942 * m**4 - 1857 * m**3 - 555 * m**2 - 94 * m,
    )


def predicted(pairs: int, offset: int) -> tuple[int, int]:
    m, residue = divmod(pairs, 3)
    first = m - 1 if residue == 0 else m
    if offset == -2:
        return first, first - 1 if residue == 1 else first + 1
    if offset == 0:
        return 2, 3
    a, b, c = coefficients(residue, m)
    root = math.isqrt(b * b - 4 * a * c)
    return first, (-b + root) // (2 * a) + 1


def validate_certificate(source, pairs: int, price: Fraction, stage: dict[str, object]) -> None:
    retained = tuple(int(value) for value in stage["retained"])
    certificate = stage["certificate"]
    rows = source.lp_rows(pairs, pairs - 1, retained, price)
    point = tuple(Fraction(value) for value in certificate["point"])
    require(len(point) == 8, "point dimension")
    require(Fraction(certificate["optimum"]) == point[7], "objective mismatch")
    require(
        all(
            sum(coefficient * value for coefficient, value in zip(row, point, strict=True))
            <= bound
            for row, bound, _ in rows
        ),
        "primal infeasible",
    )
    basis = tuple(int(value) for value in certificate["basis_indices"])
    dual = tuple(Fraction(value) for value in certificate["dual"])
    require(len(basis) == len(dual) == 8, "basis dimension")
    matrix = tuple(rows[index][0] for index in basis)
    target = tuple(rows[index][1] for index in basis)
    require(
        all(
            sum(a * x for a, x in zip(row, point, strict=True)) == bound
            for row, bound in zip(matrix, target, strict=True)
        ),
        "basis not active",
    )
    require(all(value >= 0 for value in dual), "dual infeasible")
    objective = (Fraction(0),) * 7 + (Fraction(1),)
    for column in range(8):
        require(
            sum(dual[row] * matrix[row][column] for row in range(8)) == -objective[column],
            "dual equation mismatch",
        )
    require(
        -sum(value * bound for value, bound in zip(dual, target, strict=True))
        == point[7],
        "duality gap",
    )


def audit(primary_path: Path) -> dict[str, object]:
    raw = primary_path.read_bytes()
    if primary_path.suffix == ".gz":
        raw = gzip.decompress(raw)
    primary = json.loads(raw)
    require(primary["protocol_commit"] == EXPECTED_PROTOCOL, "protocol mismatch")
    require(tuple(primary["pairs"]) == EXPECTED_PAIRS, "pair block mismatch")
    require(tuple(primary["offsets"]) == EXPECTED_OFFSETS, "offset block mismatch")
    require(len(primary["cases"]) == 18, "case count")
    source = load_source()
    omitted = 0
    observed: dict[tuple[int, int], tuple[int, int]] = {}
    for case in primary["cases"]:
        pairs = int(case["pairs"])
        offset = int(case["offset"])
        price = Fraction(1, 2 * pairs + offset)
        require(Fraction(case["price"]) == price, "price mismatch")
        expected_first, expected_second = predicted(pairs, offset)
        require(case["predicted_first_pivot"] == expected_first, "frozen first mismatch")
        require(case["predicted_second_pivot"] == expected_second, "frozen second mismatch")
        maxima = []
        for name, expected in (("endpoint", expected_first), ("post_first", expected_second)):
            stage = case[name]
            validate_certificate(source, pairs, price, stage)
            point = tuple(Fraction(value) for value in stage["certificate"]["point"])
            retained = {int(value) for value in stage["retained"]}
            recomputed = []
            for support in range(1, pairs):
                if support in retained:
                    continue
                value = source.regret(pairs, pairs - 1, support, price, point[:7]) - point[7]
                recomputed.append((support, value))
            serialized = [
                (int(row["support"]), Fraction(row["violation"]))
                for row in stage["omitted_violations"]
            ]
            require(serialized == recomputed, "omitted violation mismatch")
            maximum = max(value for _, value in recomputed)
            winners = [support for support, value in recomputed if value == maximum]
            require(winners == [expected], "global maximizer mismatch")
            require(stage["maximizers"] == winners, "stored maximizer mismatch")
            require(Fraction(stage["maximum_violation"]) == maximum, "maximum value mismatch")
            omitted += len(recomputed)
            maxima.append(winners[0])
        observed[pairs, offset] = tuple(maxima)
    require(omitted == 8640, "omitted-support count mismatch")

    min_second = None
    min_first = None
    for pairs in EXPECTED_PAIRS:
        minus2 = observed[pairs, -2]
        minus1 = observed[pairs, -1]
        zero = observed[pairs, 0]
        require(minus2[0] == minus1[0], "first-step first pivot changed")
        price_gap_1 = Fraction(1, 2 * pairs - 2) - Fraction(1, 2 * pairs - 1)
        price_gap_2 = Fraction(1, 2 * pairs - 1) - Fraction(1, 2 * pairs)
        second_ratio = Fraction(abs(minus2[1] - minus1[1]), 1) / price_gap_1
        first_ratio = Fraction(abs(minus1[0] - zero[0]), 1) / price_gap_2
        min_second = second_ratio if min_second is None else min(min_second, second_ratio)
        min_first = first_ratio if min_first is None else min(min_first, first_ratio)
        require(abs(minus1[1] - zero[1]) == 39, "second-step gap changed")
    require(min_second == 8_542_560, "minimum second sensitivity mismatch")
    require(min_first == 18_083_676, "minimum first sensitivity mismatch")
    return {
        "schema": "theorica.three-query-price-phase-transition-audit/1",
        "status": "PASS_INDEPENDENT_PRICE_PHASE_TRANSITION_AUDIT",
        "primary_sha256": hashlib.sha256(raw).hexdigest(),
        "cases_reconstructed": 18,
        "certificates_reconstructed": 36,
        "omitted_violations_reconstructed": omitted,
        "independent_checker_disagreements": 0,
        "minimum_second_ratio_first_step": str(min_second),
        "minimum_first_ratio_second_step": str(min_first),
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
    print(
        json.dumps(
            {"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()},
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
