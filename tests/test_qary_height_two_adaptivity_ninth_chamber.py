from __future__ import annotations

import ast
import importlib.util
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY_PATH = ROOT / "scripts/verify_qary_height_two_adaptivity_ninth_chamber.py"
AUDIT_PATH = ROOT / "scripts/audit_qary_height_two_adaptivity_ninth_chamber.py"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_unseen_m197_ninth_mass_and_gap() -> None:
    primary = load(PRIMARY_PATH, "ninth_primary")
    m = 197
    _, lower, upper, _, _ = primary.limits(m)
    eta = lower + Fraction(5, 11) * (upper - lower)
    entry, _ = primary.check_setting(m, eta)
    expected_mass = Fraction(
        m * (m - 1) * (m - 3) * (m - 4) * (2 * m - 3),
        12 * math.comb(2 * m - 2, m - 1),
    )
    assert entry["ninth_state_mass"] == primary.fs(expected_mass)
    assert entry["gap"] == entry["predicted_gap"]
    assert entry["best_fixed_budgets"] == [m]


def test_m9_comparator_change_is_preserved() -> None:
    primary = load(PRIMARY_PATH, "ninth_primary_sentinel")
    sentinel = primary.comparator_sentinel()
    assert sentinel["eta"] == "4/15"
    assert sentinel["fixed_ceiling"] == "9/34"
    assert sentinel["best_fixed_budgets"] == [8]
    assert sentinel["classification"] == "excluded-scope-fixed-comparator-changed"


def test_upper_endpoint_is_sharp() -> None:
    primary = load(PRIMARY_PATH, "ninth_primary_upper")
    m = 23
    _, _, upper, _, _ = primary.limits(m)
    entry, _ = primary.check_setting(m, upper)
    assert entry["tied_states"] == [[m - 4, m - 4]]
    assert [m - 3, m - 4] in entry["negative_states"]


def test_lower_endpoint_exposes_only_new_tie() -> None:
    primary = load(PRIMARY_PATH, "ninth_primary_lower")
    m = 29
    _, lower, _, _, _ = primary.limits(m)
    entry, _ = primary.check_setting(m, lower)
    assert entry["tied_states"] == [[m - 3, m - 4]]
    assert [m - 3, m - 4] not in entry["negative_states"]


def test_verifiers_have_no_optimizable_asserts() -> None:
    for path in (PRIMARY_PATH, AUDIT_PATH):
        tree = ast.parse(path.read_text())
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
