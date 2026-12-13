from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


SEALED = [
    {"case": "A", "q": 128, "price": Fraction(1, 4), "h_inf": 188, "h_q": 64},
    {"case": "B", "q": 130, "price": Fraction(3, 5), "h_inf": 42, "h_q": 42},
    {"case": "C", "q": 134, "price": Fraction(2, 5), "h_inf": 98, "h_q": 67},
    {"case": "D", "q": 138, "price": Fraction(6, 5), "h_inf": 0, "h_q": 0},
]


def frac(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}"


def probability(m: int, n: int, r: int) -> Fraction:
    return Fraction(m - r, m + n)


def continues(m: int, n: int, r: int, price: Fraction) -> bool:
    return n < m and probability(m, n, r) > price


def unbounded_horizon(m: int, price: Fraction) -> int:
    if price >= 1:
        return 0
    a, b = price.numerator, price.denominator
    numerator = b * (m - 1) - a * m
    return max(1, -(-numerator // a))


def capped_horizon(m: int, price: Fraction) -> int:
    return min(m, unbounded_horizon(m, price))


def row(m: int, n: int) -> dict[int, Fraction]:
    if n == 0:
        return {0: Fraction(1)}
    denominator = math.comb(m + n - 1, n)
    return {
        r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), denominator)
        for r in range(1, min(m, n) + 1)
    }


def row_policy(m: int, price: Fraction, *, cap: int | None) -> dict[str, object]:
    horizon = (
        unbounded_horizon(m, price)
        if cap is None
        else min(cap, unbounded_horizon(m, price))
    )
    expected_draws = Fraction(0)
    expected_support = Fraction(0)
    survival: list[str] = []
    active_terms = 0
    for n in range(horizon):
        active_mass = Fraction(0)
        discovery_mass = Fraction(0)
        for r, mass in row(m, n).items():
            if probability(m, n, r) > price:
                active_terms += 1
                active_mass += mass
                discovery_mass += mass * probability(m, n, r)
        survival.append(frac(active_mass))
        expected_draws += active_mass
        expected_support += discovery_mass
    value = expected_support - price * expected_draws
    return {
        "horizon": horizon,
        "expected_draws": expected_draws,
        "expected_support": expected_support,
        "value": value,
        "survival": survival,
        "active_terms": active_terms,
    }


def fixed_utility(m: int, n: int, price: Fraction) -> Fraction:
    mean = Fraction(0) if n == 0 else Fraction(m * n, m + n - 1)
    return mean - price * n


def best_fixed(m: int, price: Fraction) -> tuple[list[int], Fraction]:
    values = [fixed_utility(m, n, price) for n in range(m + 1)]
    optimum = max(values)
    return [n for n, value in enumerate(values) if value == optimum], optimum


def price_grid(m: int) -> list[Fraction]:
    prices = {
        Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5),
        Fraction(1, 2), Fraction(3, 5), Fraction(3, 4), Fraction(4, 5),
        Fraction(1), Fraction(6, 5), Fraction(3, 2),
    }
    for n, r in [(max(0, m // 3), 1), (max(1, m // 2), max(1, m // 4)), (m - 1, 1)]:
        if r <= min(m, n) or (n, r) == (0, 1):
            prices.add(probability(m, n, min(r, m)))
    return sorted(p for p in prices if p > 0)


def serial_policy(policy: dict[str, object]) -> dict[str, object]:
    return {
        "horizon": policy["horizon"],
        "expected_draws": frac(policy["expected_draws"]),
        "expected_support": frac(policy["expected_support"]),
        "value": frac(policy["value"]),
        "survival": policy["survival"],
        "active_terms": policy["active_terms"],
    }


def build() -> dict[str, object]:
    settings = 0
    active_terms = 0
    dominance = 0
    strict_gain = 0
    cap_binding = 0
    sealed = []
    grid_digest = hashlib.sha256()
    for m in range(2, 71):
        for price in price_grid(m):
            settings += 1
            capped = row_policy(m, price, cap=m)
            extension = row_policy(m, price, cap=None)
            fixed_budgets, fixed_value = best_fixed(m, price)
            assert capped["value"] >= fixed_value
            dominance += 1
            strict_gain += int(capped["value"] > fixed_value)
            active_terms += int(capped["active_terms"])
            cap_binding += int(capped["horizon"] < extension["horizon"])
            grid_digest.update(
                f"{m}|{frac(price)}|{capped['horizon']}|{frac(capped['value'])}|"
                f"{fixed_budgets}|{frac(fixed_value)}\n".encode()
            )
    for item in SEALED:
        m = item["q"] // 2
        price = item["price"]
        capped = row_policy(m, price, cap=m)
        extension = row_policy(m, price, cap=None)
        assert extension["horizon"] == item["h_inf"]
        assert capped["horizon"] == item["h_q"]
        fixed_budgets, fixed_value = best_fixed(m, price)
        sealed.append({
            "case": item["case"], "q": item["q"], "m": m, "price": frac(price),
            "unbounded_extension": serial_policy(extension),
            "fixed_q": serial_policy(capped),
            "best_fixed_budgets": fixed_budgets,
            "best_fixed_value": frac(fixed_value),
            "adaptive_gain": frac(capped["value"] - fixed_value),
        })
    return {
        "schema": "theorica.qary_height_two_adaptive_fixed_q_cap.v1",
        "scope_falsification": {
            "identified_catalogue_domain": "0 <= n <= m",
            "prior_extension_domain": "n >= 0",
            "preserved_conclusion": (
                "prior calculations beyond m are an abstract Polya extension, "
                "not fixed-q height-two policies"
            ),
        },
        "theorem": {
            "action": "continue iff n < m and (m-r)/(m+n) > price; stop on tie",
            "sharp_horizon": "min(m, H_infinity)",
            "fixed_budget_domain": "0 <= n <= m",
        },
        "sealed": sealed,
        "exhaustive": {
            "m_range": [2, 70], "settings": settings, "active_row_terms": active_terms,
            "dominance_checks": dominance, "strict_adaptive_gains": strict_gain,
            "cap_binding_settings": cap_binding,
            "grid_digest_sha256": grid_digest.hexdigest(),
        },
    }


def main() -> None:
    result = build()
    path = Path("results/qary_height_two_adaptive_fixed_q_cap/results.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result["exhaustive"], sort_keys=True))


if __name__ == "__main__":
    main()
