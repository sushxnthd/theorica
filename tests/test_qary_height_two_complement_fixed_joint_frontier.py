from __future__ import annotations

import importlib.util
import itertools
from pathlib import Path


def _load():
    path = Path("scripts/verify_qary_height_two_complement_fixed_joint_frontier.py")
    spec = importlib.util.spec_from_file_location("height_two_joint_frontier", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _weak_compositions(total: int, parts: int):
    slots = total + parts - 1
    for bars in itertools.combinations(range(slots), parts - 1):
        cuts = (-1,) + bars + (slots,)
        yield tuple(cuts[index + 1] - cuts[index] - 1 for index in range(parts))


def test_joint_formula_matches_every_small_composition() -> None:
    joint = _load()
    for m in range(1, 7):
        observed: dict[tuple[int, int], int] = {}
        for composition in _weak_compositions(m, m + 1):
            key = (composition[-1], sum(value > 0 for value in composition[:-1]))
            observed[key] = observed.get(key, 0) + 1
        assert observed == {
            (cell["t"], cell["r"]): cell["count"] for cell in joint.joint_table(m)
        }


def test_every_small_joint_cell_rank_round_trips() -> None:
    joint = _load()
    for m in range(1, 7):
        for record in joint.joint_table(m):
            cell = joint.JointCell(m, record["t"], record["r"])
            for rank in range(cell.count):
                assert cell.rank(cell.unrank(rank)) == rank


def test_dual_budget_catalogue_round_trips_and_refuses_outside() -> None:
    joint = _load()
    for q in (6, 8, 10, 12):
        for minimum in range(0, q + 1, 2):
            for budget in range(1, q + 1):
                catalogue = joint.DualBudgetCatalogue(q, minimum, budget)
                for rank in range(catalogue.count):
                    composition = catalogue.unrank(rank)
                    assert catalogue.rank(composition) == rank
                    assert 2 * composition[-1] >= minimum
                    realized = 2 * sum(value > 0 for value in composition[:-1]) + int(
                        composition[-1] > 0
                    )
                    assert realized <= budget

    constrained = joint.DualBudgetCatalogue(8, 4, 5)
    outside = (1, 1, 1, 1, 0)
    try:
        constrained.rank(outside)
    except ValueError as exc:
        assert "violates" in str(exc)
    else:  # pragma: no cover
        raise AssertionError("out-of-budget composition was accepted")
