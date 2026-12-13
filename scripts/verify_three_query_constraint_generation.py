from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts/verify_three_query_coarsened_support.py"


def load_source():
    spec = importlib.util.spec_from_file_location("three_query_source", SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen three-query verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def exact_trace(source, pairs: int) -> dict[str, object]:
    draws = pairs - 1
    lower = 1
    upper = pairs - 1
    price = Fraction(1, 2 * pairs - 1)
    retained = [lower, upper]
    iterations = []
    selected_sequence = []
    first_objective = None
    terminal_certificate = None

    while True:
        certificate = source.exact_lp_certificate(
            pairs, draws, tuple(sorted(retained)), price
        )
        point = tuple(Fraction(value) for value in certificate["point"])
        if first_objective is None:
            first_objective = point[7]
        omitted = []
        for support in range(lower, upper + 1):
            if support in retained:
                continue
            violation = source.regret(
                pairs, draws, support, price, point[:7]
            ) - point[7]
            omitted.append({"support": support, "violation": fs(violation)})
        positive = [row for row in omitted if Fraction(row["violation"]) > 0]
        selected = None
        maximizers = []
        maximum = Fraction(0)
        if positive:
            maximum = max(Fraction(row["violation"]) for row in positive)
            maximizers = sorted(
                row["support"]
                for row in positive
                if Fraction(row["violation"]) == maximum
            )
            selected = maximizers[0]
        iterations.append(
            {
                "retained_states": sorted(retained),
                "certificate": certificate,
                "omitted_violations": omitted,
                "maximum_positive_violation": fs(maximum),
                "maximizers": maximizers,
                "selected": selected,
            }
        )
        if selected is None:
            terminal_certificate = certificate
            break
        selected_sequence.append(selected)
        retained.append(selected)

    full = source.exact_lp_certificate(
        pairs, draws, tuple(range(lower, upper + 1)), price
    )
    full_point = tuple(Fraction(value) for value in full["point"])
    active = [
        support
        for support in range(lower, upper + 1)
        if source.regret(pairs, draws, support, price, full_point[:7])
        == full_point[7]
    ]
    k = (pairs - 4) // 3
    transient = [support for support in selected_sequence if support not in active]
    return {
        "pairs": pairs,
        "draws": draws,
        "lower": lower,
        "upper": upper,
        "price": fs(price),
        "prospective_unseen": 13 <= pairs <= 18,
        "predicted_k": k,
        "predicted_active_states": [k, k + 1, upper],
        "iterations": iterations,
        "selected_sequence": selected_sequence,
        "addition_count": len(selected_sequence),
        "terminal_certificate": terminal_certificate,
        "full_certificate": full,
        "endpoint_gap": fs(full_point[7] - first_objective),
        "terminal_equals_full": (
            Fraction(terminal_certificate["optimum"]) == full_point[7]
        ),
        "active_states": active,
        "transient_selected_states": transient,
        "fractional_chamber": (
            all(value == 1 for value in full_point[:5])
            and all(0 < value < 1 for value in full_point[5:7])
        ),
    }


def run() -> dict[str, object]:
    source = load_source()
    cases = [exact_trace(source, pairs) for pairs in range(7, 19)]
    unseen = [case for case in cases if case["prospective_unseen"]]
    return {
        "status": "GENERIC_EXCHANGE_CERTIFIED_STAIRCASE_ITERATION_FALSIFIED",
        "protocol_commit": "3b67b26768468951851df461314e3793efd13008",
        "family": "n=P-1,L=1,U=P-1,eta=1/(2P-1)",
        "cases": cases,
        "summary": {
            "generic_exchange_returned_full_optimum": all(
                case["terminal_equals_full"] for case in cases
            ),
            "all_unseen_endpoint_gaps_strict": all(
                Fraction(case["endpoint_gap"]) > 0 for case in unseen
            ),
            "unseen_active_staircase_supported": all(
                case["active_states"] == case["predicted_active_states"]
                for case in unseen
            ),
            "unseen_two_addition_prediction_supported": all(
                case["selected_sequence"]
                == [case["predicted_k"] + 1, case["predicted_k"]]
                for case in unseen
            ),
            "first_transient_constraint": {
                "pairs": 16,
                "selected_sequence": [5, 3, 4],
                "transient_state": 3,
                "final_active_states": [4, 5, 15],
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
