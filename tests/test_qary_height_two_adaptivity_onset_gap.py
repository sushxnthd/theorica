from __future__ import annotations

import importlib.util
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


primary = load(
    ROOT / "scripts/verify_qary_height_two_adaptivity_onset_gap.py",
    "adaptivity_onset_primary",
)
audit = load(
    ROOT / "scripts/audit_qary_height_two_adaptivity_onset_gap.py",
    "adaptivity_onset_audit",
)


def test_small_m_ceiling_switches_are_preserved():
    lower3, ceiling3, state3, fixed3 = primary.thresholds(3)
    assert lower3 == Fraction(1, 5)
    assert ceiling3 == fixed3 == Fraction(3, 10) < state3

    _, ceiling4, state4, fixed4 = primary.thresholds(4)
    assert ceiling4 == state4 == fixed4 == Fraction(2, 7)

    _, ceiling5, state5, fixed5 = primary.thresholds(5)
    assert ceiling5 == state5 == Fraction(2, 9) < fixed5


def test_first_chamber_gap_formula():
    for m in range(3, 31):
        lower, ceiling, _, _ = primary.thresholds(m)
        for price in [lower, (2 * lower + ceiling) / 3, ceiling]:
            row, _, _, _ = primary.check_setting(m, price)
            gap = Fraction(*map(int, row["gap"].split("/")))
            expected = Fraction(m, math.comb(2 * m - 2, m - 1)) * (price - lower)
            assert gap == expected


def test_frozen_scope_sentinels():
    expected = {
        3: Fraction(1, 20),
        4: Fraction(1, 35),
        83: Fraction(83, 330 * math.comb(164, 82)),
        89: Fraction(89, 177 * math.comb(176, 88)),
        97: Fraction(0),
        101: Fraction(101, 40200 * math.comb(200, 100)),
    }
    for _, m, price in primary.SEALED:
        row, _, _, _ = primary.check_setting(m, price)
        assert Fraction(*map(int, row["gap"].split("/"))) == expected[m]


def test_forward_and_independent_bellman_agree():
    for m in [3, 4, 11, 29]:
        lower, ceiling, _, _ = primary.thresholds(m)
        price = (lower + ceiling) / 2
        forward, _, _ = primary.adaptive_forward(m, price)
        bellman, _, _ = audit.bellman_value(m, price)
        fixed, _ = primary.best_fixed(m, price)
        assert forward == bellman
        assert forward - fixed == primary.predicted_gap(m, price)
