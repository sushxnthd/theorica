from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts/verify_three_query_coarsened_support.py"
PROTOCOL_COMMIT = "a1945af66b72e3da34006f62f1b06e5e95080415"
FROZEN = {
    232: (77, 40),
    233: (77, 40),
    234: (77, 40),
    235: (78, 41),
    236: (78, 41),
    237: (78, 40),
    238: (79, 41),
    239: (79, 41),
    240: (79, 41),
}


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def load_source():
    spec = importlib.util.spec_from_file_location("three_query_source", SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load exact LP implementation")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coefficients(residue: int, m: int) -> tuple[int, int, int]:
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
            3456 * m**5
            + 1944 * m**4
            + 396 * m**3
            + 538 * m**2
            + 289 * m
            + 42,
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


def radical_prediction(pairs: int, first: int) -> dict[str, object]:
    residue = pairs % 3
    m = pairs // 3
    a, b, c = coefficients(residue, m)
    require(a > 0 and b > 0 and c < 0, "quadratic sign chamber changed")
    discriminant = b * b - 4 * a * c
    root_floor = math.isqrt(discriminant)
    perfect_square = root_floor * root_floor == discriminant
    numerator = -b + root_floor
    denominator = 2 * a
    integral_root = perfect_square and numerator % denominator == 0
    root_integer = numerator // denominator if integral_root else None
    tie = integral_root and 1 <= root_integer < first
    if tie:
        selected = None
        maximizers = [root_integer, root_integer + 1]
    else:
        selected = numerator // denominator + 1
        maximizers = [selected]
    return {
        "residue": residue,
        "m": m,
        "A": a,
        "B": b,
        "C": c,
        "discriminant": discriminant,
        "sqrt_floor": root_floor,
        "perfect_square": perfect_square,
        "integral_root": integral_root,
        "root_integer": root_integer,
        "tie": tie,
        "predicted_maximizers": maximizers,
        "predicted_unique_pivot": selected,
    }


def envelope(pairs: int, first: int, support: int) -> Fraction:
    p, s, r = pairs, first, support
    q = (
        8 * p**5
        - 28 * p**4
        + 8 * p**3 * r * s
        + 8 * p**3 * r
        + 8 * p**3 * s
        + 34 * p**3
        - 12 * p**2 * r * s
        + 3 * p**2
        + 6 * p * r * s
        - 2 * p * r
        - 2 * p * s
        + p
        - r * s
    )
    tail = (
        8 * p**5
        + 8 * p**4 * s
        - 20 * p**4
        - 12 * p**3 * s
        + 26 * p**3
        + 18 * p**2 * s
        + p**2
        - 9 * p * s
        + 3 * p
        + s
    )
    denominator = (
        (p - 2) * (2 * p - 1) * (2 * p + 1) * (s + 1 - p) * tail
    )
    return Fraction(6 * (r - 1) * (r - s) * q, denominator)


def violations(source, pairs: int, retained: tuple[int, ...], certificate):
    price = Fraction(1, 2 * pairs - 1)
    point = tuple(Fraction(value) for value in certificate["point"])
    return [
        {
            "support": support,
            "violation": fs(
                source.regret(pairs, pairs - 1, support, price, point[:7]) - point[7]
            ),
        }
        for support in range(1, pairs)
        if support not in retained
    ]


def maximizers(rows: list[dict[str, object]]) -> tuple[list[int], Fraction]:
    maximum = max(Fraction(row["violation"]) for row in rows)
    return (
        [
            int(row["support"])
            for row in rows
            if Fraction(row["violation"]) == maximum
        ],
        maximum,
    )


def trace(source, pairs: int) -> dict[str, object]:
    first, frozen_second = FROZEN[pairs]
    upper = pairs - 1
    price = Fraction(1, 2 * pairs - 1)
    endpoint = source.exact_lp_certificate(pairs, pairs - 1, (1, upper), price)
    endpoint_rows = violations(source, pairs, (1, upper), endpoint)
    first_maximizers, first_maximum = maximizers(endpoint_rows)
    require(first_maximizers == [first], f"P={pairs}: first pivot mismatch")

    certificate = source.exact_lp_certificate(
        pairs, pairs - 1, (1, first, upper), price
    )
    rows = violations(source, pairs, (1, first, upper), certificate)
    observed_maximizers, maximum = maximizers(rows)
    prediction = radical_prediction(pairs, first)
    require(
        prediction["predicted_maximizers"] == observed_maximizers,
        f"P={pairs}: radical/global maximizer mismatch",
    )
    require(
        prediction["predicted_unique_pivot"] == frozen_second,
        f"P={pairs}: frozen radical prediction mismatch",
    )
    require(observed_maximizers == [frozen_second], f"P={pairs}: pivot not unique")

    a, b, c = prediction["A"], prediction["B"], prediction["C"]
    g_before = a * (frozen_second - 1) ** 2 + b * (frozen_second - 1) + c
    g_at = a * frozen_second**2 + b * frozen_second + c
    require(g_before < 0 < g_at, f"P={pairs}: quadratic crossing not strict")

    envelope_rows = []
    for support in range(2, first):
        value = envelope(pairs, first, support)
        observed = next(
            Fraction(row["violation"])
            for row in rows
            if row["support"] == support
        )
        require(value == observed, f"P={pairs},r={support}: envelope mismatch")
        envelope_rows.append({"support": support, "value": fs(value)})

    midpoint = (pairs + 5) // 6
    return {
        "pairs": pairs,
        "draws": pairs - 1,
        "lower": 1,
        "upper": upper,
        "price": fs(price),
        "first_pivot": first,
        "midpoint": midpoint,
        "frozen_second_pivot": frozen_second,
        "endpoint_certificate": endpoint,
        "endpoint_omitted_violations": endpoint_rows,
        "first_maximum_violation": fs(first_maximum),
        "post_first_certificate": certificate,
        "omitted_violations": rows,
        "envelope_values": envelope_rows,
        "radical": prediction,
        "g_before_pivot": g_before,
        "g_at_pivot": g_at,
        "observed_maximizers": observed_maximizers,
        "maximum_violation": fs(maximum),
        "midpoint_supported": midpoint == frozen_second,
    }


def run() -> dict[str, object]:
    source = load_source()
    cases = [trace(source, pairs) for pairs in FROZEN]
    split = {str(case["pairs"]): case["observed_maximizers"][0] for case in cases}
    return {
        "schema": "theorica.three-query-second-pivot-radical-result/1",
        "status": "PASS_RESIDUE_DEPENDENT_RADICAL_SECOND_PIVOT",
        "protocol_commit": PROTOCOL_COMMIT,
        "family": "n=P-1,L=1,U=P-1,eta=1/(2P-1),horizon=3",
        "cases": cases,
        "summary": {
            "cases_verified": len(cases),
            "all_first_pivots_match": True,
            "all_radical_predictions_match": True,
            "all_global_second_pivots_unique": True,
            "all_envelope_values_match": True,
            "all_tie_checks_negative": all(not case["radical"]["tie"] for case in cases),
            "same_first_pivot_residue_split": {
                "first_pivot": 78,
                "second_pivots": {key: split[key] for key in ("235", "236", "237")},
            },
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
    args.output.write_text(payload, encoding="utf-8")
    print(json.dumps({"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()}, sort_keys=True))


if __name__ == "__main__":
    main()
