from __future__ import annotations

import ast
import importlib.util
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent if (ROOT.parent / "scripts").is_dir() else ROOT


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


primary = load(REPO_ROOT / "scripts/verify_qary_height_two_adaptivity_second_chamber.py" if REPO_ROOT != ROOT else ROOT / "verify_qary_height_two_adaptivity_second_chamber.py", "second_primary")
audit = load(REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_second_chamber.py" if REPO_ROOT != ROOT else ROOT / "audit_qary_height_two_adaptivity_second_chamber.py", "second_audit")


def test_second_chamber_threshold_ordering() -> None:
    for m in range(5, 80):
        _, second, third, same_level, fixed = primary.thresholds(m)
        assert second < third < same_level
        assert third < fixed


def test_second_chamber_gap_formula() -> None:
    for m in [5, 6, 11, 37]:
        lower, second, third, _, _ = primary.thresholds(m)
        eta = (second + third) / 2
        entry, _, _, _ = primary.check_setting(m, eta)
        denominator = math.comb(2 * m - 2, m - 1)
        expected = Fraction(m, denominator) * (eta - lower)
        expected += Fraction(m * (m - 1) * (m - 2), 2 * denominator) * (eta - second)
        assert Fraction(*map(int, entry["gap"].split("/"))) == expected


def test_boundary_state_signatures() -> None:
    for m in [5, 9, 23]:
        _, second, third, _, _ = primary.thresholds(m)
        lower_entry, _, _, _ = primary.check_setting(m, second)
        upper_entry, _, _, _ = primary.check_setting(m, third)
        assert lower_entry["negative_states"] == [[m - 1, m - 1]]
        assert lower_entry["tied_states"] == [[m - 1, m - 2]]
        assert upper_entry["negative_states"] == [[m - 1, m - 2], [m - 1, m - 1]]
        assert upper_entry["tied_states"] == [[m - 2, m - 2]]


def test_primary_and_bellman_agree() -> None:
    for m in [5, 6, 17]:
        _, second, third, _, _ = primary.thresholds(m)
        eta = second + (third - second) / 3
        forward, _, _ = primary.adaptive_forward(m, eta)
        backward, _, _ = audit.bellman_value(m, eta)
        assert forward == backward


def test_independent_checker_has_no_optimizable_asserts() -> None:
    path = REPO_ROOT / "scripts/audit_qary_height_two_adaptivity_second_chamber.py"
    if not path.exists():
        path = ROOT / "audit_qary_height_two_adaptivity_second_chamber.py"
    tree = ast.parse(path.read_text())
    assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
