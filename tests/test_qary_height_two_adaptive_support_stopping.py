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
    ROOT / "scripts" / "verify_qary_height_two_adaptive_support_stopping.py",
    "adaptive_primary",
)
audit = load(
    ROOT / "scripts" / "audit_qary_height_two_adaptive_support_stopping.py",
    "adaptive_audit",
)


def test_sealed_actions_and_tie():
    assert primary.threshold_actions(49, 0, 0, Fraction(1, 4)) == ("continue",)
    assert primary.threshold_actions(49, 40, 30, Fraction(1, 4)) == ("stop",)
    assert primary.threshold_actions(51, 0, 0, Fraction(3, 2)) == ("stop",)
    assert primary.threshold_actions(53, 20, 10, Fraction(2, 5)) == ("continue",)
    assert primary.threshold_actions(53, 40, 20, Fraction(2, 5)) == ("stop",)
    assert primary.threshold_actions(55, 13, 7, Fraction(12, 17)) == (
        "continue",
        "stop",
    )


def test_bellman_independent_agreement():
    for m, price in [
        (7, Fraction(1, 4)),
        (11, Fraction(2, 5)),
        (17, Fraction(12, 17)),
        (23, Fraction(3, 2)),
    ]:
        table, _, _ = audit.solve(m, price)
        for (n, r), (_, actions) in table.items():
            assert actions == primary.threshold_actions(m, n, r, price)
        assert table[0, 0][0] == primary.forward_policy(m, price)["value"]


def test_adaptive_value_dominates_fixed_budget():
    for m in range(2, 25):
        for price in [Fraction(1, 4), Fraction(2, 5), Fraction(1), Fraction(3, 2)]:
            adaptive = primary.forward_policy(m, price)["value"]
            assert adaptive >= primary.best_fixed(m, price)["value"]


def test_preserved_zero_price_boundary():
    for m in range(2, 25):
        for n in range(1, 2 * m + 1):
            assert primary.discovery_probability(m, n, m) == 0
    # At full support and zero price, any number of further draws has zero
    # incremental reward and zero incremental cost.  This is the counterexample
    # that forced the corrected protocol.
