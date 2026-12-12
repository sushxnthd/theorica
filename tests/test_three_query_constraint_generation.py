import importlib.util
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).parents[1]


def load_script(name: str):
    path = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VERIFY = load_script("verify_three_query_constraint_generation")
AUDIT = load_script("audit_three_query_constraint_generation")


def test_generic_exchange_and_prospective_falsification() -> None:
    result = VERIFY.run()
    assert result["status"] == (
        "GENERIC_EXCHANGE_CERTIFIED_STAIRCASE_ITERATION_FALSIFIED"
    )
    summary = result["summary"]
    assert summary["generic_exchange_returned_full_optimum"] is True
    assert summary["all_unseen_endpoint_gaps_strict"] is True
    assert summary["unseen_active_staircase_supported"] is True
    assert summary["unseen_two_addition_prediction_supported"] is False
    assert summary["sealed_holdouts_opened"] is False

    cases = {case["pairs"]: case for case in result["cases"]}
    assert cases[13]["selected_sequence"] == [4, 3]
    assert cases[13]["active_states"] == [3, 4, 12]
    assert cases[16]["selected_sequence"] == [5, 3, 4]
    assert cases[16]["active_states"] == [4, 5, 15]
    assert cases[16]["transient_selected_states"] == [3]
    assert [
        Fraction(row["maximum_positive_violation"])
        for row in cases[16]["iterations"][:-1]
    ] == [
        Fraction(1976, 3391927),
        Fraction(4934934, 38123146985),
        Fraction(135437, 3676056043),
    ]


def test_saved_evidence_passes_independent_audit() -> None:
    primary = json.loads(
        (ROOT / "results/three_query_constraint_generation/primary.json").read_text()
    )
    result = AUDIT.execute(primary)
    assert result["status"] == "PASS_INDEPENDENT_CONSTRAINT_GENERATION_AUDIT"
    assert result["cases_verified"] == 12
    assert result["prospective_cases_verified"] == 6
    assert result["selected_sequences"]["16"] == [5, 3, 4]
    assert result["active_supports"]["16"] == [4, 5, 15]
    assert result["production_imports"] == []
    assert result["sealed_holdouts_opened"] is False

