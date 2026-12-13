from __future__ import annotations

import ast
import importlib.util
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = ROOT / "scripts/verify_qary_height_two_global_best_fixed_hinge_decomposition.py"
AUDIT = ROOT / "scripts/audit_qary_height_two_global_best_fixed_hinge_decomposition.py"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_unseen_interior_comparator_change() -> None:
    primary = load(PRIMARY, "global_best_fixed_interior")
    m = 211
    eta = (primary.fixed_marginal(m, 37) + primary.fixed_marginal(m, 38)) / 2
    entry, _, _, _ = primary.check_setting(m, eta)
    assert entry["best_fixed_budgets"] == [37]
    assert entry["gap"] == entry["hinge_decompositions"][0]


def test_unseen_fixed_tie_has_cutoff_invariant_gap() -> None:
    primary = load(PRIMARY, "global_best_fixed_tie")
    m = 223
    entry, _, _, _ = primary.check_setting(m, primary.fixed_marginal(m, 41))
    assert entry["best_fixed_budgets"] == [40, 41]
    assert len(set(entry["hinge_decompositions"])) == 1


def test_root_tie_and_stop_immediately_region() -> None:
    primary = load(PRIMARY, "global_best_fixed_root")
    tied, _, _, _ = primary.check_setting(17, Fraction(1))
    stopped, _, _, _ = primary.check_setting(17, Fraction(1001, 1000))
    assert tied["best_fixed_budgets"] == [0, 1]
    assert tied["adaptive_value"] == "0/1"
    assert stopped["best_fixed_budgets"] == [0]
    assert stopped["adaptive_value"] == "0/1"


def test_previous_one_sided_law_is_recovered() -> None:
    primary = load(PRIMARY, "global_best_fixed_prior")
    m = 31
    eta = Fraction(7, 13) * primary.fixed_marginal(m, m)
    entry, _, _, _ = primary.check_setting(m, eta)
    assert entry["best_fixed_budgets"] == [m]
    assert entry["gap"] == entry["hinge_decompositions"][0]


def test_negative_price_refuses_scope_expansion() -> None:
    primary = load(PRIMARY, "global_best_fixed_refusal")
    control = primary.negative_price_refusal()
    assert control["classification"] == "refused-negative-price"


def test_verifiers_have_no_optimizable_asserts() -> None:
    for path in (PRIMARY, AUDIT):
        tree = ast.parse(path.read_text())
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
