from __future__ import annotations

import ast
import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY = ROOT / "scripts/verify_involution_paired_support_first_passage.py"
AUDIT = ROOT / "scripts/audit_involution_paired_support_first_passage.py"
BASE = ROOT / "results/involution_paired_support_first_passage"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_small_first_passage_distribution_matches_forward_process() -> None:
    primary = load(PRIMARY, "first_passage_small")
    eta = Fraction(1, 3)
    closed = primary.first_passage(4, 7, eta)
    direct = primary.direct_forward(4, 7, eta)
    stops = {
        (row["draws"], row["support"]): primary.parse(row["mass"])
        for row in closed["stops"]
    }
    assert stops == direct["stops"]
    assert primary.parse(closed["value"]) == direct["value"]


def test_two_support_bound_on_unseen_large_catalogue() -> None:
    primary = load(PRIMARY, "first_passage_large")
    for eta in primary.price_grid(65_537, 40):
        result = primary.first_passage(65_537, 40, eta)
        assert result["max_stop_supports_per_draw"] <= 2


def test_horizon_and_price_endpoints_and_refusal() -> None:
    primary = load(PRIMARY, "first_passage_endpoints")
    assert primary.first_passage(7, 0, Fraction(1, 2))["terminal_mass"] == "1/1"
    assert primary.first_passage(7, 5, Fraction(1))["stops"] == [
        {"draws": 0, "support": 0, "mass": "1/1"}
    ]
    assert primary.first_passage(1, 5, Fraction(0))["value"] == "1/1"
    try:
        primary.first_passage(7, 5, Fraction(-1, 100))
    except primary.VerificationError:
        pass
    else:
        raise AssertionError("negative price was accepted")


def test_unseen_complete_tree_recurrence_transfer() -> None:
    primary = load(PRIMARY, "first_passage_tree")
    total, fixed, pairs, horizon = primary.child_involution(4, 4)
    assert total > fixed > 0
    assert pairs == (total - fixed) // 2
    result = primary.check_case(pairs, horizon)
    assert result["max_stop_supports_per_draw"] <= 2


def test_stored_evidence_and_independent_audit_are_consistent() -> None:
    summary = json.loads((BASE / "summary.json").read_text())
    audit = json.loads((BASE / "independent_audit.json").read_text())
    assert summary["status"] == "PASS"
    assert audit["status"] == "INDEPENDENT_PASS"
    assert summary["raw_results_sha256"] == audit["raw_results_sha256"]
    assert summary["exact_price_settings"] == audit["exact_price_settings"]


def test_verifiers_have_no_optimizable_asserts_or_cross_import() -> None:
    for path in (PRIMARY, AUDIT):
        tree = ast.parse(path.read_text())
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
    assert "verify_involution_paired_support_first_passage" not in AUDIT.read_text()
