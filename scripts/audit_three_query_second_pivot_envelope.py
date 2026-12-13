from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AUDIT_SOURCE = ROOT / "scripts/audit_three_query_constraint_generation.py"
PROTOCOL_COMMIT = "cfcb335a991d2a8f384f79c4450bc425370d2101"
EXPECTED = {
    122: (40, 21),
    123: (40, 21),
    124: (41, 22),
    125: (41, 22),
    126: (41, 22),
    127: (42, 22),
    128: (42, 22),
    129: (42, 22),
}


class AuditError(ValueError):
    pass


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def load_audit_source():
    spec = importlib.util.spec_from_file_location("independent_audit", AUDIT_SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load independent LP audit primitives")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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


def reconstructed_violations(audit, pairs, price, point, retained):
    return [
        {
            "support": support,
            "violation": audit.fs(
                audit.regret(pairs, pairs - 1, support, price, point[:7])
                - point[7]
            ),
        }
        for support in range(1, pairs)
        if support not in retained
    ]


def unique_maximum(audit, rows):
    maximum = max(audit.f(row["violation"]) for row in rows)
    maximizers = [
        row["support"]
        for row in rows
        if audit.f(row["violation"]) == maximum
    ]
    need(maximum > 0 and len(maximizers) == 1, "non-unique or non-positive maximum")
    return maximizers[0], maximum


def execute(primary: dict[str, object]) -> dict[str, object]:
    audit = load_audit_source()
    need(
        primary["schema"]
        == "theorica.three-query-second-pivot-envelope-result/1",
        "schema mismatch",
    )
    need(primary["protocol_commit"] == PROTOCOL_COMMIT, "protocol mismatch")
    cases = primary["cases"]
    need([case["pairs"] for case in cases] == list(EXPECTED), "case block changed")

    transitions = {}
    delta_signs = {}
    for case in cases:
        pairs = case["pairs"]
        expected_first, expected_second = EXPECTED[pairs]
        price = Fraction(1, 2 * pairs - 1)
        need(
            (
                case["draws"],
                case["lower"],
                case["upper"],
                audit.f(case["price"]),
            )
            == (pairs - 1, 1, pairs - 1, price),
            "family parameter mismatch",
        )

        endpoint_point = audit.verify_lp(
            pairs, pairs - 1, price, case["endpoint_certificate"]
        )
        endpoint_rows = reconstructed_violations(
            audit, pairs, price, endpoint_point, (1, pairs - 1)
        )
        need(
            endpoint_rows == case["endpoint_omitted_violations"],
            "endpoint violation table mismatch",
        )
        first, first_value = unique_maximum(audit, endpoint_rows)
        need(first == case["first_pivot"] == expected_first, "first pivot mismatch")
        need(
            first_value == audit.f(case["first_maximum_violation"]),
            "first maximum mismatch",
        )

        retained = (1, first, pairs - 1)
        point = audit.verify_lp(
            pairs, pairs - 1, price, case["after_first_certificate"]
        )
        need(all(value == 1 for value in point[:5]), "basis chamber mismatch")
        need(all(0 < value < 1 for value in point[5:7]), "fractional chamber mismatch")
        rows = reconstructed_violations(audit, pairs, price, point, retained)
        need(rows == case["omitted_violations"], "omitted violation table mismatch")

        reported_envelope = {
            row["support"]: audit.f(row["value"])
            for row in case["envelope_values"]
        }
        values = {
            support: envelope(pairs, first, support)
            for support in range(1, first + 1)
        }
        for support in range(2, first):
            solver_value = next(
                audit.f(row["violation"])
                for row in rows
                if row["support"] == support
            )
            need(values[support] == solver_value, "symbolic/LP mismatch")
            need(values[support] == reported_envelope[support], "reported envelope mismatch")

        deltas = {
            support: values[support + 1] - values[support]
            for support in range(1, first)
        }
        second_differences = {
            support: deltas[support + 1] - deltas[support]
            for support in range(1, first - 1)
        }
        reported_deltas = {
            row["support"]: audit.f(row["value"])
            for row in case["forward_differences"]
        }
        reported_seconds = {
            row["support"]: audit.f(row["value"])
            for row in case["second_differences"]
        }
        need(deltas == reported_deltas, "forward-difference table mismatch")
        need(second_differences == reported_seconds, "second-difference table mismatch")
        need(all(value < 0 for value in second_differences.values()), "not strictly concave")
        first_negative = next(r for r, value in deltas.items() if value < 0)
        need(first_negative == expected_second, "difference-rule pivot mismatch")
        need(deltas[expected_second - 1] > 0, "left sign is not positive")
        need(deltas[expected_second] < 0, "right sign is not negative")
        need(
            audit.f(case["delta_before_selected"]) == deltas[expected_second - 1]
            and audit.f(case["delta_at_selected"]) == deltas[expected_second],
            "reported local signs mismatch",
        )

        second, second_value = unique_maximum(audit, rows)
        need(second == case["second_pivot"] == expected_second, "second pivot mismatch")
        need(
            second_value == audit.f(case["second_maximum_violation"]),
            "second maximum mismatch",
        )
        need(
            case["midpoint_rule_supported"]
            == (case["naive_midpoint"] == second),
            "midpoint flag mismatch",
        )
        transitions[str(pairs)] = [first, second]
        delta_signs[str(pairs)] = {
            "before": audit.fs(deltas[second - 1]),
            "at": audit.fs(deltas[second]),
        }

    summary = primary["summary"]
    need(summary["cases_verified"] == 8, "case-count summary mismatch")
    for key in (
        "first_pivots_match",
        "envelope_matches_every_interior_violation",
        "strict_discrete_concavity",
        "unique_global_second_maximizers",
        "frozen_second_pivots_match",
        "midpoint_first_fails_at_124_in_frozen_block",
    ):
        need(summary[key] is True, f"summary flag failed: {key}")
    need(summary["sealed_holdouts_opened"] is False, "sealed holdout opened")

    return {
        "schema": "theorica.three-query-second-pivot-envelope-audit/1",
        "status": "PASS_INDEPENDENT_SECOND_PIVOT_ENVELOPE_AUDIT",
        "protocol_commit": PROTOCOL_COMMIT,
        "cases_verified": len(cases),
        "transitions": transitions,
        "local_delta_signs": delta_signs,
        "all_primal_dual_certificates_valid": True,
        "all_omitted_violations_reconstructed": True,
        "all_interior_envelope_values_reconstructed": True,
        "strict_discrete_concavity_verified": True,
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
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
