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


def case_record(source, pairs: int) -> dict[str, object]:
    draws = pairs - 1
    lower = 1
    upper = pairs - 1
    price = Fraction(1, 2 * pairs - 1)
    endpoint = source.exact_lp_certificate(
        pairs, draws, (lower, upper), price
    )
    full = source.exact_lp_certificate(
        pairs, draws, tuple(range(lower, upper + 1)), price
    )
    endpoint_value = Fraction(endpoint["optimum"])
    full_value = Fraction(full["optimum"])
    policy = tuple(Fraction(value) for value in full["point"][:7])
    rows = []
    active = []
    for support in range(lower, upper + 1):
        value = source.regret(pairs, draws, support, price, policy)
        slack = full_value - value
        rows.append(
            {"support": support, "regret": fs(value), "slack": fs(slack)}
        )
        if slack == 0:
            active.append(support)

    transfer_policy = None
    endpoint_candidate_value, candidates = source.endpoint_candidates(
        pairs, draws, lower, upper, price
    )
    if endpoint_candidate_value != endpoint_value:
        raise RuntimeError("endpoint solvers disagree")
    for candidate in candidates:
        if max(
            source.regret(pairs, draws, support, price, candidate)
            for support in range(lower, upper + 1)
        ) <= endpoint_value:
            transfer_policy = [fs(value) for value in candidate]
            break

    return {
        "pairs": pairs,
        "draws": draws,
        "lower": lower,
        "upper": upper,
        "price": fs(price),
        "prospective_unseen": 8 <= pairs <= 12,
        "endpoint": endpoint,
        "full": full,
        "gap": fs(full_value - endpoint_value),
        "endpoint_transfer": transfer_policy is not None,
        "transfer_policy": transfer_policy,
        "active_states": active,
        "full_regrets": rows,
        "fractional_chamber": (
            all(value == 1 for value in policy[:5])
            and all(0 < value < 1 for value in policy[5:])
        ),
    }


def diagnostic_record(source, pairs: int, states: tuple[int, int, int]):
    draws = pairs - 1
    upper = pairs - 1
    price = Fraction(1, 2 * pairs - 1)
    certificate = source.exact_lp_certificate(pairs, draws, states, price)
    point = tuple(Fraction(value) for value in certificate["point"])
    slacks = {
        str(support): fs(
            point[7]
            - source.regret(pairs, draws, support, price, point[:7])
        )
        for support in range(1, upper + 1)
    }
    return {
        "pairs": pairs,
        "states": list(states),
        "certificate": certificate,
        "full_state_slacks": slacks,
        "full_feasible": all(Fraction(value) >= 0 for value in slacks.values()),
    }


def run() -> dict[str, object]:
    source = load_source()
    cases = [case_record(source, pairs) for pairs in range(6, 13)]
    diagnostics = [
        diagnostic_record(source, 9, (1, 2, 8)),
        diagnostic_record(source, 9, (2, 3, 8)),
        diagnostic_record(source, 10, (1, 2, 9)),
        diagnostic_record(source, 10, (2, 3, 9)),
    ]
    return {
        "status": "FALSIFIED_FIXED_INTERIOR_SUPPORT_LAW",
        "protocol_commit": "8998a72f1da657e83b55c3fb5cf50337845ce5fa",
        "family": "n=P-1,L=1,U=P-1,eta=1/(2P-1)",
        "cases": cases,
        "transition_diagnostics": diagnostics,
        "summary": {
            "transfer_threshold_supported": (
                cases[0]["endpoint_transfer"]
                and all(not case["endpoint_transfer"] for case in cases[1:])
            ),
            "all_unseen_strict_gaps": all(
                Fraction(case["gap"]) > 0 for case in cases[2:]
            ),
            "all_unseen_same_action_chamber": all(
                case["fractional_chamber"] for case in cases[2:]
            ),
            "predicted_active_support_rule_supported": all(
                case["active_states"] == [1, 2, case["upper"]]
                for case in cases[2:]
            ),
            "first_active_support_transition": {
                "between_pairs": [9, 10],
                "from": [1, 2, 8],
                "to": [2, 3, 9],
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
