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


VERIFY = load_script("verify_three_query_transient_staircase")
AUDIT = load_script("audit_three_query_transient_staircase")


def test_frozen_transient_staircase_is_prospectively_falsified() -> None:
    result = VERIFY.run()
    assert result["status"] == (
        "FROZEN_TRANSIENT_STAIRCASE_FALSIFIED_ACTIVE_SUPPORT_SURVIVES"
    )
    summary = result["summary"]
    assert summary["terminal_equals_full"] is True
    assert summary["active_support_staircase_supported"] is True
    assert summary["frozen_selected_sequence_supported"] is False
    assert summary["frozen_transient_staircase_supported"] is False
    assert summary["frozen_addition_count_supported"] is False
    assert summary["all_selected_maximizers_unique"] is True
    assert summary["sealed_holdouts_opened"] is False

    cases = {case["pairs"]: case for case in result["cases"]}
    assert cases[19]["selected_sequence"] == [6, 4, 5]
    assert cases[19]["transient_selected_states"] == [4]
    assert cases[19]["active_states"] == [5, 6, 18]
    assert cases[22]["selected_sequence"] == [7, 4, 6]
    assert cases[22]["transient_selected_states"] == [4]
    assert cases[22]["active_states"] == [6, 7, 21]


def test_saved_evidence_passes_zero_primary_import_audit() -> None:
    primary = json.loads(
        (ROOT / "results/three_query_transient_staircase/primary.json").read_text()
    )
    result = AUDIT.execute(primary)
    assert result["status"] == "PASS_INDEPENDENT_FALSIFICATION_AUDIT"
    assert result["cases_verified"] == 6
    assert result["selected_sequences"]["19"] == [6, 4, 5]
    assert result["selected_sequences"]["22"] == [7, 4, 6]
    assert result["frozen_transient_staircase_falsified"] is True
    assert result["active_support_staircase_supported"] is True
    assert result["production_imports"] == []
    assert result["sealed_holdouts_opened"] is False
