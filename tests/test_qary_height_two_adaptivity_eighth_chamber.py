from __future__ import annotations

import ast
import importlib.util
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY_PATH = ROOT / "scripts/verify_qary_height_two_adaptivity_eighth_chamber.py"
AUDIT_PATH = ROOT / "scripts/audit_qary_height_two_adaptivity_eighth_chamber.py"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_unseen_m197_eighth_mass_and_gap() -> None:
    primary = load(PRIMARY_PATH, "eighth_primary")
    m = 197
    *_, lower, upper, _ = primary.thresholds(m)
    eta = lower + Fraction(5, 11) * (upper - lower)
    entry, _ = primary.check_setting(m, eta)
    expected_mass = Fraction(
        m * (m - 1) * (m - 2) * (m - 3) ** 2 * (m - 4),
        24 * math.comb(2 * m - 2, m - 1),
    )
    assert entry["eighth_state_mass"] == primary.fs(expected_mass)
    assert entry["gap"] == entry["predicted_gap"]
    assert entry["best_fixed_budgets"] == [m]


def test_m9_collision_is_preserved() -> None:
    primary = load(PRIMARY_PATH, "eighth_primary_sentinel")
    sentinel = primary.collision_sentinel()
    assert sentinel["eta"] == "9/34"
    assert sentinel["lower"] == "1/4"
    assert sentinel["upper"] == "4/15"
    assert sentinel["best_fixed_budgets"] == [8, 9]
    assert sentinel["classification"] == "excluded-scope-fixed-budget-collision"


def test_upper_endpoint_is_sharp() -> None:
    primary = load(PRIMARY_PATH, "eighth_primary_upper")
    m = 23
    *_, upper, _ = primary.thresholds(m)
    entry, _ = primary.check_setting(m, upper)
    assert entry["tied_states"] == [[m - 3, m - 4]]
    assert [m - 2, m - 4] in entry["negative_states"]


def test_lower_endpoint_exposes_only_new_tie() -> None:
    primary = load(PRIMARY_PATH, "eighth_primary_lower")
    m = 29
    *_, lower, _, _ = primary.thresholds(m)
    entry, _ = primary.check_setting(m, lower)
    assert entry["tied_states"] == [[m - 2, m - 4]]
    assert [m - 2, m - 4] not in entry["negative_states"]


def test_verifiers_have_no_optimizable_asserts() -> None:
    for path in (PRIMARY_PATH, AUDIT_PATH):
        tree = ast.parse(path.read_text())
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
