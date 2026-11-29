from __future__ import annotations

import json
import math
import runpy
from pathlib import Path


def test_height_two_closed_form_and_explicit_audit() -> None:
    runpy.run_path(
        "scripts/verify_qary_height_two_complement_fixed_closed_form.py",
        run_name="__main__",
    )
    runpy.run_path(
        "scripts/audit_qary_height_two_complement_fixed_closed_form.py",
        run_name="__main__",
    )
    root = Path("results/qary_height_two_complement_fixed_closed_form")
    result = json.loads((root / "results.json").read_text(encoding="utf-8"))
    audit = json.loads((root / "audit.json").read_text(encoding="utf-8"))
    assert result["overall_passed"] is True
    assert audit["overall_passed"] is True
    result_cases = {case["q"]: case for case in result["cases"]}
    audit_cases = {case["q"]: case for case in audit["cases"]}
    for q in (8, 9, 10):
        assert result_cases[q]["total_shape_classes"] == math.comb(2 * q, q)
        assert (
            result_cases[q]["closed_form_fixed_shape_classes"]
            == audit_cases[q]["explicit_complement_fixed_shapes"]
        )
    assert result_cases[8]["closed_form_fixed_shape_classes"] == 70
    assert result_cases[9]["closed_form_fixed_shape_classes"] == 0
    assert result_cases[10]["closed_form_fixed_shape_classes"] == 252
