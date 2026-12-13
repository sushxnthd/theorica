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


VERIFY = load_script("verify_three_query_second_pivot_envelope")
AUDIT = load_script("audit_three_query_second_pivot_envelope")


def test_frozen_second_pivot_phase_transition() -> None:
    result = VERIFY.run()
    assert result["status"] == "PASS_EXACT_SECOND_PIVOT_PHASE_TRANSITION"
    summary = result["summary"]
    assert summary["cases_verified"] == 8
    assert summary["first_pivots_match"] is True
    assert summary["envelope_matches_every_interior_violation"] is True
    assert summary["strict_discrete_concavity"] is True
    assert summary["unique_global_second_maximizers"] is True
    assert summary["frozen_second_pivots_match"] is True
    assert summary["midpoint_first_fails_at_124_in_frozen_block"] is True
    assert summary["sealed_holdouts_opened"] is False

    cases = {case["pairs"]: case for case in result["cases"]}
    assert (cases[123]["first_pivot"], cases[123]["second_pivot"]) == (40, 21)
    assert (cases[124]["first_pivot"], cases[124]["second_pivot"]) == (41, 22)
    assert cases[124]["naive_midpoint"] == 21
    assert cases[124]["midpoint_rule_supported"] is False
    assert (cases[129]["first_pivot"], cases[129]["second_pivot"]) == (42, 22)


def test_saved_evidence_passes_independent_envelope_audit() -> None:
    primary = json.loads(
        (ROOT / "results/three_query_second_pivot_envelope/primary.json").read_text()
    )
    result = AUDIT.execute(primary)
    assert result["status"] == "PASS_INDEPENDENT_SECOND_PIVOT_ENVELOPE_AUDIT"
    assert result["cases_verified"] == 8
    assert result["transitions"]["123"] == [40, 21]
    assert result["transitions"]["124"] == [41, 22]
    assert result["all_primal_dual_certificates_valid"] is True
    assert result["all_omitted_violations_reconstructed"] is True
    assert result["strict_discrete_concavity_verified"] is True
    assert result["production_imports"] == []
    assert result["sealed_holdouts_opened"] is False
