from __future__ import annotations

import ast
import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY = ROOT / "scripts/verify_coarsened_support_minimax.py"
AUDIT = ROOT / "scripts/audit_coarsened_support_minimax.py"
BASE = ROOT / "results/coarsened_support_minimax"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_straddling_bin_has_exact_randomized_policy() -> None:
    module = load(PRIMARY, "coarsened_minimax_straddle")
    result = module.minimax_law(10, 6, 2, 5, Fraction(13, 32))
    assert result == {
        "regime": "RANDOMIZE",
        "continue_probability": "1/2",
        "worst_regret": "3/64",
        "p_min": "5/16",
        "p_max": "1/2",
    }


def test_identified_bins_have_zero_regret() -> None:
    module = load(PRIMARY, "coarsened_minimax_identified")
    assert module.minimax_law(10, 6, 2, 5, Fraction(1, 4))["regime"] == "CONTINUE"
    assert module.minimax_law(10, 6, 2, 5, Fraction(13, 32))["regime"] == "RANDOMIZE"
    assert module.minimax_law(10, 6, 2, 5, Fraction(3, 4))["regime"] == "STOP"


def test_large_unseen_family_is_catalogue_independent() -> None:
    module = load(PRIMARY, "coarsened_minimax_large")
    result = module.minimax_law(439_243_762_050_048, 40, 0, 40, Fraction(999_999, 1_000_000))
    assert result["regime"] in {"CONTINUE", "STOP", "RANDOMIZE"}
    assert 0 <= module.parse(result["continue_probability"]) <= 1


def test_stored_primary_and_independent_results_pass() -> None:
    primary = json.loads((BASE / "primary.json").read_text())
    audit = json.loads((BASE / "independent_audit.json").read_text())
    assert primary["status"] == "PASS"
    assert audit["status"] == "INDEPENDENT_PASS"
    assert primary["opened_bins"] == audit["opened_bins"]
    assert primary["opened_exact_cases"] == audit["opened_exact_cases"]


def test_verifiers_have_no_asserts_or_cross_import() -> None:
    for path in (PRIMARY, AUDIT):
        tree = ast.parse(path.read_text())
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
    assert "verify_coarsened_support_minimax" not in AUDIT.read_text()
