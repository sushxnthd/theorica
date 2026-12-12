from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).parents[1]


def load(name: str):
    path = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


PRIMARY = load("verify_three_query_active_support_family")
AUDIT = load("audit_three_query_active_support_family")


def test_prospective_family_preserves_falsification() -> None:
    result = PRIMARY.run()
    assert result["status"] == "FALSIFIED_FIXED_INTERIOR_SUPPORT_LAW"
    assert result["summary"]["transfer_threshold_supported"] is True
    assert result["summary"]["all_unseen_strict_gaps"] is True
    assert result["summary"]["predicted_active_support_rule_supported"] is False
    active = {case["pairs"]: case["active_states"] for case in result["cases"]}
    assert active[9] == [1, 2, 8]
    assert active[10] == [2, 3, 9]


def test_transition_signs_are_exact() -> None:
    result = PRIMARY.run()
    rows = {
        (row["pairs"], tuple(row["states"])): row
        for row in result["transition_diagnostics"]
    }
    assert Fraction(rows[(9, (1, 2, 8))]["full_state_slacks"]["3"]) == Fraction(
        74454, 101851267
    )
    assert Fraction(rows[(9, (2, 3, 8))]["full_state_slacks"]["1"]) == Fraction(
        -1390, 329137
    )
    assert Fraction(rows[(10, (1, 2, 9))]["full_state_slacks"]["3"]) == Fraction(
        -15, 99617
    )
    assert Fraction(rows[(10, (2, 3, 9))]["full_state_slacks"]["1"]) == Fraction(
        105894, 213825563
    )


def test_zero_import_audit_reconstructs_saved_evidence() -> None:
    primary = json.loads(
        (ROOT / "results/three_query_active_support_family/primary.json").read_text()
    )
    audit = AUDIT.execute(primary)
    assert audit["status"] == "PASS_INDEPENDENT_FALSIFICATION_AUDIT"
    assert audit["production_imports"] == []
    assert audit["sealed_holdouts_opened"] is False
