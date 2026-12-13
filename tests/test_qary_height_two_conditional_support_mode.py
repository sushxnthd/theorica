from __future__ import annotations

import importlib.util
import itertools
from pathlib import Path


def _load():
    path = Path("scripts/verify_qary_height_two_conditional_support_mode.py")
    spec = importlib.util.spec_from_file_location("conditional_support_mode", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _weak_compositions(total: int, parts: int):
    slots = total + parts - 1
    for bars in itertools.combinations(range(slots), parts - 1):
        cuts = (-1,) + bars + (slots,)
        yield tuple(cuts[index + 1] - cuts[index] - 1 for index in range(parts))


def test_every_small_conditional_row_matches_direct_enumeration() -> None:
    mode = _load()
    for m in range(1, 8):
        observed: dict[int, dict[int, int]] = {}
        for composition in _weak_compositions(m, m + 1):
            t = composition[-1]
            r = sum(value > 0 for value in composition[:-1])
            observed.setdefault(t, {})[r] = observed.setdefault(t, {}).get(r, 0) + 1
        for t in range(m + 1):
            row = mode.conditional_row(m, t)
            expected = tuple(observed[t][r] for r in sorted(observed[t]))
            assert row == expected
            record = mode.make_record(2 * m, t)
            assert tuple(record["mode_supports"]) == mode.mode_supports(m, t)


def test_plateau_and_boundary_modes() -> None:
    mode = _load()
    assert mode.mode_supports(20, 13) == (5, 6)
    assert mode.cell_count(20, 13, 5) == mode.cell_count(20, 13, 6) == 232_560
    assert mode.mode_supports(17, 0) == (9,)
    assert mode.mode_supports(18, 17) == (1,)
    assert mode.mode_supports(20, 20) == (0,)


def test_mode_validation_refuses_invalid_central_mass() -> None:
    mode = _load()
    for value in (-1, 9):
        try:
            mode.mode_supports(8, value)
        except ValueError as exc:
            assert "central mass" in str(exc)
        else:  # pragma: no cover
            raise AssertionError("invalid central mass was accepted")
