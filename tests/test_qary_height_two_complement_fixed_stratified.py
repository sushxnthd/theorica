from __future__ import annotations

import json
import runpy
from pathlib import Path


def test_stratified_height_two_index_and_independent_audit() -> None:
    runpy.run_path(
        "scripts/verify_qary_height_two_complement_fixed_stratified.py",
        run_name="__main__",
    )
    runpy.run_path(
        "scripts/audit_qary_height_two_complement_fixed_stratified.py",
        run_name="__main__",
    )
    root = Path("results/qary_height_two_complement_fixed_stratified")
    result = json.loads((root / "results.json").read_text(encoding="utf-8"))
    audit = json.loads((root / "audit.json").read_text(encoding="utf-8"))
    cases = {case["q"]: case for case in result["cases"]}
    assert result["overall_passed"] is True
    assert audit["overall_passed"] is True
    assert cases[16]["stratum_counts"] == [6435, 3432, 1716, 792, 330, 120, 36, 8, 1]
    assert cases[18]["stratum_counts"] == [24310, 12870, 6435, 3003, 1287, 495, 165, 45, 9, 1]
    assert cases[20]["fixed_classes"] == 184756
    assert all(case["strata_partition_global_image"] for case in result["cases"])
    assert audit["total_fixed_classes_regenerated"] == 246246
