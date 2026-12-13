from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts/verify_three_query_coarsened_support.py"
PROTOCOL_COMMIT = "cfcb335a991d2a8f384f79c4450bc425370d2101"
FROZEN_SECOND_PIVOTS = {
    122: 21,
    123: 21,
    124: 22,
    125: 22,
    126: 22,
    127: 22,
    128: 22,
    129: 22,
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
        raise RuntimeError("cannot load frozen exact LP implementation")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def envelope(pairs: int, first_pivot: int, support: int) -> Fraction:
    p = pairs
    s = first_pivot
    r = support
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
    final_factor = (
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
        (p - 2)
        * (2 * p - 1)
        * (2 * p + 1)
        * (s + 1 - p)
        * final_factor
    )
    return Fraction(6 * (r - 1) * (r - s) * q, denominator)


def violation_table(source, pairs: int, retained: tuple[int, ...], certificate):
    draws = pairs - 1
    price = Fraction(1, 2 * pairs - 1)
    point = tuple(Fraction(value) for value in certificate["point"])
    return [
        {
            "support": support,
            "violation": fs(
                source.regret(pairs, draws, support, price, point[:7]) - point[7]
            ),
        }
        for support in range(1, pairs)
        if support not in retained
    ]


def unique_positive_maximizer(rows: list[dict[str, object]]) -> tuple[int, Fraction]:
    maximum = max(Fraction(row["violation"]) for row in rows)
    maximizers = [
        int(row["support"])
        for row in rows
        if Fraction(row["violation"]) == maximum
    ]
    require(maximum > 0, "maximum omitted-state violation is not positive")
    require(len(maximizers) == 1, "omitted-state maximizer is not unique")
    return maximizers[0], maximum


def case_trace(source, pairs: int) -> dict[str, object]:
    draws = pairs - 1
    upper = pairs - 1
    price = Fraction(1, 2 * pairs - 1)
    k = (pairs - 4) // 3
    predicted_first = k + 1
    predicted_second = FROZEN_SECOND_PIVOTS[pairs]
    midpoint = (pairs + 5) // 6

    endpoint = source.exact_lp_certificate(pairs, draws, (1, upper), price)
    endpoint_violations = violation_table(source, pairs, (1, upper), endpoint)
    first_pivot, first_maximum = unique_positive_maximizer(endpoint_violations)
    require(first_pivot == predicted_first, f"P={pairs}: first pivot mismatch")

    retained = (1, first_pivot, upper)
    after_first = source.exact_lp_certificate(pairs, draws, retained, price)
    point = tuple(Fraction(value) for value in after_first["point"])
    require(all(value == 1 for value in point[:5]), "opened chamber basis changed")
    require(all(0 < value < 1 for value in point[5:7]), "fractional chamber changed")
    omitted = violation_table(source, pairs, retained, after_first)

    envelope_rows = []
    for support in range(2, first_pivot):
        value = envelope(pairs, first_pivot, support)
        solver_value = next(
            Fraction(row["violation"])
            for row in omitted
            if row["support"] == support
        )
        require(value == solver_value, f"P={pairs}, r={support}: envelope mismatch")
        envelope_rows.append({"support": support, "value": fs(value)})

    values = {
        support: envelope(pairs, first_pivot, support)
        for support in range(1, first_pivot + 1)
    }
    deltas = {
        support: values[support + 1] - values[support]
        for support in range(1, first_pivot)
    }
    second_differences = {
        support: deltas[support + 1] - deltas[support]
        for support in range(1, first_pivot - 1)
    }
    require(
        all(value < 0 for value in second_differences.values()),
        f"P={pairs}: strict discrete concavity failed",
    )
    first_negative_delta = next(
        support for support, value in deltas.items() if value < 0
    )
    require(
        first_negative_delta == predicted_second,
        f"P={pairs}: difference-rule pivot mismatch",
    )
    require(
        deltas[predicted_second - 1] > 0 and deltas[predicted_second] < 0,
        f"P={pairs}: local sign transition is not strict",
    )

    second_pivot, second_maximum = unique_positive_maximizer(omitted)
    require(second_pivot == predicted_second, f"P={pairs}: global pivot mismatch")

    return {
        "pairs": pairs,
        "draws": draws,
        "lower": 1,
        "upper": upper,
        "price": fs(price),
        "predicted_k": k,
        "predicted_first_pivot": predicted_first,
        "naive_midpoint": midpoint,
        "frozen_predicted_second_pivot": predicted_second,
        "endpoint_certificate": endpoint,
        "endpoint_omitted_violations": endpoint_violations,
        "first_pivot": first_pivot,
        "first_maximum_violation": fs(first_maximum),
        "after_first_certificate": after_first,
        "omitted_violations": omitted,
        "envelope_values": envelope_rows,
        "forward_differences": [
            {"support": support, "value": fs(value)}
            for support, value in deltas.items()
        ],
        "second_differences": [
            {"support": support, "value": fs(value)}
            for support, value in second_differences.items()
        ],
        "first_negative_forward_difference": first_negative_delta,
        "delta_before_selected": fs(deltas[predicted_second - 1]),
        "delta_at_selected": fs(deltas[predicted_second]),
        "second_pivot": second_pivot,
        "second_maximum_violation": fs(second_maximum),
        "midpoint_rule_supported": midpoint == second_pivot,
    }


def run() -> dict[str, object]:
    source = load_source()
    cases = [case_trace(source, pairs) for pairs in sorted(FROZEN_SECOND_PIVOTS)]
    return {
        "schema": "theorica.three-query-second-pivot-envelope-result/1",
        "status": "PASS_EXACT_SECOND_PIVOT_PHASE_TRANSITION",
        "protocol_commit": PROTOCOL_COMMIT,
        "family": "n=P-1,L=1,U=P-1,eta=1/(2P-1),horizon=3",
        "cases": cases,
        "summary": {
            "cases_verified": len(cases),
            "first_pivots_match": all(
                case["first_pivot"] == case["predicted_first_pivot"]
                for case in cases
            ),
            "envelope_matches_every_interior_violation": True,
            "strict_discrete_concavity": True,
            "unique_global_second_maximizers": True,
            "frozen_second_pivots_match": all(
                case["second_pivot"] == case["frozen_predicted_second_pivot"]
                for case in cases
            ),
            "midpoint_first_fails_at_124_in_frozen_block": (
                all(case["midpoint_rule_supported"] for case in cases[:2])
                and all(not case["midpoint_rule_supported"] for case in cases[2:5])
                and all(case["midpoint_rule_supported"] for case in cases[5:])
            ),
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
    print(
        json.dumps(
            {
                "status": result["status"],
                "sha256": hashlib.sha256(payload.encode()).hexdigest(),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
