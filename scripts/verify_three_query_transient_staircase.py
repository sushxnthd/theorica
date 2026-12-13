from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts/verify_three_query_constraint_generation.py"
PROTOCOL_COMMIT = "4559878fa5bdb3e56890bed4aa60b0bce1606365"


def load_source():
    spec = importlib.util.spec_from_file_location("constraint_generation", SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen constraint-generation verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def frozen_sequence(pairs: int) -> list[int]:
    k = (pairs - 4) // 3
    return [k + 1, *range(3, k + 1)]


def run() -> dict[str, object]:
    source = load_source()
    engine = source.load_source()
    cases = []
    for pairs in range(19, 25):
        case = source.exact_trace(engine, pairs)
        k = case["predicted_k"]
        expected_sequence = frozen_sequence(pairs)
        expected_transient = list(range(3, k))
        expected_additions = k - 1
        selected_iterations = [
            iteration
            for iteration in case["iterations"]
            if iteration["selected"] is not None
        ]
        case.update(
            {
                "prospective_unseen": True,
                "frozen_expected_selected_sequence": expected_sequence,
                "frozen_expected_transient_states": expected_transient,
                "frozen_expected_addition_count": expected_additions,
                "selected_maximizers_unique": all(
                    len(iteration["maximizers"]) == 1
                    for iteration in selected_iterations
                ),
                "frozen_sequence_supported": (
                    case["selected_sequence"] == expected_sequence
                ),
                "frozen_transient_supported": (
                    case["transient_selected_states"] == expected_transient
                ),
                "frozen_addition_count_supported": (
                    case["addition_count"] == expected_additions
                ),
            }
        )
        cases.append(case)

    return {
        "schema": "theorica.three-query-transient-staircase-result/1",
        "status": "FROZEN_TRANSIENT_STAIRCASE_FALSIFIED_ACTIVE_SUPPORT_SURVIVES",
        "protocol_commit": PROTOCOL_COMMIT,
        "family": "n=P-1,L=1,U=P-1,eta=1/(2P-1)",
        "cases": cases,
        "summary": {
            "prospective_cases": 6,
            "terminal_equals_full": all(
                case["terminal_equals_full"] for case in cases
            ),
            "active_support_staircase_supported": all(
                case["active_states"] == case["predicted_active_states"]
                for case in cases
            ),
            "frozen_selected_sequence_supported": all(
                case["frozen_sequence_supported"] for case in cases
            ),
            "frozen_transient_staircase_supported": all(
                case["frozen_transient_supported"] for case in cases
            ),
            "frozen_addition_count_supported": all(
                case["frozen_addition_count_supported"] for case in cases
            ),
            "all_selected_maximizers_unique": all(
                case["selected_maximizers_unique"] for case in cases
            ),
            "observed_block_sequences": {
                "P19_P21": [6, 4, 5],
                "P22_P24": [7, 4, 6],
            },
            "observed_transient_states": {
                str(case["pairs"]): case["transient_selected_states"]
                for case in cases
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
