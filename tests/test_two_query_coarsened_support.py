import importlib.util
from fractions import Fraction
from pathlib import Path


def load_script(name: str):
    path = Path(__file__).parents[1] / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AUDIT = load_script("audit_two_query_coarsened_support")
VERIFY = load_script("verify_two_query_coarsened_support")
endpoint_vertices = AUDIT.endpoint_vertices
terms = AUDIT.terms
check_case = VERIFY.check_case


def test_novel_heavier_policy_is_exact() -> None:
    result = check_case(2, 2, 0, 2, Fraction(1, 10))
    assert result["transfer"]
    assert result["optimum"] == "3/25"
    assert result["point"] == ["1/1", "1/1", "1/5", "3/25"]
    assert result["regrets"] == ["3/25", "17/200", "3/25"]


def test_repeat_heavier_policy_is_exact() -> None:
    result = check_case(3, 2, 0, 2, Fraction(1, 12))
    assert result["transfer"]
    assert result["optimum"] == "3/200"
    assert result["point"] == ["1/1", "9/10", "1/1", "3/200"]
    assert result["regrets"] == ["3/200", "1/300", "3/200"]


def test_independent_endpoint_solver_matches_both_witnesses() -> None:
    for pairs, draws, price, value in (
        (2, 2, Fraction(1, 10), Fraction(3, 25)),
        (3, 2, Fraction(1, 12), Fraction(3, 200)),
    ):
        audited, candidates = endpoint_vertices(
            terms(pairs, draws, 0, price),
            terms(pairs, draws, 2, price),
        )
        assert audited == value
        assert candidates
