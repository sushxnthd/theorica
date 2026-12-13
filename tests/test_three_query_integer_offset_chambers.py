from __future__ import annotations

import gzip
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY_SCRIPT = ROOT / "scripts/verify_three_query_integer_offset_chambers.py"
PRIMARY = ROOT / "results/three_query_integer_offset_chambers/primary.json.gz"
AUDIT = ROOT / "results/three_query_integer_offset_chambers/audit.json"


def load_primary():
    spec = importlib.util.spec_from_file_location("integer_offset_primary_test", PRIMARY_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {PRIMARY_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_frozen_integer_offset_chambers() -> None:
    saved = json.loads(gzip.decompress(PRIMARY.read_bytes()))
    observed = load_primary().run()
    assert observed == saved
    assert saved["status"] == "PASS_INTEGER_OFFSET_CHAMBER_LAW"
    assert saved["summary"]["cases_verified"] == 150
    assert saved["summary"]["certificates_verified"] == 300
    assert saved["summary"]["omitted_violations_verified"] == 73_800
    assert saved["summary"]["radical_chamber_width"] == 1
    assert saved["summary"]["release_authorized"] is False


def test_integer_offset_chamber_independent_audit() -> None:
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    assert audit["status"] == "PASS_INDEPENDENT_INTEGER_OFFSET_CHAMBER_AUDIT"
    assert audit["cases_reconstructed"] == 150
    assert audit["certificates_reconstructed"] == 300
    assert audit["omitted_violations_reconstructed"] == 73_800
    assert audit["independent_checker_disagreements"] == 0
    assert audit["release_authorized"] is False
