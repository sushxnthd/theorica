from __future__ import annotations

import importlib.util
from pathlib import Path


def _load():
    path = Path("scripts/verify_qary_height_two_complement_fixed_support.py")
    spec = importlib.util.spec_from_file_location("height_two_support", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_support_histogram_and_budget_boundary() -> None:
    support = _load()
    assert support.support_histogram(6) == [1, 3, 6, 6, 3, 1]
    assert support.support_histogram(8) == [1, 4, 12, 18, 18, 12, 4, 1]
    assert sum(support.support_histogram(8)[:4]) == 35


def test_budget_catalogue_round_trips_every_small_class() -> None:
    support = _load()
    for q in (6, 8, 10):
        for budget in range(1, q + 1):
            catalogue = support.BudgetCatalogue(q, budget)
            assert catalogue.count == sum(support.support_histogram(q)[:budget])
            for rank in range(catalogue.count):
                composition = catalogue.unrank(rank)
                assert catalogue.rank(composition) == rank
                realized = 2 * sum(value > 0 for value in composition[:-1]) + int(
                    composition[-1] > 0
                )
                assert realized <= budget


def test_budget_catalogue_refuses_out_of_scope_inputs() -> None:
    support = _load()
    catalogue = support.BudgetCatalogue(8, 3)
    outside = support.BudgetCatalogue(8, 8).unrank(catalogue.count)
    try:
        catalogue.rank(outside)
    except ValueError as exc:
        assert "exceeds" in str(exc)
    else:  # pragma: no cover
        raise AssertionError("over-budget composition was accepted")
