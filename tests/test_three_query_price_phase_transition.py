from __future__ import annotations

import importlib.util
import gzip
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY_SCRIPT = ROOT / "scripts/verify_three_query_price_phase_transition.py"
PRIMARY = ROOT / "results/three_query_price_phase_transition/primary.json.gz"
AUDIT = ROOT / "results/three_query_price_phase_transition/audit.json"


def load_primary():
    spec = importlib.util.spec_from_file_location("price_phase_primary_test", PRIMARY_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {PRIMARY_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_frozen_adjacent_price_phase_transition() -> None:
    saved = json.loads(gzip.decompress(PRIMARY.read_bytes()))
    observed = load_primary().run()
    assert observed == saved
    assert saved["status"] == "PASS_ADJACENT_PRICE_PIVOT_PHASE_TRANSITION"
    assert saved["summary"]["cases_verified"] == 18
    assert saved["summary"]["certificates_verified"] == 36
    assert saved["summary"]["same_first_pivot_first_step"] is True
    assert Fraction(saved["summary"]["minimum_second_ratio_first_step"]) == 8_542_560
    assert Fraction(saved["summary"]["minimum_first_ratio_second_step"]) == 18_083_676


def test_price_phase_transition_independent_audit() -> None:
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    assert audit["status"] == "PASS_INDEPENDENT_PRICE_PHASE_TRANSITION_AUDIT"
    assert audit["cases_reconstructed"] == 18
    assert audit["certificates_reconstructed"] == 36
    assert audit["omitted_violations_reconstructed"] == 8640
    assert audit["independent_checker_disagreements"] == 0
    assert audit["release_authorized"] is False
