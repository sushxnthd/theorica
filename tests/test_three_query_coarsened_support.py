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


VERIFY = load_script("verify_three_query_coarsened_support")


def test_exact_three_query_endpoint_counterexample() -> None:
    pairs, draws, lower, upper = 7, 6, 1, 6
    price = Fraction(1, 13)
    endpoint_value, endpoint_policies = VERIFY.endpoint_candidates(
        pairs, draws, lower, upper, price
    )
    assert endpoint_value == Fraction(147, 5200)
    assert not any(
        max(
            VERIFY.regret(pairs, draws, support, price, policy)
            for support in range(lower, upper + 1)
        )
        <= endpoint_value
        for policy in endpoint_policies
    )

    full = VERIFY.exact_lp_certificate(
        pairs, draws, tuple(range(lower, upper + 1)), price
    )
    assert Fraction(full["optimum"]) == Fraction(4872, 172315)
    assert Fraction(full["optimum"]) - endpoint_value == Fraction(63, 13785200)
