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


def parse_fraction(text: str) -> Fraction:
    numerator, denominator = text.split("/")
    return Fraction(int(numerator), int(denominator))


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def p(m: int, n: int, r: int) -> Fraction:
    return Fraction(m - r, m + n)


def recursive_rows(m: int) -> list[dict[int, Fraction]]:
    rows = [{0: Fraction(1)}]
    for n in range(m - 1):
        following: dict[int, Fraction] = {}
        for r, mass in rows[-1].items():
            probability = p(m, n, r)
            following[r + 1] = following.get(r + 1, Fraction()) + mass * probability
            following[r] = following.get(r, Fraction()) + mass * (1 - probability)
        require(sum(following.values()) == 1, "transition row not normalized")
        rows.append(following)
    return rows


def fixed_value(m: int, n: int, eta: Fraction) -> Fraction:
    return Fraction(0) if n == 0 else Fraction(m * n, m + n - 1) - eta * n


def best_fixed(m: int, eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [fixed_value(m, n, eta) for n in range(m + 1)]
    optimum = max(values)
    return optimum, [n for n, value in enumerate(values) if value == optimum]


def bellman(m: int, eta: Fraction) -> tuple[Fraction, int]:
    following = {r: Fraction(0) for r in range(m + 1)}
    states = 0
    for n in range(m - 1, -1, -1):
        current: dict[int, Fraction] = {}
        for r in range(0 if n == 0 else 1, min(m, n) + 1):
            probability = p(m, n, r)
            continuation = (
                probability
                - eta
                + probability * following.get(r + 1, Fraction(0))
                + (1 - probability) * following.get(r, Fraction(0))
            )
            current[r] = max(Fraction(0), continuation)
            states += 1
        following = current
    return following[0], states


def reconstruct_entry(entry: dict[str, object], rows: list[dict[int, Fraction]]) -> int:
    m = int(entry["m"])
    eta = parse_fraction(str(entry["eta"]))
    ceiling = Fraction(m, 2 * (2 * m - 1))
    require(0 <= eta <= ceiling, "entry outside theorem scope")
    adaptive, states = bellman(m, eta)
    fixed, budgets = best_fixed(m, eta)
    gap = sum(
        mass * (eta - p(m, n, r))
        for n, row in enumerate(rows)
        for r, mass in row.items()
        if p(m, n, r) < eta
    )
    negative: list[tuple[int, int]] = []
    tied: list[tuple[int, int]] = []
    for n, row in enumerate(rows):
        for r, mass in row.items():
            if not mass:
                continue
            probability = p(m, n, r)
            if probability < eta:
                negative.append((n, r))
            elif probability == eta:
                tied.append((n, r))
    payload = json.dumps(
        {"negative": sorted(negative), "tied": sorted(tied)},
        sort_keys=True,
        separators=(",", ":"),
    ).encode()
    signature = hashlib.sha256(payload).hexdigest()
    require(fs(adaptive) == entry["adaptive_value"], "Bellman value mismatch")
    require(fs(fixed) == entry["best_fixed_value"], "fixed value mismatch")
    require(budgets == entry["best_fixed_budgets"], "fixed budgets mismatch")
    require(fs(adaptive - fixed) == entry["gap"], "reported gap mismatch")
    require(fs(gap) == entry["predicted_gap"], "hinge sum mismatch")
    require(len(negative) == entry["negative_state_count"], "negative count mismatch")
    require(len(tied) == entry["tied_state_count"], "tie count mismatch")
    require(signature == entry["state_signature_sha256"], "signature mismatch")
    return states


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    result = json.loads(args.result.read_text())
    require(result["status"] == "passed", "primary result did not pass")
    grid = result["grid"]
    canonical = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    require(hashlib.sha256(canonical).hexdigest() == result["grid_sha256"], "grid hash")

    entries = [*grid, *result["sealed"]]
    rows_by_m: dict[int, list[dict[int, Fraction]]] = {}
    bellman_states = 0
    transition_states = 0
    monotonicity_checks = 0
    for entry in entries:
        m = int(entry["m"])
        if m not in rows_by_m:
            rows_by_m[m] = recursive_rows(m)
            transition_states += sum(len(row) for row in rows_by_m[m])
            for n, row in enumerate(rows_by_m[m][:-1]):
                for r, mass in row.items():
                    if not mass:
                        continue
                    probability = p(m, n, r)
                    require(p(m, n + 1, r) < probability, "repeat monotonicity")
                    require(p(m, n + 1, r + 1) < probability, "discovery monotonicity")
                    monotonicity_checks += 2
        bellman_states += reconstruct_entry(entry, rows_by_m[m])

    control = result["out_of_scope_control"]
    m = int(control["m"])
    eta = parse_fraction(control["eta"])
    ceiling = Fraction(m, 2 * (2 * m - 1))
    _, budgets = best_fixed(m, eta)
    require(eta > ceiling and m not in budgets, "out-of-scope refusal mismatch")
    require(control["classification"] == "refused-best-fixed-comparator-changed", "refusal")

    audit = {
        "schema": "theorica.qary-height-two-global-adaptivity-hinge-sum-audit/1",
        "status": "passed",
        "primary_imported": False,
        "entries_reconstructed": len(entries),
        "grid_entries": len(grid),
        "sealed_cases": len(result["sealed"]),
        "arities_reconstructed": len(rows_by_m),
        "bellman_states": bellman_states,
        "transition_states": transition_states,
        "pathwise_monotonicity_checks": monotonicity_checks,
        "prior_chamber_checks": result["prior_nine_chambers"]["checks"],
        "out_of_scope_refusals": 1,
        "grid_sha256": result["grid_sha256"],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
    print(json.dumps(audit, sort_keys=True))


if __name__ == "__main__":
    main()
