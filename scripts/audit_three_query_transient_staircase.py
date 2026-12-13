from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AUDIT_SOURCE = ROOT / "scripts/audit_three_query_constraint_generation.py"
PROTOCOL_COMMIT = "4559878fa5bdb3e56890bed4aa60b0bce1606365"


class AuditError(ValueError):
    pass


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def load_audit_source():
    spec = importlib.util.spec_from_file_location("independent_audit", AUDIT_SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load independent constraint audit")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def execute(primary: dict[str, object]) -> dict[str, object]:
    audit = load_audit_source()
    need(
        primary["schema"]
        == "theorica.three-query-transient-staircase-result/1",
        "schema mismatch",
    )
    need(primary["protocol_commit"] == PROTOCOL_COMMIT, "protocol mismatch")
    cases = primary["cases"]
    need([case["pairs"] for case in cases] == list(range(19, 25)), "case set changed")

    observed_sequences = {}
    observed_active = {}
    observed_transient = {}
    maximum_violation_sequences = {}
    for case in cases:
        pairs = case["pairs"]
        draws = pairs - 1
        lower, upper = 1, pairs - 1
        price = Fraction(1, 2 * pairs - 1)
        need(
            (
                case["draws"],
                case["lower"],
                case["upper"],
                audit.f(case["price"]),
            )
            == (draws, lower, upper, price),
            "family parameter mismatch",
        )

        retained = [lower, upper]
        sequence = []
        maxima = []
        terminal_point = None
        for iteration in case["iterations"]:
            need(iteration["retained_states"] == sorted(retained), "retained mismatch")
            point = audit.verify_lp(
                pairs, draws, price, iteration["certificate"]
            )
            omitted = []
            for support in range(lower, upper + 1):
                if support in retained:
                    continue
                violation = (
                    audit.regret(pairs, draws, support, price, point[:7])
                    - point[7]
                )
                omitted.append(
                    {"support": support, "violation": audit.fs(violation)}
                )
            need(omitted == iteration["omitted_violations"], "violation table mismatch")
            positive = [
                row for row in omitted if audit.f(row["violation"]) > 0
            ]
            if not positive:
                need(iteration["selected"] is None, "terminal state selected")
                need(iteration["maximizers"] == [], "terminal maximizer present")
                need(
                    audit.f(iteration["maximum_positive_violation"]) == 0,
                    "terminal violation positive",
                )
                terminal_point = point
                continue
            maximum = max(audit.f(row["violation"]) for row in positive)
            maximizers = sorted(
                row["support"]
                for row in positive
                if audit.f(row["violation"]) == maximum
            )
            need(len(maximizers) == 1, "selected maximizer not unique")
            need(iteration["maximizers"] == maximizers, "maximizer mismatch")
            need(iteration["selected"] == maximizers[0], "selection mismatch")
            need(
                audit.f(iteration["maximum_positive_violation"]) == maximum,
                "maximum value mismatch",
            )
            sequence.append(maximizers[0])
            maxima.append(audit.fs(maximum))
            retained.append(maximizers[0])

        need(terminal_point is not None, "terminal certificate absent")
        need(sequence == case["selected_sequence"], "trace sequence mismatch")
        need(len(sequence) == case["addition_count"], "addition count mismatch")
        full_point = audit.verify_lp(
            pairs, draws, price, case["full_certificate"]
        )
        need(terminal_point[7] == full_point[7], "terminal/full optimum mismatch")
        need(case["terminal_equals_full"] is True, "terminal equality flag false")
        active = [
            support
            for support in range(lower, upper + 1)
            if audit.regret(pairs, draws, support, price, full_point[:7])
            == full_point[7]
        ]
        need(active == case["active_states"], "active support mismatch")
        transient = [support for support in sequence if support not in active]
        need(
            transient == case["transient_selected_states"],
            "transient support mismatch",
        )

        k = (pairs - 4) // 3
        expected_sequence = [k + 1, *range(3, k + 1)]
        expected_transient = list(range(3, k))
        need(
            case["frozen_expected_selected_sequence"] == expected_sequence,
            "frozen sequence encoding changed",
        )
        need(
            case["frozen_expected_transient_states"] == expected_transient,
            "frozen transient encoding changed",
        )
        need(
            case["frozen_expected_addition_count"] == k - 1,
            "frozen count encoding changed",
        )
        need(sequence != expected_sequence, "required frozen falsification absent")
        need(transient != expected_transient, "transient falsification absent")
        need(len(sequence) != k - 1, "addition-count falsification absent")
        need(active == [k, k + 1, upper], "active staircase failed")

        observed_sequences[str(pairs)] = sequence
        observed_active[str(pairs)] = active
        observed_transient[str(pairs)] = transient
        maximum_violation_sequences[str(pairs)] = maxima

    need(
        all(observed_sequences[str(p)] == [6, 4, 5] for p in range(19, 22)),
        "P19-P21 block mismatch",
    )
    need(
        all(observed_sequences[str(p)] == [7, 4, 6] for p in range(22, 25)),
        "P22-P24 block mismatch",
    )
    summary = primary["summary"]
    need(summary["terminal_equals_full"] is True, "terminal summary failed")
    need(
        summary["active_support_staircase_supported"] is True,
        "active-support summary failed",
    )
    need(
        summary["frozen_selected_sequence_supported"] is False,
        "sequence falsification missing",
    )
    need(
        summary["frozen_transient_staircase_supported"] is False,
        "transient falsification missing",
    )
    need(
        summary["frozen_addition_count_supported"] is False,
        "count falsification missing",
    )
    need(
        summary["all_selected_maximizers_unique"] is True,
        "uniqueness summary failed",
    )
    need(summary["sealed_holdouts_opened"] is False, "sealed holdout opened")

    return {
        "schema": "theorica.three-query-transient-staircase-audit/1",
        "status": "PASS_INDEPENDENT_FALSIFICATION_AUDIT",
        "protocol_commit": PROTOCOL_COMMIT,
        "cases_verified": len(cases),
        "selected_sequences": observed_sequences,
        "active_supports": observed_active,
        "transient_states": observed_transient,
        "maximum_positive_violation_sequences": maximum_violation_sequences,
        "frozen_transient_staircase_falsified": True,
        "active_support_staircase_supported": True,
        "production_imports": [],
        "shared_audit_module": "scripts/audit_three_query_constraint_generation.py",
        "sealed_holdouts_opened": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    primary = json.loads(args.primary.read_text(encoding="utf-8"))
    result = execute(primary)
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
