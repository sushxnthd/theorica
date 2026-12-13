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
    REPO_ROOT / "scripts/verify_qary_height_two_adaptivity_fifth_chamber.py",
    "fifth_primary",
)
audit = load(
    REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_fifth_chamber.py",
    "fifth_audit",
)


def test_fifth_chamber_order_is_sharp() -> None:
    for m in (8, 9, 41, 191):
        _, _, _, fourth, fifth, state, next_final, fixed = primary.thresholds(m)
        assert fourth < fifth < state < next_final <= fixed
        assert (next_final == fixed) == (m == 8)


def test_m7_is_prospectively_excluded_by_fixed_boundary() -> None:
    *_, state, _, fixed = primary.thresholds(7)
    assert fixed < state


def test_fifth_hinge_formula() -> None:
    for m in (8, 9, 23, 191):
        *_, lower, upper, _, _ = primary.thresholds(m)
        eta = lower + (upper - lower) / 2
        entry, _, _, _ = primary.check_setting(m, eta)
        assert primary.parse_fraction(entry["gap"]) == primary.predicted_gap(m, eta)


def test_boundary_signatures() -> None:
    for m in (8, 17, 191):
        *_, lower, upper, _, _ = primary.thresholds(m)
        lower_entry, _, _, _ = primary.check_setting(m, lower)
        upper_entry, _, _, _ = primary.check_setting(m, upper)
        assert lower_entry["tied_states"] == [[m - 2, m - 3]]
        assert upper_entry["tied_states"] == [[m - 3, m - 3]]
        assert (
            lower_entry["best_fixed_budgets"]
            == upper_entry["best_fixed_budgets"]
            == [m]
        )


def test_primary_and_independent_bellman_agree() -> None:
    for m in (8, 9, 19):
        *_, lower, upper, _, _ = primary.thresholds(m)
        eta = lower + (upper - lower) / 3
        entry, _, _, _ = primary.check_setting(m, eta)
        value, _, _ = audit.bellman_value(m, eta)
        assert value == primary.parse_fraction(entry["adaptive_value"])


def test_independent_checker_has_no_optimizable_asserts() -> None:
    path = REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_fifth_chamber.py"
    tree = ast.parse(path.read_text())
    assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))


def test_fifth_mass_identity_at_unseen_family() -> None:
    m = 197
    *_, fifth = primary.hinge_masses(m)
    assert primary.support_row(m, m - 2)[m - 3] == fifth
    assert fifth == Fraction(m * (m - 1) * (m - 2) * (m - 3), 3) / primary.denominator(
        m
    )
