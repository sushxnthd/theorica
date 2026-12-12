from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

OUT = Path("results/qary_height_two_adaptive_support_stopping/audit.json")


def valid(m: int, n: int, r: int) -> bool:
    return (n == 0 and r == 0) or (n > 0 and 0 < r <= min(m, n))


def boundary(m: int, price: Fraction) -> int:
    return max(1, math.floor(Fraction(m, price) - m) + 2)


def solve(m: int, price: Fraction):
    horizon = boundary(m, price)
    dp = {}
    for r in range(m + 1):
        if valid(m, horizon, r):
            dp[horizon, r] = (Fraction(), ("stop",))
    checks = 0
    ties = 0
    for n in range(horizon - 1, -1, -1):
        for r in range(min(m, n) + 1):
            if not valid(m, n, r):
                continue
            chance = Fraction(m - r, m + n)
            continuation = -price
            if chance:
                continuation += chance * (1 + dp[n + 1, r + 1][0])
            if chance < 1:
                continuation += (1 - chance) * dp[n + 1, r][0]
            best = max(Fraction(), continuation)
            actions = []
            if continuation == best:
                actions.append("continue")
            if best == 0:
                actions.append("stop")
            expected = (
                ("continue",)
                if (m - r) * price.denominator > price.numerator * (m + n)
                else ("stop",)
                if (m - r) * price.denominator < price.numerator * (m + n)
                else ("continue", "stop")
            )
            assert tuple(actions) == expected
            if len(actions) == 2:
                ties += 1
            checks += 1
            dp[n, r] = (best, tuple(actions))
    return dp, checks, ties


def fixed_value(m: int, price: Fraction) -> Fraction:
    return max(
        (Fraction() if n == 0 else Fraction(m * n, m + n - 1)) - price * n
        for n in range(m + 1)
    )


def f(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def main() -> None:
    state_checks = 0
    value_checks = 0
    tie_states = 0
    strict_adaptive_gains = 0
    zero_price_checks = 0
    for m in range(2, 61):
        for n in range(2 * m + 1):
            for r in range(min(m, n) + 1):
                if not valid(m, n, r):
                    continue
                chance = Fraction(m - r, m + n)
                assert (chance > 0) == (r < m)
                zero_price_checks += 1
        prices = {Fraction(1, 4), Fraction(2, 5), Fraction(1), Fraction(3, 2)}
        for n in {0, 1, max(1, m // 2), m, 2 * m}:
            for r in range(min(m, n) + 1):
                if valid(m, n, r) and r in {1, min(m, n), max(1, min(m, n) // 2)}:
                    chance = Fraction(m - r, m + n)
                    if chance:
                        prices.add(chance)
        for price in prices:
            table, checks, ties = solve(m, price)
            state_checks += checks
            tie_states += ties
            assert table[0, 0][0] >= fixed_value(m, price)
            if table[0, 0][0] > fixed_value(m, price):
                strict_adaptive_gains += 1
            value_checks += 1

    sealed_specs = [
        ("A", 98, Fraction(1, 4), [(0, 0, ("continue",)), (40, 30, ("stop",))]),
        ("B", 102, Fraction(3, 2), [(0, 0, ("stop",))]),
        ("C", 106, Fraction(2, 5), [(20, 10, ("continue",)), (40, 20, ("stop",))]),
        ("D", 110, Fraction(12, 17), [(13, 7, ("continue", "stop"))]),
    ]
    sealed = []
    for name, q, price, states in sealed_specs:
        table, _, _ = solve(q // 2, price)
        rows = []
        for n, r, expected in states:
            assert table[n, r][1] == expected
            rows.append({"state": [n, r], "actions": list(expected), "value": f(table[n, r][0])})
        sealed.append({"case": name, "q": q, "price": f(price), "states": rows})

    payload = {
        "schema_version": 1,
        "status": "passed",
        "method": "zero-production-import backward rational Bellman recursion",
        "production_imports": 0,
        "state_checks": state_checks,
        "value_checks": value_checks,
        "exact_tie_states": tie_states,
        "strict_adaptive_gain_cases": strict_adaptive_gains,
        "zero_price_boundary_checks": zero_price_checks,
        "sealed_cases": sealed,
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
