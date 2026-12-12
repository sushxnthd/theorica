from __future__ import annotations

import ast
import importlib.util
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent if (ROOT.parent / "scripts").is_dir() else ROOT


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


primary = load(
    REPO_ROOT / "scripts/verify_qary_height_two_adaptivity_third_chamber.py"
    if REPO_ROOT != ROOT
    else ROOT / "verify_qary_height_two_adaptivity_third_chamber.py",
    "third_primary",
)
audit = load(
    REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_third_chamber.py"
    if REPO_ROOT != ROOT
    else ROOT / "audit_qary_height_two_adaptivity_third_chamber.py",
    "third_audit",
)


def test_three_ceiling_mechanisms() -> None:
    for m, relation in ((5, "fixed"), (6, "equal"), (7, "state"), (41, "state")):
        _, _, third, state, fixed, ceiling = primary.thresholds(m)
        assert third < ceiling
        if relation == "fixed":
            assert ceiling == fixed < state
        elif relation == "equal":
            assert ceiling == fixed == state
        else:
            assert ceiling == state < fixed


def test_third_hinge_formula() -> None:
    for m in (5, 6, 7, 23):
        _, _, third, _, _, ceiling = primary.thresholds(m)
        eta = third + (ceiling - third) / 2
        entry, _, _, _ = primary.check_setting(m, eta)
        assert primary.parse_fraction(entry["gap"]) == primary.predicted_gap(m, eta)


def test_boundary_signatures_and_budget_ties() -> None:
    for m in (5, 6, 17):
        _, _, third, state, fixed, ceiling = primary.thresholds(m)
        lower, _, _, _ = primary.check_setting(m, third)
        upper, _, _, _ = primary.check_setting(m, ceiling)
        assert lower["tied_states"] == [[m - 2, m - 2]]
        assert lower["negative_states"] == [[m - 1, m - 2], [m - 1, m - 1]]
        if ceiling == state:
            assert upper["tied_states"] == [[m - 1, m - 3]]
        if ceiling == fixed:
            assert upper["best_fixed_budgets"] == [m - 1, m]
        else:
            assert upper["best_fixed_budgets"] == [m]


def test_primary_and_independent_bellman_agree() -> None:
    for m in (5, 6, 19):
        _, _, third, _, _, ceiling = primary.thresholds(m)
        eta = third + (ceiling - third) / 3
        entry, _, _, _ = primary.check_setting(m, eta)
        value, _, _ = audit.bellman_value(m, eta)
        assert value == primary.parse_fraction(entry["adaptive_value"])


def test_independent_checker_has_no_optimizable_asserts() -> None:
    path = (
        REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_third_chamber.py"
        if REPO_ROOT != ROOT
        else ROOT / "audit_qary_height_two_adaptivity_third_chamber.py"
    )
    tree = ast.parse(path.read_text())
    assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))


def test_mass_identity_at_unseen_family() -> None:
    m = 167
    first, second, third = primary.masses(m)
    assert primary.support_row(m, m - 1)[m - 1] == first
    assert primary.support_row(m, m - 1)[m - 2] == second
    assert primary.support_row(m, m - 2)[m - 2] == third
    assert third == Fraction(m * (m - 1), 1) / primary.denominator(m)
