from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name: str):
    path = ROOT / "scripts" / name
    spec = importlib.util.spec_from_file_location(path.stem, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_exact_hypergeometric_moments_and_boundary() -> None:
    primary = load("verify_qary_height_two_conditional_support_hypergeometric.py")
    for m in range(1, 26):
        for t in range(m + 1):
            values = primary.row(m, t)
            assert primary.exact_moments(values, t == m) == primary.predicted_moments(m, t)


def test_direct_enumeration_through_q14() -> None:
    primary = load("verify_qary_height_two_conditional_support_hypergeometric.py")
    for m in range(1, 8):
        for t in range(m + 1):
            assert primary.row(m, t) == primary.direct_row(m, t)


def test_independent_dp_matches_primary_on_sealed_rows() -> None:
    primary = load("verify_qary_height_two_conditional_support_hypergeometric.py")
    audit = load("audit_qary_height_two_conditional_support_hypergeometric.py")
    for q, t, *_ in primary.SEALED:
        assert audit.summarize(q, t) == primary.record(q, t)
