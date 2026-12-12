from __future__ import annotations

import ast
import importlib.util
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY_PATH = ROOT / "scripts/verify_qary_height_two_global_adaptivity_hinge_sum.py"
AUDIT_PATH = ROOT / "scripts/audit_qary_height_two_global_adaptivity_hinge_sum.py"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_unseen_m211_nonchamber_price() -> None:
    primary = load(PRIMARY_PATH, "global_hinge_unseen")
    m = 211
    eta = Fraction(37, 83) * primary.fixed_ceiling(m)
    entry, _ = primary.check_setting(m, eta)
    assert entry["gap"] == entry["predicted_gap"]
    assert entry["best_fixed_budgets"] == [m]


def test_endpoint_is_sharp_fixed_comparator_tie() -> None:
    primary = load(PRIMARY_PATH, "global_hinge_endpoint")
    m = 43
    entry, _ = primary.check_setting(m, primary.fixed_ceiling(m))
    assert entry["best_fixed_budgets"] == [m - 1, m]


def test_above_endpoint_refuses_global_best_fixed_claim() -> None:
    primary = load(PRIMARY_PATH, "global_hinge_refusal")
    control = primary.out_of_scope_control()
    assert control["best_fixed_budgets"] == [22]
    assert control["classification"] == "refused-best-fixed-comparator-changed"


def test_pathwise_discovery_probability_strictly_decreases() -> None:
    primary = load(PRIMARY_PATH, "global_hinge_monotone")
    assert primary.check_pathwise_monotonicity(97) > 0


def test_ninth_chamber_is_recovered_inside_global_law() -> None:
    primary = load(PRIMARY_PATH, "global_hinge_ninth")
    m = 31
    lower = Fraction(4, 2 * m - 3)
    upper = Fraction(4, 2 * m - 4)
    eta = lower + Fraction(7, 13) * (upper - lower)
    entry, _ = primary.check_setting(m, eta)
    states = (
        (m - 1, m - 1),
        (m - 1, m - 2),
        (m - 2, m - 2),
        (m - 1, m - 3),
        (m - 2, m - 3),
        (m - 3, m - 3),
        (m - 1, m - 4),
        (m - 2, m - 4),
        (m - 3, m - 4),
    )
    expected = sum(
        primary.support_row(m, n)[r] * (eta - primary.discovery(m, n, r))
        for n, r in states
    )
    assert entry["gap"] == primary.fs(expected)


def test_verifiers_have_no_optimizable_asserts() -> None:
    for path in (PRIMARY_PATH, AUDIT_PATH):
        tree = ast.parse(path.read_text())
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
