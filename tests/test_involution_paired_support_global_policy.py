from __future__ import annotations

import ast
import importlib.util
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY = ROOT / "scripts/verify_involution_paired_support_global_policy.py"
AUDIT = ROOT / "scripts/audit_involution_paired_support_global_policy.py"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_explicit_height_three_catalogue() -> None:
    primary = load(PRIMARY, "paired_support_catalogue")
    result = primary.explicit_q4_height3_catalogue()
    assert result["child_types"] == 70
    assert result["child_fixed"] == 6
    assert result["child_pairs"] == 32
    assert result["fixed_parents"] == 1326


def test_unseen_complete_tree_depth_transfer() -> None:
    primary = load(PRIMARY, "paired_support_depth")
    child_types, fixed, pairs, m = primary.child_involution(4, 4)
    assert child_types > fixed > 0
    assert pairs == (child_types - fixed) // 2
    result = primary.check_policy_case(pairs, m)
    assert result["settings"]


def test_p1_zero_price_falsifies_frozen_adjacent_tie_claim() -> None:
    primary = load(PRIMARY, "paired_support_p1")
    value, budgets = primary.best_fixed(1, 5, Fraction(0))
    assert value == 1
    assert budgets == [1, 2, 3, 4, 5]
    assert primary.predicted_budgets(1, 5, Fraction(0)) == budgets


def test_f_zero_is_terminal_only() -> None:
    primary = load(PRIMARY, "paired_support_f0")
    result = primary.structure_case(7, 0, 4)
    assert [row["classification"] for row in result["strata"]] == [
        "refused-empty-stratum",
        "refused-empty-stratum",
        "refused-empty-stratum",
        "refused-empty-stratum",
        "nonempty",
    ]


def test_unseen_synthetic_policy_and_negative_price_refusal() -> None:
    primary = load(PRIMARY, "paired_support_unseen")
    result = primary.check_policy_case(17, 9)
    assert len(result["settings"]) > 1
    assert primary.negative_price_refusal()["classification"] == "refused-negative-price"


def test_verifiers_have_no_optimizable_asserts_or_cross_import() -> None:
    for path in (PRIMARY, AUDIT):
        tree = ast.parse(path.read_text())
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
    assert "verify_involution_paired_support_global_policy" not in AUDIT.read_text()
