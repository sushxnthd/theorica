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
    ROOT / "scripts/verify_qary_height_two_fixed_q_price_phase.py",
    "fixed_q_price_phase_primary",
)
audit = load(
    ROOT / "scripts/audit_qary_height_two_fixed_q_price_phase.py",
    "fixed_q_price_phase_audit",
)


def test_exact_phase_boundaries():
    for m in range(3, 41):
        low = primary.lower_boundary(m)
        high = primary.upper_boundary(m)
        assert primary.phase(m, low) == "full_budget_cap"
        assert primary.phase(m, (low + high) / 2) == "strict_adaptive_cap"
        assert primary.phase(m, high) == "extension_exact"
        assert (primary.unbounded_horizon(m, low) > m)
        assert primary.unbounded_horizon(m, high) == m


def test_q4_degenerate_overlap_has_no_adaptive_gain():
    m = 2
    low = primary.lower_boundary(m)
    high = primary.upper_boundary(m)
    assert high < low
    prices = [
        high / 2,
        high,
        (high + low) / 2,
        low,
        (low + 1) / 2,
    ]
    for price in prices:
        run = primary.evaluate(m, price)
        assert Fraction(*map(int, run["adaptive_gain"].split("/"))) == 0
        assert run["phase"].startswith("degenerate_")


def test_full_budget_and_strict_adaptive_phases():
    for m in [7, 13, 29]:
        low = primary.lower_boundary(m)
        high = primary.upper_boundary(m)
        at_low = primary.evaluate(m, low)
        assert Fraction(*map(int, at_low["adaptive_gain"].split("/"))) == 0
        middle = primary.evaluate(m, (low + high) / 2)
        assert Fraction(*map(int, middle["adaptive_gain"].split("/"))) > 0


def test_extension_scope_certificate():
    for m in [11, 23, 37]:
        low = primary.lower_boundary(m)
        high = primary.upper_boundary(m)
        assert primary.extension_gap_certificate(m, low) > 0
        assert primary.extension_gap_certificate(m, high) == 0


def test_row_forward_bellman_agreement():
    for m, price in [
        (17, Fraction(1, 33)),
        (19, Fraction(1, 20)),
        (23, Fraction(11, 46)),
        (31, Fraction(1, 2)),
    ]:
        row = primary.row_policy(m, price)
        forward = audit.forward(m, price)
        bellman, _, _ = audit.bellman(m, price)
        assert row["value"] == forward["value"] == bellman
        assert row["expected_draws"] == forward["draws"]
        assert row["expected_support"] == forward["support"]
