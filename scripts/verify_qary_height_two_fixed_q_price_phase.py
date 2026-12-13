from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


SEALED = [
    {"case": "A", "q": 142, "price": Fraction(1, 141), "regime": "full_budget_boundary"},
    {"case": "B", "q": 146, "price": Fraction(1, 144), "regime": "strict_adaptive_cap"},
    {"case": "C", "q": 152, "price": Fraction(37, 76), "regime": "strict_adaptive_cap"},
    {"case": "D", "q": 148, "price": Fraction(73, 148), "regime": "extension_exact_boundary"},
    {"case": "E", "q": 150, "price": Fraction(1, 2), "regime": "extension_exact"},
]


def frac(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}"


def lower_boundary(m: int) -> Fraction:
    return Fraction(1, 2 * m - 1)


def upper_boundary(m: int) -> Fraction:
    return Fraction(m - 1, 2 * m)


def probability(m: int, n: int, r: int) -> Fraction:
    return Fraction(m - r, m + n)


def unbounded_horizon(m: int, price: Fraction) -> int:
    if price >= 1:
        return 0
    a, b = price.numerator, price.denominator
    numerator = b * (m - 1) - a * m
    return max(1, -(-numerator // a))


def row(m: int, n: int) -> dict[int, Fraction]:
    if n == 0:
        return {0: Fraction(1)}
    denominator = math.comb(m + n - 1, n)
    return {
        r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), denominator)
        for r in range(1, min(m, n) + 1)
    }


def row_policy(m: int, price: Fraction) -> dict[str, object]:
    horizon = min(m, unbounded_horizon(m, price))
    expected_draws = Fraction(0)
    expected_support = Fraction(0)
    survival: list[Fraction] = []
    active_terms = 0
    for n in range(horizon):
        active_mass = Fraction(0)
        discovery_mass = Fraction(0)
        for r, mass in row(m, n).items():
            p = probability(m, n, r)
            if p > price:
                active_terms += 1
                active_mass += mass
                discovery_mass += mass * p
        survival.append(active_mass)
        expected_draws += active_mass
        expected_support += discovery_mass
    return {
        "horizon": horizon,
        "expected_draws": expected_draws,
        "expected_support": expected_support,
        "value": expected_support - price * expected_draws,
        "survival": survival,
        "active_terms": active_terms,
    }


def fixed_utility(m: int, n: int, price: Fraction) -> Fraction:
    mean = Fraction(0) if n == 0 else Fraction(m * n, m + n - 1)
    return mean - price * n


def best_fixed(m: int, price: Fraction) -> tuple[list[int], Fraction, list[Fraction]]:
    values = [fixed_utility(m, n, price) for n in range(m + 1)]
    optimum = max(values)
    return [n for n, value in enumerate(values) if value == optimum], optimum, values


def repeated_first_probability(m: int) -> Fraction:
    mass = Fraction(1)
    for n in range(1, m):
        mass *= Fraction(n + 1, m + n)
    return mass


def extension_gap_certificate(m: int, price: Fraction) -> Fraction:
    if price >= upper_boundary(m):
        return Fraction(0)
    return repeated_first_probability(m) * (upper_boundary(m) - price)


def phase(m: int, price: Fraction) -> str:
    if price >= 1:
        return "immediate_stop"
    if m == 2:
        low = lower_boundary(m)
        high = upper_boundary(m)
        if price < high:
            return "degenerate_full_budget_extension_gap"
        if price <= low:
            return "degenerate_full_budget_extension_exact"
        return "degenerate_one_draw_extension_exact"
    if price <= lower_boundary(m):
        return "full_budget_cap"
    if price < upper_boundary(m):
        return "strict_adaptive_cap"
    return "extension_exact"


def price_grid(m: int) -> list[Fraction]:
    low = lower_boundary(m)
    high = upper_boundary(m)
    prices = {
        low / 2,
        low,
        (low + high) / 2,
        high,
        (high + 1) / 2,
        Fraction(1, 4),
        Fraction(2, 5),
        Fraction(1, 2),
        Fraction(3, 5),
        Fraction(4, 5),
        Fraction(1),
        Fraction(6, 5),
    }
    return sorted(p for p in prices if p > 0)


def serial_policy(run: dict[str, object]) -> dict[str, object]:
    return {
        "horizon": run["horizon"],
        "expected_draws": frac(run["expected_draws"]),
        "expected_support": frac(run["expected_support"]),
        "value": frac(run["value"]),
        "survival": [frac(x) for x in run["survival"]],
        "active_terms": run["active_terms"],
    }


def evaluate(m: int, price: Fraction) -> dict[str, object]:
    low = lower_boundary(m)
    high = upper_boundary(m)
    predicted = phase(m, price)
    capped = row_policy(m, price)
    budgets, fixed_value, fixed_values = best_fixed(m, price)
    h_inf = unbounded_horizon(m, price)
    certificate = extension_gap_certificate(m, price)

    assert (h_inf > m) == (price < high)
    if m == 2:
        assert capped["value"] == fixed_value
    elif price <= low:
        assert capped["value"] == fixed_utility(m, m, price) == fixed_value
        assert m in budgets
    if m >= 3 and low < price < high:
        assert capped["value"] > fixed_value
        assert all(capped["value"] > value for value in fixed_values)
    if price >= high:
        assert h_inf <= m
        assert certificate == 0
    else:
        assert h_inf > m
        assert certificate > 0
    if price >= 1:
        assert capped["horizon"] == 0 and capped["value"] == 0

    return {
        "m": m,
        "q": 2 * m,
        "price": frac(price),
        "lower_boundary": frac(low),
        "upper_boundary": frac(high),
        "phase": predicted,
        "unbounded_horizon": h_inf,
        "fixed_q": serial_policy(capped),
        "best_fixed_budgets": budgets,
        "best_fixed_value": frac(fixed_value),
        "adaptive_gain": frac(capped["value"] - fixed_value),
        "extension_gap_lower_bound": frac(certificate),
    }


def build() -> dict[str, object]:
    sealed = []
    for item in SEALED:
        run = evaluate(item["q"] // 2, item["price"])
        if item["regime"] == "full_budget_boundary":
            assert run["phase"] == "full_budget_cap"
        elif item["regime"] == "extension_exact_boundary":
            assert item["price"] == upper_boundary(item["q"] // 2)
            assert run["phase"] == "extension_exact"
        else:
            assert run["phase"] == item["regime"]
        run["case"] = item["case"]
        sealed.append(run)

    digest = hashlib.sha256()
    settings = phase_counts = strict_middle = full_budget = extension_exact = degenerate = 0
    active_terms = 0
    for m in range(2, 81):
        for price in price_grid(m):
            run = evaluate(m, price)
            settings += 1
            phase_counts += 1
            strict_middle += int(run["phase"] == "strict_adaptive_cap")
            full_budget += int(run["phase"] == "full_budget_cap")
            extension_exact += int(run["phase"] in {"extension_exact", "immediate_stop"})
            degenerate += int(run["phase"].startswith("degenerate_"))
            active_terms += int(run["fixed_q"]["active_terms"])
            digest.update(
                f"{m}|{run['price']}|{run['phase']}|{run['fixed_q']['horizon']}|"
                f"{run['fixed_q']['value']}|{run['adaptive_gain']}|"
                f"{run['extension_gap_lower_bound']}\n".encode()
            )

    return {
        "schema": "theorica.qary_height_two_fixed_q_price_phase.v1",
        "theorem": {
            "scope_correction": "the ordered three-phase law requires m>=3; m=2 is degenerate",
            "lower_boundary": "L_m=1/(2m-1)",
            "upper_boundary": "U_m=(m-1)/(2m)",
            "full_budget_phase": "0 < price <= L_m",
            "strict_adaptive_cap_phase": "L_m < price < U_m",
            "extension_exact_phase": "price >= U_m",
        },
        "sealed": sealed,
        "exhaustive": {
            "m_range": [2, 80],
            "settings": settings,
            "phase_checks": phase_counts,
            "full_budget_checks": full_budget,
            "strict_adaptive_cap_checks": strict_middle,
            "extension_exact_checks": extension_exact,
            "degenerate_m2_checks": degenerate,
            "active_row_terms": active_terms,
            "grid_digest_sha256": digest.hexdigest(),
        },
    }


def main() -> None:
    result = build()
    path = Path("results.json")
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result["exhaustive"], sort_keys=True))


if __name__ == "__main__":
    main()
