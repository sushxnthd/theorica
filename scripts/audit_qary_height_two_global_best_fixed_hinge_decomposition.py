from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


class AuditError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def frac(text: object) -> Fraction:
    numerator, denominator = str(text).split("/")
    return Fraction(int(numerator), int(denominator))


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def probability(m: int, n: int, r: int) -> Fraction:
    return Fraction(m - r, m + n)


def rows(m: int) -> list[dict[int, Fraction]]:
    result = [{0: Fraction(1)}]
    for n in range(m - 1):
        following: dict[int, Fraction] = {}
        for r, mass in result[-1].items():
            p = probability(m, n, r)
            following[r + 1] = following.get(r + 1, Fraction()) + mass * p
            following[r] = following.get(r, Fraction()) + mass * (1 - p)
        require(sum(following.values()) == 1, "recursive row normalization")
        result.append(following)
    return result


def fixed(m: int, budget: int, eta: Fraction) -> Fraction:
    return Fraction(0) if budget == 0 else Fraction(m * budget, m + budget - 1) - eta * budget


def marginal(m: int, j: int) -> Fraction:
    return Fraction(m * (m - 1), (m + j - 1) * (m + j - 2))


def fixed_optimum(m: int, eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [fixed(m, budget, eta) for budget in range(m + 1)]
    optimum = max(values)
    return optimum, [budget for budget, value in enumerate(values) if value == optimum]


def predicted_budgets(m: int, eta: Fraction) -> list[int]:
    positive = sum(marginal(m, j) > eta for j in range(1, m + 1))
    equal = sum(marginal(m, j) == eta for j in range(1, m + 1))
    require(equal <= 1, "non-strict marginal ladder")
    return [positive, positive + 1] if equal else [positive]


def bellman(m: int, eta: Fraction) -> tuple[Fraction, int]:
    following = {r: Fraction(0) for r in range(m + 1)}
    states = 0
    for n in range(m - 1, -1, -1):
        current: dict[int, Fraction] = {}
        for r in range(0 if n == 0 else 1, min(m, n) + 1):
            p = probability(m, n, r)
            continuation = p - eta + p * following.get(r + 1, 0) + (1 - p) * following.get(r, 0)
            current[r] = max(Fraction(0), continuation)
            states += 1
        following = current
    return following[0], states


def reconstruct(entry: dict[str, object], distribution: list[dict[int, Fraction]]) -> int:
    m = int(entry["m"])
    eta = frac(entry["eta"])
    require(eta >= 0, "negative entry price")
    adaptive, states = bellman(m, eta)
    closed = sum(
        mass * max(Fraction(0), probability(m, n, r) - eta)
        for n, row in enumerate(distribution)
        for r, mass in row.items()
    )
    require(adaptive == closed, "closed adaptive value")
    optimum, budgets = fixed_optimum(m, eta)
    require(budgets == predicted_budgets(m, eta), "predicted fixed budgets")
    require(fs(adaptive) == entry["adaptive_value"], "adaptive value")
    require(fs(optimum) == entry["best_fixed_value"], "fixed value")
    require(budgets == entry["best_fixed_budgets"], "reported budgets")
    gap = adaptive - optimum
    require(fs(gap) == entry["gap"], "reported gap")
    hinges: list[Fraction] = []
    for budget in budgets:
        before = sum(
            mass * max(Fraction(0), eta - probability(m, n, r))
            for n, row in enumerate(distribution[:budget])
            for r, mass in row.items()
        )
        after = sum(
            mass * max(Fraction(0), probability(m, n, r) - eta)
            for n, row in enumerate(distribution[budget:], start=budget)
            for r, mass in row.items()
        )
        hinges.append(before + after)
    require(all(value == gap for value in hinges), "two-sided hinge")
    require([fs(value) for value in hinges] == entry["hinge_decompositions"], "hinge report")
    positive: list[tuple[int, int]] = []
    tied: list[tuple[int, int]] = []
    negative: list[tuple[int, int]] = []
    for n, row in enumerate(distribution):
        for r, mass in row.items():
            if not mass:
                continue
            p = probability(m, n, r)
            (positive if p > eta else tied if p == eta else negative).append((n, r))
    payload = json.dumps(
        {
            "negative": sorted(negative),
            "positive": sorted(positive),
            "tied": sorted(tied),
        },
        sort_keys=True,
        separators=(",", ":"),
    ).encode()
    require(len(positive) == entry["positive_state_count"], "positive count")
    require(len(tied) == entry["tied_state_count"], "tied count")
    require(len(negative) == entry["negative_state_count"], "negative count")
    require(hashlib.sha256(payload).hexdigest() == entry["state_signature_sha256"], "signature")
    return states


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    result = json.loads(args.result.read_text())
    require(result["status"] == "passed", "primary did not pass")
    grid = result["grid"]
    canonical = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    require(hashlib.sha256(canonical).hexdigest() == result["grid_sha256"], "grid digest")
    entries = [*grid, *result["sealed"]]
    by_m: dict[int, list[dict[int, Fraction]]] = {}
    bellman_states = 0
    transition_states = 0
    monotonicity_checks = 0
    tie_entries = 0
    for entry in entries:
        m = int(entry["m"])
        if m not in by_m:
            by_m[m] = rows(m)
            transition_states += sum(len(row) for row in by_m[m])
            for n, row in enumerate(by_m[m][:-1]):
                for r, mass in row.items():
                    if not mass:
                        continue
                    p = probability(m, n, r)
                    require(probability(m, n + 1, r) < p, "repeat monotonicity")
                    require(probability(m, n + 1, r + 1) < p, "discovery monotonicity")
                    monotonicity_checks += 2
        bellman_states += reconstruct(entry, by_m[m])
        tie_entries += len(entry["best_fixed_budgets"]) == 2

    control = result["out_of_scope_control"]
    require(control["eta"] == "-1/100", "control price")
    require(control["classification"] == "refused-negative-price", "control refusal")
    audit = {
        "schema": "theorica.qary-height-two-global-best-fixed-hinge-decomposition-audit/1",
        "status": "passed",
        "primary_imported": False,
        "entries_reconstructed": len(entries),
        "grid_entries": len(grid),
        "sealed_cases": len(result["sealed"]),
        "arities_reconstructed": len(by_m),
        "bellman_states": bellman_states,
        "transition_states": transition_states,
        "pathwise_monotonicity_checks": monotonicity_checks,
        "fixed_tie_entries": tie_entries,
        "prior_settings_recovered": result["prior_global_hinge_recovery"]["settings"],
        "out_of_scope_refusals": 1,
        "grid_sha256": result["grid_sha256"],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
    print(json.dumps(audit, sort_keys=True))


if __name__ == "__main__":
    main()
