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


def test_polya_propagation_matches_every_closed_row_through_q60() -> None:
    primary = load("verify_qary_height_two_conditional_support_polya.py")
    for m in range(1, 31):
        assert primary.propagate(m) == [primary.distribution(m, n) for n in range(m + 1)]


def test_direct_weighted_sequences_and_compositions() -> None:
    primary = load("verify_qary_height_two_conditional_support_polya.py")
    for m in range(1, 7):
        for n in range(m + 1):
            assert primary.direct_sequence_distribution(m, n) == primary.distribution(m, n)
    for m in range(1, 9):
        for n in range(m + 1):
            assert primary.direct_composition_counts(m, n) == primary.counts(m, n)


def test_every_budget_risk_is_pathwise_monotone() -> None:
    primary = load("verify_qary_height_two_conditional_support_polya.py")
    for m in range(1, 31):
        for budget in range(m + 1):
            risks = [primary.budget_risk(m, n, budget) for n in range(m + 1)]
            assert risks == sorted(risks)


def test_zero_import_weighted_path_audit_matches_sealed_rows() -> None:
    primary = load("verify_qary_height_two_conditional_support_polya.py")
    audit = load("audit_qary_height_two_conditional_support_polya.py")
    assert [primary.sealed_record(case) for case in primary.SEALED] == [
        audit.summarize(case) for case in audit.SEALED
    ]
    for m in range(1, 31):
        assert audit.weighted_rows(m) == primary.propagate(m)
        assert sum(audit.weighted_rows(m)[-1].values(), Fraction()) == 1
