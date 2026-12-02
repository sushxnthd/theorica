from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


primary = load(
    ROOT / "scripts/verify_qary_height_two_adaptive_fixed_q_cap.py",
    "fixed_q_cap_primary",
)
audit = load(
    ROOT / "scripts/audit_qary_height_two_adaptive_fixed_q_cap.py",
    "fixed_q_cap_audit",
)


def test_sealed_horizons():
    for case in primary.SEALED:
        m = case["q"] // 2
        assert primary.unbounded_horizon(m, case["price"]) == case["h_inf"]
        assert primary.capped_horizon(m, case["price"]) == case["h_q"]


def test_cap_binds_without_changing_local_threshold():
    m = 64
    price = Fraction(1, 4)
    assert primary.unbounded_horizon(m, price) == 188
    assert primary.capped_horizon(m, price) == 64
    assert primary.probability(m, m - 1, 1) > price
    assert not primary.continues(m, m, 1, price)


def test_rows_match_forward_and_bellman():
    cases = [
        (13, Fraction(1, 4)),
        (17, Fraction(3, 5)),
        (23, Fraction(2, 5)),
        (31, Fraction(6, 5)),
    ]
    for m, price in cases:
        closed = primary.row_policy(m, price, cap=m)
        forward = audit.forward(m, price)
        bellman, _, _ = audit.bellman(m, price)
        assert closed["horizon"] == forward["max_draws"]
        assert closed["expected_draws"] == forward["mean_draws"]
        assert closed["expected_support"] == forward["mean_support"]
        assert closed["value"] == forward["value"] == bellman


def test_capped_adaptive_dominates_admissible_fixed_budgets():
    for m in range(2, 24):
        prices = [
            Fraction(1, 4),
            Fraction(2, 5),
            Fraction(3, 5),
            Fraction(4, 5),
            Fraction(6, 5),
        ]
        for price in prices:
            closed = primary.row_policy(m, price, cap=m)
            _, fixed = primary.best_fixed(m, price)
            assert closed["value"] >= fixed
