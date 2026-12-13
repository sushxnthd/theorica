from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name: str):
    path = ROOT / "scripts" / name
    spec = importlib.util.spec_from_file_location(path.stem, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_integer_boundary_matches_direct_rational_maximization() -> None:
    primary = load("verify_qary_height_two_support_utility_policy.py")
    for m in range(2, 31):
        for price in primary.price_grid(m):
            assert primary.optimal_budgets(m, price) == primary.direct_optimal_budgets(
                m, price
            )


def test_coordinate_dp_independently_matches_closed_means() -> None:
    primary = load("verify_qary_height_two_support_utility_policy.py")
    audit = load("audit_qary_height_two_support_utility_policy.py")
    for m in range(2, 16):
        for mass in range(m + 1):
            assert audit.dp_expected_support(m, mass) == primary.expected_support(m, mass)


def test_zero_full_interior_and_exact_tie_regimes() -> None:
    primary = load("verify_qary_height_two_support_utility_policy.py")
    assert primary.optimal_budgets(41, Fraction(1, 4)) == (41,)
    assert primary.optimal_budgets(43, Fraction(3, 2)) == (0,)
    assert primary.optimal_budgets(45, Fraction(2, 5)) == (26,)
    assert primary.optimal_budgets(47, Fraction(1081, 1770)) == (13, 14)


def test_sealed_cases_match_zero_import_audit() -> None:
    primary = load("verify_qary_height_two_support_utility_policy.py")
    audit = load("audit_qary_height_two_support_utility_policy.py")
    assert [primary.sealed_record(case) for case in primary.SEALED] == [
        {
            **audit.audit_case(case),
            "expected_support": [
                [
                    primary.expected_support(case[0] // 2, n).numerator,
                    primary.expected_support(case[0] // 2, n).denominator,
                ]
                for n in case[2]
            ],
        }
        for case in audit.SEALED
    ]
