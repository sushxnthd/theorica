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
    REPO_ROOT / "scripts/verify_qary_height_two_adaptivity_fourth_chamber.py"
    if REPO_ROOT != ROOT
    else ROOT / "verify_qary_height_two_adaptivity_fourth_chamber.py",
    "fourth_primary",
)
audit = load(
    REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_fourth_chamber.py"
    if REPO_ROOT != ROOT
    else ROOT / "audit_qary_height_two_adaptivity_fourth_chamber.py",
    "fourth_audit",
)


def test_fourth_chamber_order_is_sharp() -> None:
    for m in (7, 8, 41, 181):
        _, _, third, fourth, state, fixed = primary.thresholds(m)
        assert third < fourth < state < fixed


def test_fourth_hinge_formula() -> None:
    for m in (7, 8, 23, 181):
        *_, fourth, ceiling, _ = primary.thresholds(m)
        eta = fourth + (ceiling - fourth) / 2
        entry, _, _, _ = primary.check_setting(m, eta)
        assert primary.parse_fraction(entry["gap"]) == primary.predicted_gap(m, eta)


def test_boundary_signatures() -> None:
    for m in (7, 17, 181):
        *_, fourth, ceiling, _ = primary.thresholds(m)
        lower, _, _, _ = primary.check_setting(m, fourth)
        upper, _, _, _ = primary.check_setting(m, ceiling)
        assert lower["tied_states"] == [[m - 1, m - 3]]
        assert upper["tied_states"] == [[m - 2, m - 3]]
        assert lower["best_fixed_budgets"] == upper["best_fixed_budgets"] == [m]


def test_primary_and_independent_bellman_agree() -> None:
    for m in (7, 8, 19):
        *_, fourth, ceiling, _ = primary.thresholds(m)
        eta = fourth + (ceiling - fourth) / 3
        entry, _, _, _ = primary.check_setting(m, eta)
        value, _, _ = audit.bellman_value(m, eta)
        assert value == primary.parse_fraction(entry["adaptive_value"])


def test_independent_checker_has_no_optimizable_asserts() -> None:
    path = (
        REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_fourth_chamber.py"
        if REPO_ROOT != ROOT
        else ROOT / "audit_qary_height_two_adaptivity_fourth_chamber.py"
    )
    tree = ast.parse(path.read_text())
    assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))


def test_fourth_mass_identity_at_unseen_family() -> None:
    m = 191
    *_, fourth = primary.hinge_masses(m)
    assert primary.support_row(m, m - 1)[m - 3] == fourth
    assert fourth == Fraction(m * (m - 1) * (m - 2) ** 2 * (m - 3), 12) / primary.denominator(m)
