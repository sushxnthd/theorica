from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
import math
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
from typing import Iterator


class AuditError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditError(message)


def frac(text: str) -> Fraction:
    numerator, denominator = text.split("/")
    return Fraction(int(numerator), int(denominator))


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def compositions(total: int, slots: int) -> Iterator[tuple[int, ...]]:
    if slots == 1:
        yield (total,)
        return
    for head in range(total + 1):
        for rest in compositions(total - head, slots - 1):
            yield (head, *rest)


def multisets(kinds: int, size: int) -> int:
    if size == 0:
        return 1
    if kinds == 0:
        return 0
    return math.comb(kinds + size - 1, size)


def recurrence(q: int, height: int) -> tuple[int, int, int, int]:
    total, fixed = 2, 0
    for _ in range(height - 1):
        pairs = (total - fixed) // 2
        next_fixed = 0
        for paired_mass in range(q // 2 + 1):
            next_fixed += multisets(pairs, paired_mass) * multisets(
                fixed, q - 2 * paired_mass
            )
        total, fixed = math.comb(total + q - 1, q), next_fixed
    return total, fixed, (total - fixed) // 2, q // 2


@lru_cache(maxsize=None)
def support_number_items(pairs: int, draws: int) -> tuple[tuple[int, int], ...]:
    if draws == 0:
        return ((0, 1),)
    if pairs <= 12:
        counts: dict[int, int] = {}
        for vector in compositions(draws, pairs):
            support = sum(value != 0 for value in vector)
            counts[support] = counts.get(support, 0) + 1
        return tuple(sorted(counts.items()))
    return tuple(
        (support, math.comb(pairs, support) * math.comb(draws - 1, support - 1))
        for support in range(1, min(pairs, draws) + 1)
    )


def support_numbers(pairs: int, draws: int) -> dict[int, int]:
    return dict(support_number_items(pairs, draws))


def q4_constructive_cells() -> tuple[int, int, int, list[dict[str, int]]]:
    shapes = list(compositions(4, 5))
    fixed_shapes = [shape for shape in shapes if shape == tuple(reversed(shape))]
    canonical_pairs = {
        min(shape, tuple(reversed(shape)))
        for shape in shapes
        if shape != tuple(reversed(shape))
    }
    pairs = len(canonical_pairs)
    fixed = len(fixed_shapes)
    cells: list[dict[str, int]] = []
    total = 0
    for paired_mass in range(3):
        fixed_vectors = list(compositions(4 - 2 * paired_mass, fixed))
        pair_vectors = list(compositions(paired_mass, pairs))
        for support in range(0, min(pairs, paired_mass) + 1):
            count = len(fixed_vectors) * sum(
                sum(value != 0 for value in vector) == support for vector in pair_vectors
            )
            if count:
                cells.append(
                    {"paired_mass": paired_mass, "support": support, "count": count}
                )
                total += count
    return len(shapes), fixed, pairs, cells


def discovery(pairs: int, draws: int, support: int) -> Fraction:
    return Fraction(pairs - support, pairs + draws)


def expected(pairs: int, draws: int) -> Fraction:
    return Fraction(0) if draws == 0 else Fraction(pairs * draws, pairs + draws - 1)


def marginal(pairs: int, draw: int) -> Fraction:
    return expected(pairs, draw) - expected(pairs, draw - 1)


def prices(pairs: int, horizon: int) -> tuple[Fraction, ...]:
    boundary = {Fraction(0), Fraction(1), Fraction(3, 2)}
    boundary.update(marginal(pairs, draw) for draw in range(1, horizon + 1))
    for draws in range(horizon):
        boundary.update(
            discovery(pairs, draws, support) for support in support_numbers(pairs, draws)
        )
    ordered = sorted(boundary)
    result = set(ordered)
    result.update((left + right) / 2 for left, right in itertools.pairwise(ordered))
    return tuple(sorted(result))


def row_probabilities(pairs: int, horizon: int) -> list[dict[int, Fraction]]:
    rows: list[dict[int, Fraction]] = []
    for draws in range(horizon):
        counts = support_numbers(pairs, draws)
        denominator = sum(counts.values())
        rows.append({support: Fraction(count, denominator) for support, count in counts.items()})
    return rows


def direct_fixed(pairs: int, horizon: int, eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [expected(pairs, draws) - eta * draws for draws in range(horizon + 1)]
    optimum = max(values)
    return optimum, [draws for draws, value in enumerate(values) if value == optimum]


def backward_value(pairs: int, horizon: int, eta: Fraction) -> Fraction:
    future: dict[int, Fraction] = {}
    for draws in range(horizon - 1, -1, -1):
        current: dict[int, Fraction] = {}
        supports = [0] if draws == 0 else list(range(1, min(pairs, draws) + 1))
        for support in supports:
            p = discovery(pairs, draws, support)
            continuation = p - eta
            continuation += p * future.get(support + 1, Fraction())
            continuation += (1 - p) * future.get(support, Fraction())
            current[support] = max(Fraction(0), continuation)
        future = current
    return future[0]


def closed_value(
    pairs: int, eta: Fraction, rows: list[dict[int, Fraction]]
) -> Fraction:
    value = Fraction(0)
    for draws, row in enumerate(rows):
        for support, mass in row.items():
            value += mass * max(Fraction(0), discovery(pairs, draws, support) - eta)
    return value


def hinge(
    pairs: int,
    eta: Fraction,
    cutoff: int,
    rows: list[dict[int, Fraction]],
) -> Fraction:
    result = Fraction(0)
    for draws, row in enumerate(rows):
        for support, mass in row.items():
            p = discovery(pairs, draws, support)
            result += mass * (max(Fraction(0), eta - p) if draws < cutoff else max(Fraction(0), p - eta))
    return result


def audit_policy_case(record: dict[str, object]) -> int:
    pairs = int(record["pairs"])
    horizon = int(record["horizon"])
    rows = row_probabilities(pairs, horizon)
    expected_prices = prices(pairs, horizon)
    settings = list(record["settings"])
    require([frac(str(row["eta"])) for row in settings] == list(expected_prices), "price grid")
    for eta, row in zip(expected_prices, settings):
        adaptive = backward_value(pairs, horizon, eta)
        require(adaptive == closed_value(pairs, eta, rows), "adaptive closed form")
        fixed, budgets = direct_fixed(pairs, horizon, eta)
        require(row["adaptive"] == fs(adaptive), "stored adaptive value")
        require(row["fixed"] == fs(fixed), "stored fixed value")
        require(row["budgets"] == budgets, "stored budgets")
        gap = adaptive - fixed
        require(row["gap"] == fs(gap), "stored gap")
        require(all(hinge(pairs, eta, budget, rows) == gap for budget in budgets), "hinge identity")
    return len(settings)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(raw_path: Path, summary_path: Path, protocol: Path, output: Path) -> dict[str, object]:
    with gzip.open(raw_path, "rt") as handle:
        raw = json.load(handle)
    summary = json.loads(summary_path.read_text())
    require(summary["raw_results_sha256"] == sha256(raw_path), "raw digest")
    require(raw["protocol_sha256"] == sha256(protocol), "protocol digest")
    child_types, fixed, pairs, cells = q4_constructive_cells()
    catalogue = raw["explicit_q4_height3"]
    require((child_types, fixed, pairs) == (70, 6, 32), "constructive orbit split")
    require(catalogue["cells"] == cells and sum(row["count"] for row in cells) == 1326, "catalogue cells")
    complete_specs = [(6, 2), (4, 3), (6, 3), (8, 3), (6, 4)]
    for record, spec in zip(raw["complete_tree_cases"], complete_specs):
        total, child_fixed, child_pairs, m = recurrence(*spec)
        require(
            (record["child_types"], record["fixed"], record["pairs"], record["m"])
            == (total, child_fixed, child_pairs, m),
            "complete-tree recurrence",
        )
    synthetic = list(raw["synthetic_cases"])
    require(len(synthetic) == 756, "synthetic case count")
    for record in synthetic:
        p, f, m = int(record["pairs"]), int(record["fixed"]), int(record["m"])
        total = sum(multisets(p, n) * multisets(f, 2 * (m - n)) for n in range(m + 1))
        require(record["total"] == total, "synthetic structural count")
        require(record["classification"] == ("terminal-only" if f == 0 else "sequential"), "classification")
    for control in raw["f_zero_controls"]:
        m = int(control["m"])
        require(
            [row["classification"] for row in control["strata"]]
            == ["refused-empty-stratum"] * m + ["nonempty"],
            "F=0 refusal boundary",
        )
    checked_settings = sum(audit_policy_case(record) for record in raw["policy_cases"])
    require(raw["negative_price_control"]["classification"] == "refused-negative-price", "negative price")
    counterexample = raw["frozen_prediction_counterexample"]
    require(counterexample["actual_optimal_budgets"] == [1, 2], "P=1 counterexample")
    require(direct_fixed(1, 2, Fraction(0))[1] == [1, 2], "independent P=1 counterexample")
    result = {
        "status": "INDEPENDENT_REFORMULATED_PASS",
        "frozen_prediction": "INDEPENDENTLY_FALSIFIED_AT_P1_ZERO_PRICE",
        "raw_results_sha256": sha256(raw_path),
        "protocol_sha256": sha256(protocol),
        "constructive_q4_fixed_parents": sum(row["count"] for row in cells),
        "complete_tree_cases": len(complete_specs),
        "synthetic_cases": len(synthetic),
        "policy_cases": len(raw["policy_cases"]),
        "exact_price_settings": checked_settings,
        "zero_primary_imports": True,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    base = root / "results/involution_paired_support_global_policy"
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", type=Path, default=base / "raw_results.json.gz")
    parser.add_argument("--summary", type=Path, default=base / "summary.json")
    parser.add_argument(
        "--protocol",
        type=Path,
        default=root / "docs/INVOLUTION_PAIRED_SUPPORT_GLOBAL_POLICY_PROTOCOL.md",
    )
    parser.add_argument("--output", type=Path, default=base / "independent_audit.json")
    args = parser.parse_args()
    print(json.dumps(run(args.raw, args.summary, args.protocol, args.output), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
