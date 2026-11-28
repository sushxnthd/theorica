from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parents[1]
PRIMARY = run_path(ROOT / "scripts/verify_qary_recursive_cycle_index_complement.py")
AUDIT = run_path(ROOT / "scripts/audit_qary_recursive_cycle_index_complement.py")


def test_recursive_cycle_index_matches_independent_shapes() -> None:
    for q, height, expected_total, expected_fixed in (
        (2, 4, 231, 23),
        (2, 5, 26796, 380),
        (4, 2, 70, 6),
    ):
        primary = PRIMARY["evaluate"](q, height)
        audit = AUDIT["shape_counts"](q, height)
        assert primary["complement_fixed_orbits"] == expected_fixed
        assert audit["complement_fixed_shape_classes"] == expected_fixed
        assert audit["total_shape_classes"] == expected_total
