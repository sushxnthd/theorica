import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT / "results/qary_complement_fixed_shape_recurrence/results.json"
AUDIT = ROOT / "results/qary_complement_fixed_shape_recurrence/audit.json"


def test_complement_fixed_shape_recurrence_holdouts():
    runpy.run_path(
        str(ROOT / "scripts/verify_qary_complement_fixed_shape_recurrence.py"),
        run_name="__main__",
    )
    runpy.run_path(
        str(ROOT / "scripts/audit_qary_complement_fixed_shape_recurrence.py"),
        run_name="__main__",
    )
    result = json.loads(RESULT.read_text(encoding="utf-8"))
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    cases = {(item["q"], item["height"]): item for item in result["cases"]}
    assert cases[(2, 4)]["complement_fixed_shape_classes"] == 23
    assert cases[(2, 5)]["complement_fixed_shape_classes"] == 380
    assert cases[(2, 6)]["complement_fixed_shape_classes"] == 85_598
    assert cases[(4, 2)]["complement_fixed_shape_classes"] == 6
    assert cases[(6, 2)]["complement_fixed_shape_classes"] == 20
    assert cases[(3, 4)]["complement_fixed_shape_classes"] == 0
    assert audit["production_imports"] == 0
    assert audit["overall_passed"] is True
    assert audit["senary_height_two_explicit_shapes"]["total_shape_classes"] == 924
