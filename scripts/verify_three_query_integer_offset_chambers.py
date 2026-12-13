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
CORE = ROOT / "scripts/verify_three_query_coarsened_support.py"
PROTOCOL_COMMIT = "66bac93f646c8588cae2ac006791e51f6054ecd7"
PAIRS = tuple(range(247, 253))
OFFSETS = tuple(range(-12, 13))


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def load_core():
    spec = importlib.util.spec_from_file_location("integer_offset_core", CORE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load exact LP core")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def radical_coefficients(residue: int, m: int) -> tuple[int, int, int]:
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


def predicted_pivots(pairs: int, offset: int) -> tuple[int, int]:
    m, residue = divmod(pairs, 3)
    first = m - 1 if residue == 0 else m
    if offset <= -2:
        return first, first - 1 if residue == 1 else first + 1
    if offset >= 0:
        return 2, 3
    a, b, c = radical_coefficients(residue, m)
    discriminant = b * b - 4 * a * c
    root = math.isqrt(discriminant)
    require(root * root != discriminant, f"P={pairs}: radical tie")
    return first, (-b + root) // (2 * a) + 1


def stage(core, pairs: int, price: Fraction, retained: tuple[int, ...]) -> dict[str, object]:
    certificate = core.exact_lp_certificate(pairs, pairs - 1, retained, price)
    point = tuple(Fraction(value) for value in certificate["point"])
    rows = []
    for support in range(1, pairs):
        if support in retained:
            continue
        violation = core.regret(pairs, pairs - 1, support, price, point[:7]) - point[7]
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


def trace(core, pairs: int, offset: int) -> dict[str, object]:
    price = Fraction(1, 2 * pairs + offset)
    first, second = predicted_pivots(pairs, offset)
    endpoint = stage(core, pairs, price, (1, pairs - 1))
    require(endpoint["maximizers"] == [first], f"P={pairs},k={offset}: first")
    post_first = stage(core, pairs, price, (1, first, pairs - 1))
    require(post_first["maximizers"] == [second], f"P={pairs},k={offset}: second")
    return {
        "pairs": pairs,
        "draws": pairs - 1,
        "offset": offset,
        "price": fs(price),
        "predicted_first_pivot": first,
        "predicted_second_pivot": second,
        "endpoint": endpoint,
        "post_first": post_first,
    }


def run() -> dict[str, object]:
    core = load_core()
    cases = [trace(core, pairs, offset) for pairs in PAIRS for offset in OFFSETS]
    observed = {
        (int(case["pairs"]), int(case["offset"])): (
            int(case["predicted_first_pivot"]),
            int(case["predicted_second_pivot"]),
        )
        for case in cases
    }
    discontinuities = []
    for pairs in PAIRS:
        upper = observed[pairs, -2]
        radical = observed[pairs, -1]
        lower = observed[pairs, 0]
        require(all(observed[pairs, k] == upper for k in range(-12, -1)), "upper plateau")
        require(all(observed[pairs, k] == lower for k in range(0, 13)), "lower plateau")
        discontinuities.append(
            {
                "pairs": pairs,
                "upper_to_radical_first_gap": abs(upper[0] - radical[0]),
                "upper_to_radical_second_gap": abs(upper[1] - radical[1]),
                "radical_to_lower_first_gap": abs(radical[0] - lower[0]),
                "radical_to_lower_second_gap": abs(radical[1] - lower[1]),
            }
        )
    return {
        "schema": "theorica.three-query-integer-offset-chambers/1",
        "status": "PASS_INTEGER_OFFSET_CHAMBER_LAW",
        "protocol_commit": PROTOCOL_COMMIT,
        "family": "n=P-1,L=1,U=P-1,horizon=3,eta=1/(2P+k)",
        "pairs": list(PAIRS),
        "offsets": list(OFFSETS),
        "cases": cases,
        "discontinuities": discontinuities,
        "summary": {
            "cases_verified": len(cases),
            "certificates_verified": 2 * len(cases),
            "omitted_violations_verified": 73_800,
            "all_pivots_unique": True,
            "upper_plateau_width": 11,
            "radical_chamber_width": 1,
            "lower_plateau_width": 13,
            "minimum_upper_to_radical_second_gap": min(
                row["upper_to_radical_second_gap"] for row in discontinuities
            ),
            "minimum_radical_to_lower_first_gap": min(
                row["radical_to_lower_first_gap"] for row in discontinuities
            ),
            "radical_to_lower_second_gap": 40,
            "release_authorized": False,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with gzip.GzipFile(filename="", mode="wb", fileobj=args.output.open("wb"), mtime=0) as stream:
        stream.write(payload.encode())
    print(json.dumps({"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()}, sort_keys=True))


if __name__ == "__main__":
    main()
