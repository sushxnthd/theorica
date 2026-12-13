from __future__ import annotations

import json
import runpy
from pathlib import Path


def test_constructive_indexing_and_independent_exhaustive_audit() -> None:
    runpy.run_path(
        "scripts/verify_qary_height_two_complement_fixed_indexing.py",
        run_name="__main__",
    )
    runpy.run_path(
        "scripts/audit_qary_height_two_complement_fixed_indexing.py",
        run_name="__main__",
    )
    root = Path("results/qary_height_two_complement_fixed_indexing")
    result = json.loads((root / "results.json").read_text(encoding="utf-8"))
    audit = json.loads((root / "audit.json").read_text(encoding="utf-8"))
    result_cases = {case["q"]: case for case in result["cases"]}
    audit_cases = {case["q"]: case for case in audit["cases"]}
    assert result["overall_passed"] is True
    assert audit["overall_passed"] is True
    assert result_cases[12]["indexed_fixed_shape_classes"] == 924
    assert result_cases[14]["indexed_fixed_shape_classes"] == 3432
    assert audit_cases[11]["explicit_complement_fixed_shapes"] == 0
    assert audit_cases[12]["constructive_image_equals_exhaustive_set"] is True
    assert audit_cases[12]["primary_digest_matched"] is True
    assert audit_cases[14]["primary_digest_matched"] is True
    assert audit["total_ambient_shapes_exhaustively_visited"] == 3409588
