from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AUDIT_SOURCE = ROOT / "scripts/audit_three_query_constraint_generation.py"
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


def coefficients(residue: int, m: int) -> tuple[int, int, int]:
    if residue == 0:
        a = 648 * m**4 - 324 * m**3 + 378 * m**2 - 75 * m + 3
        b = 3456 * m**5 - 3240 * m**4 + 828 * m**3 + 470 * m**2 - 59 * m + 3
        c = -1944 * m**6 + 3996 * m**5 - 2754 * m**4 + 681 * m**3 + 12 * m**2 + 9 * m
        return a, b, c
    if residue == 1:
        a = 648 * m**4 + 972 * m**3 + 702 * m**2 + 201 * m + 18
        b = 3456 * m**5 + 1944 * m**4 + 396 * m**3 + 538 * m**2 + 289 * m + 42
        c = -1944 * m**6 - 1188 * m**5 - 270 * m**4 - 219 * m**3 - 117 * m**2 - 18 * m
        return a, b, c
    a = 648 * m**4 + 1620 * m**3 + 1782 * m**2 + 927 * m + 180
    b = 3456 * m**5 + 7992 * m**4 + 7236 * m**3 + 3690 * m**2 + 1299 * m + 248
    c = -1944 * m**6 - 4428 * m**5 - 3942 * m**4 - 1857 * m**3 - 555 * m**2 - 94 * m
    return a, b, c


def envelope(pairs: int, first: int, support: int) -> Fraction:
    p, s, r = pairs, first, support
    q = (
        8 * p**5 - 28 * p**4 + 8 * p**3 * r * s + 8 * p**3 * r
        + 8 * p**3 * s + 34 * p**3 - 12 * p**2 * r * s + 3 * p**2
        + 6 * p * r * s - 2 * p * r - 2 * p * s + p - r * s
    )
    tail = (
        8 * p**5 + 8 * p**4 * s - 20 * p**4 - 12 * p**3 * s + 26 * p**3
        + 18 * p**2 * s + p**2 - 9 * p * s + 3 * p + s
    )
    denominator = (p - 2) * (2 * p - 1) * (2 * p + 1) * (s + 1 - p) * tail
    return Fraction(6 * (r - 1) * (r - s) * q, denominator)


def violations(audit, pairs, price, point, retained):
    return [
        {
            "support": support,
            "violation": audit.fs(
                audit.regret(pairs, pairs - 1, support, price, point[:7]) - point[7]
            ),
        }
        for support in range(1, pairs)
        if support not in retained
    ]


def maxima(audit, rows):
    maximum = max(audit.f(row["violation"]) for row in rows)
    return [row["support"] for row in rows if audit.f(row["violation"]) == maximum], maximum


def execute(primary: dict[str, object]) -> dict[str, object]:
    audit = load_audit_source()
    need(primary["schema"] == "theorica.three-query-second-pivot-radical-result/1", "schema mismatch")
    need(primary["protocol_commit"] == PROTOCOL_COMMIT, "protocol mismatch")
    cases = primary["cases"]
    need([case["pairs"] for case in cases] == list(FROZEN), "case block changed")
    transitions = {}

    for case in cases:
        pairs = case["pairs"]
        first, frozen_second = FROZEN[pairs]
        price = Fraction(1, 2 * pairs - 1)
        need((case["draws"], case["lower"], case["upper"], audit.f(case["price"])) == (pairs - 1, 1, pairs - 1, price), "family mismatch")

        endpoint_point = audit.verify_lp(pairs, pairs - 1, price, case["endpoint_certificate"])
        endpoint_rows = violations(audit, pairs, price, endpoint_point, (1, pairs - 1))
        need(endpoint_rows == case["endpoint_omitted_violations"], "endpoint table mismatch")
        first_maximizers, first_maximum = maxima(audit, endpoint_rows)
        need(first_maximizers == [first] == [case["first_pivot"]], "first pivot mismatch")
        need(first_maximum == audit.f(case["first_maximum_violation"]), "first maximum mismatch")

        point = audit.verify_lp(pairs, pairs - 1, price, case["post_first_certificate"])
        retained = (1, first, pairs - 1)
        rows = violations(audit, pairs, price, point, retained)
        need(rows == case["omitted_violations"], "omitted table mismatch")
        observed, maximum = maxima(audit, rows)
        need(observed == case["observed_maximizers"] == [frozen_second], "global maximizer mismatch")
        need(maximum == audit.f(case["maximum_violation"]), "maximum value mismatch")

        radical = case["radical"]
        residue, m = pairs % 3, pairs // 3
        a, b, c = coefficients(residue, m)
        need((radical["residue"], radical["m"]) == (residue, m), "residue encoding mismatch")
        need((radical["A"], radical["B"], radical["C"]) == (a, b, c), "coefficient mismatch")
        need(a > 0 and b > 0 and c < 0, "quadratic chamber mismatch")
        discriminant = b * b - 4 * a * c
        root_floor = math.isqrt(discriminant)
        square = root_floor * root_floor == discriminant
        numerator = -b + root_floor
        denominator = 2 * a
        integral = square and numerator % denominator == 0
        root_integer = numerator // denominator if integral else None
        tie = integral and 1 <= root_integer < first
        predicted = [root_integer, root_integer + 1] if tie else [numerator // denominator + 1]
        need(radical["discriminant"] == discriminant, "discriminant mismatch")
        need(radical["sqrt_floor"] == root_floor, "integer square-root mismatch")
        need(radical["perfect_square"] == square, "square flag mismatch")
        need(radical["integral_root"] == integral, "integral-root flag mismatch")
        need(radical["root_integer"] == root_integer, "root integer mismatch")
        need(radical["tie"] == tie, "tie flag mismatch")
        need(radical["predicted_maximizers"] == predicted == observed, "radical prediction mismatch")
        need(radical["predicted_unique_pivot"] == frozen_second, "unique pivot mismatch")
        need(not tie, "unexpected tie in frozen block")

        g_before = a * (frozen_second - 1) ** 2 + b * (frozen_second - 1) + c
        g_at = a * frozen_second**2 + b * frozen_second + c
        need(g_before == case["g_before_pivot"] < 0, "left sign mismatch")
        need(g_at == case["g_at_pivot"] > 0, "right sign mismatch")

        reported_envelope = {row["support"]: audit.f(row["value"]) for row in case["envelope_values"]}
        for support in range(2, first):
            symbolic = envelope(pairs, first, support)
            observed_value = next(audit.f(row["violation"]) for row in rows if row["support"] == support)
            need(symbolic == observed_value == reported_envelope[support], "envelope mismatch")
        need(case["midpoint_supported"] == (case["midpoint"] == frozen_second), "midpoint flag mismatch")
        transitions[str(pairs)] = [first, frozen_second]

    summary = primary["summary"]
    need(summary["cases_verified"] == 9, "case count mismatch")
    for key in ("all_first_pivots_match", "all_radical_predictions_match", "all_global_second_pivots_unique", "all_envelope_values_match", "all_tie_checks_negative"):
        need(summary[key] is True, f"summary flag failed: {key}")
    need(summary["same_first_pivot_residue_split"] == {"first_pivot": 78, "second_pivots": {"235": 41, "236": 41, "237": 40}}, "residue split mismatch")
    need(summary["sealed_holdouts_opened"] is False, "sealed holdout opened")

    return {
        "schema": "theorica.three-query-second-pivot-radical-audit/1",
        "status": "PASS_INDEPENDENT_RADICAL_SECOND_PIVOT_AUDIT",
        "protocol_commit": PROTOCOL_COMMIT,
        "cases_verified": len(cases),
        "transitions": transitions,
        "same_first_pivot_residue_split_verified": True,
        "all_primal_dual_certificates_valid": True,
        "all_omitted_violations_reconstructed": True,
        "all_radical_tie_checks_reconstructed": True,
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
    print(json.dumps({"status": result["status"], "sha256": hashlib.sha256(payload.encode()).hexdigest()}, sort_keys=True))


if __name__ == "__main__":
    main()
