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


def test_first_passage_formula_matches_integer_path_audit() -> None:
    primary = load("verify_qary_height_two_support_hitting_time.py")
    audit = load("audit_qary_height_two_support_hitting_time.py")
    for m in range(1, 21):
        rows = audit.weighted_rows(m, m)
        for target in range(1, m + 1):
            previous = Fraction()
            for n, row in enumerate(rows):
                current = audit.cdf(row, target)
                assert current == primary.hitting_cdf(m, target, n)
                assert current - previous == primary.hitting_mass(m, target, n)
                previous = current


def test_binary_planner_returns_only_minimal_valid_budgets() -> None:
    primary = load("verify_qary_height_two_support_hitting_time.py")
    for m in range(1, 31):
        for target in range(1, m + 1):
            for confidence in (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
                budget = primary.minimal_valid_budget(m, target, confidence)
                if budget is None:
                    assert primary.hitting_cdf(m, target, m) < confidence
                else:
                    assert primary.hitting_cdf(m, target, budget) >= confidence
                    assert budget == 0 or primary.hitting_cdf(m, target, budget - 1) < confidence


def test_full_support_and_mean_boundaries_are_exact() -> None:
    primary = load("verify_qary_height_two_support_hitting_time.py")
    for m in range(2, 31):
        assert primary.hitting_cdf(m, m, m) == primary.full_support_success(m)
        assert primary.expected_hitting_time(m, m) is None
        for target in range(1, m):
            summed = 1 + sum(
                (primary.fixed_support_time_sum(m, k) for k in range(1, target)),
                Fraction(),
            )
            assert summed == primary.expected_hitting_time(m, target)


def test_direct_sequences_and_sealed_negative_cases() -> None:
    primary = load("verify_qary_height_two_support_hitting_time.py")
    audit = load("audit_qary_height_two_support_hitting_time.py")
    for m in range(2, 5):
        for target in range(2, m + 1):
            for n in range(target, m + 1):
                assert primary.direct_sequence_mass(m, target, n) == primary.hitting_mass(
                    m, target, n
                )
    assert [primary.sealed_record(case) for case in primary.SEALED] == [
        audit.audit_case(case) for case in audit.SEALED
    ]
