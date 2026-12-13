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
PROTOCOL_COMMIT = "4f4decd2ade822be5f4c39afff37a01bf8e9465c"
PAIRS = tuple(range(241, 247))
OFFSETS = (-2, -1, 0)


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def load_source():
    spec = importlib.util.spec_from_file_location("price_phase_source", SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load exact LP implementation")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def first_pivot(pairs: int, offset: int) -> int:
    if offset == 0:
        return 2
    m, residue = divmod(pairs, 3)
    return m - 1 if residue == 0 else m


def radical_coefficients(residue: int, m: int) -> tuple[int, int, int]:
    if residue == 0:
        return (
            648 * m**4 - 324 * m**3 + 378 * m**2 - 75 * m + 3,
            3456 * m**5 - 3240 * m**4 + 828 * m**3 + 470 * m**2 - 59 * m + 3,
            -1944 * m**6
            + 3996 * m**5
            - 2754 * m**4
            + 681 * m**3
            + 12 * m**2
            + 9 * m,
        )
    if residue == 1:
        return (
            648 * m**4 + 972 * m**3 + 702 * m**2 + 201 * m + 18,
            3456 * m**5 + 1944 * m**4 + 396 * m**3 + 538 * m**2 + 289 * m + 42,
            -1944 * m**6
            - 1188 * m**5
            - 270 * m**4
            - 219 * m**3
            - 117 * m**2
            - 18 * m,
        )
    return (
        648 * m**4 + 1620 * m**3 + 1782 * m**2 + 927 * m + 180,
        3456 * m**5
        + 7992 * m**4
        + 7236 * m**3
        + 3690 * m**2
        + 1299 * m
        + 248,
        -1944 * m**6
        - 4428 * m**5
        - 3942 * m**4
        - 1857 * m**3
        - 555 * m**2
        - 94 * m,
    )


def radical_second(pairs: int) -> int:
    m, residue = divmod(pairs, 3)
    a, b, c = radical_coefficients(residue, m)
    discriminant = b * b - 4 * a * c
    root_floor = math.isqrt(discriminant)
    require(root_floor * root_floor != discriminant, f"P={pairs}: unexpected radical tie")
    return (-b + root_floor) // (2 * a) + 1


def second_pivot(pairs: int, offset: int) -> int:
    first = first_pivot(pairs, offset)
    residue = pairs % 3
    if offset == -2:
        return first - 1 if residue == 1 else first + 1
    if offset == -1:
        return radical_second(pairs)
    return 3


def stage(source, pairs: int, price: Fraction, retained: tuple[int, ...]) -> dict[str, object]:
    certificate = source.exact_lp_certificate(pairs, pairs - 1, retained, price)
    point = tuple(Fraction(value) for value in certificate["point"])
    rows = []
    for support in range(1, pairs):
        if support in retained:
            continue
        violation = source.regret(pairs, pairs - 1, support, price, point[:7]) - point[7]
        rows.append({"support": support, "violation": fs(violation)})
    maximum = max(Fraction(row["violation"]) for row in rows)
    maximizers = [
        int(row["support"])
        for row in rows
        if Fraction(row["violation"]) == maximum
    ]
    return {
        "retained": list(retained),
        "certificate": certificate,
        "omitted_violations": rows,
        "maximum_violation": fs(maximum),
        "maximizers": maximizers,
    }


def trace(source, pairs: int, offset: int) -> dict[str, object]:
    price = Fraction(1, 2 * pairs + offset)
    predicted_first = first_pivot(pairs, offset)
    predicted_second = second_pivot(pairs, offset)
    endpoint = stage(source, pairs, price, (1, pairs - 1))
    require(endpoint["maximizers"] == [predicted_first], f"P={pairs},k={offset}: first")
    post_first = stage(source, pairs, price, (1, predicted_first, pairs - 1))
    require(
        post_first["maximizers"] == [predicted_second],
        f"P={pairs},k={offset}: second",
    )
    return {
        "pairs": pairs,
        "draws": pairs - 1,
        "offset": offset,
        "price": fs(price),
        "predicted_first_pivot": predicted_first,
        "predicted_second_pivot": predicted_second,
        "endpoint": endpoint,
        "post_first": post_first,
    }


def sensitivity(cases: list[dict[str, object]]) -> list[dict[str, object]]:
    by_key = {(int(case["pairs"]), int(case["offset"])): case for case in cases}
    rows = []
    for pairs in PAIRS:
        left = by_key[pairs, -2]
        middle = by_key[pairs, -1]
        right = by_key[pairs, 0]
        for low, high, name in (
            (left, middle, "minus2_to_minus1"),
            (middle, right, "minus1_to_zero"),
        ):
            price_gap = Fraction(low["price"]) - Fraction(high["price"])
            first_gap = abs(
                int(low["predicted_first_pivot"])
                - int(high["predicted_first_pivot"])
            )
            second_gap = abs(
                int(low["predicted_second_pivot"])
                - int(high["predicted_second_pivot"])
            )
            rows.append(
                {
                    "pairs": pairs,
                    "step": name,
                    "price_gap": fs(price_gap),
                    "first_pivot_gap": first_gap,
                    "second_pivot_gap": second_gap,
                    "first_lipschitz_ratio": fs(Fraction(first_gap, 1) / price_gap),
                    "second_lipschitz_ratio": fs(Fraction(second_gap, 1) / price_gap),
                }
            )
    return rows


def run() -> dict[str, object]:
    source = load_source()
    cases = [trace(source, pairs, offset) for pairs in PAIRS for offset in OFFSETS]
    sensitivity_rows = sensitivity(cases)
    first_step = [row for row in sensitivity_rows if row["step"] == "minus2_to_minus1"]
    second_step = [row for row in sensitivity_rows if row["step"] == "minus1_to_zero"]
    min_second_ratio = min(Fraction(row["second_lipschitz_ratio"]) for row in first_step)
    min_first_ratio = min(Fraction(row["first_lipschitz_ratio"]) for row in second_step)
    require(min_second_ratio == 8_542_560, "first-step sensitivity bound changed")
    require(min_first_ratio == 18_083_676, "second-step sensitivity bound changed")
    require(all(row["first_pivot_gap"] == 0 for row in first_step), "first pivot drifted")
    require(all(row["second_pivot_gap"] == 39 for row in second_step), "second gap changed")
    return {
        "schema": "theorica.three-query-price-phase-transition/1",
        "status": "PASS_ADJACENT_PRICE_PIVOT_PHASE_TRANSITION",
        "protocol_commit": PROTOCOL_COMMIT,
        "family": "n=P-1,L=1,U=P-1,horizon=3,eta=1/(2P+k)",
        "pairs": list(PAIRS),
        "offsets": list(OFFSETS),
        "cases": cases,
        "sensitivity": sensitivity_rows,
        "summary": {
            "cases_verified": len(cases),
            "certificates_verified": 2 * len(cases),
            "all_pivots_unique": True,
            "same_first_pivot_first_step": True,
            "minimum_second_ratio_first_step": fs(min_second_ratio),
            "minimum_first_ratio_second_step": fs(min_first_ratio),
            "second_gap_second_step": 39,
            "sealed_holdouts_opened": False,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.output.suffix == ".gz":
        with gzip.GzipFile(
            filename="", mode="wb", fileobj=args.output.open("wb"), mtime=0
        ) as stream:
            stream.write(payload.encode())
    else:
        args.output.write_text(payload, encoding="utf-8")
    print(
        json.dumps(
            {"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()},
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
