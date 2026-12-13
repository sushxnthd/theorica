import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).parents[1]


def load_script(name: str):
    path = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VERIFY = load_script("verify_three_query_second_pivot_radical")
AUDIT = load_script("audit_three_query_second_pivot_radical")


def test_frozen_residue_dependent_radical_law() -> None:
    result = VERIFY.run()
    assert result["status"] == "PASS_RESIDUE_DEPENDENT_RADICAL_SECOND_PIVOT"
    summary = result["summary"]
    assert summary["cases_verified"] == 9
    assert summary["all_first_pivots_match"] is True
    assert summary["all_radical_predictions_match"] is True
    assert summary["all_global_second_pivots_unique"] is True
    assert summary["all_envelope_values_match"] is True
    assert summary["all_tie_checks_negative"] is True
    assert summary["same_first_pivot_residue_split"] == {
        "first_pivot": 78,
        "second_pivots": {"235": 41, "236": 41, "237": 40},
    }
    assert summary["sealed_holdouts_opened"] is False


def test_saved_radical_evidence_passes_independent_audit() -> None:
    primary = json.loads(
        (ROOT / "results/three_query_second_pivot_radical/primary.json").read_text()
    )
    result = AUDIT.execute(primary)
    assert result["status"] == "PASS_INDEPENDENT_RADICAL_SECOND_PIVOT_AUDIT"
    assert result["cases_verified"] == 9
    assert result["transitions"]["235"] == [78, 41]
    assert result["transitions"]["236"] == [78, 41]
    assert result["transitions"]["237"] == [78, 40]
    assert result["same_first_pivot_residue_split_verified"] is True
    assert result["all_primal_dual_certificates_valid"] is True
    assert result["all_omitted_violations_reconstructed"] is True
    assert result["all_radical_tie_checks_reconstructed"] is True
    assert result["production_imports"] == []
    assert result["sealed_holdouts_opened"] is False
