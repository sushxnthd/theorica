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
    ROOT / "scripts/verify_qary_height_two_adaptive_stopping_hypergeometric.py",
    "hypergeom_primary",
)
audit = load(
    ROOT / "scripts/audit_qary_height_two_adaptive_stopping_hypergeometric.py",
    "hypergeom_audit",
)


def test_sealed_horizon_predictions():
    cases = [
        (57, Fraction(1, 3), 111),
        (59, Fraction(3, 5), 38),
        (61, Fraction(6, 5), 0),
        (63, Fraction(31, 40), 17),
    ]
    for m, price, expected in cases:
        assert primary.horizon(m, price) == expected
        assert audit.predicted_horizon(m, price) == expected
        assert audit.forward(m, price)["max_draws"] == expected


def test_closed_rows_match_independent_forward_moments():
    for m in range(2, 25):
        for price in [
            Fraction(1, 4),
            Fraction(2, 5),
            Fraction(3, 5),
            Fraction(4, 5),
            Fraction(1),
            Fraction(3, 2),
        ]:
            closed = primary.closed_policy(m, price)
            independent = audit.forward(m, price)
            assert closed["expected_draws"] == independent["mean_draws"]
            assert closed["expected_support"] == independent["mean_support"]
            assert closed["value"] == independent["value"]


def test_exact_boundary_stops_on_tie():
    m = 63
    price = Fraction(31, 40)
    assert primary.probability(m, 17, 1) == price
    assert not primary.continues(m, 17, 1, price)
    assert primary.continues(m, 16, 1, price)


def test_value_identity_and_bellman_agreement():
    for m, price in [
        (13, Fraction(1, 3)),
        (17, Fraction(3, 5)),
        (23, Fraction(4, 5)),
    ]:
        closed = primary.closed_policy(m, price)
        assert closed["value"] == (
            closed["expected_support"] - price * closed["expected_draws"]
        )
        assert closed["value"] == primary.bellman_value(
            m, price, closed["horizon"]
        )
