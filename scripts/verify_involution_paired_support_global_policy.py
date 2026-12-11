from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Iterator


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def parse_fraction(text: str) -> Fraction:
    numerator, denominator = text.split("/")
    return Fraction(int(numerator), int(denominator))


def weak_compositions(total: int, parts: int) -> Iterator[tuple[int, ...]]:
    require(total >= 0 and parts >= 1, "invalid composition request")
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, parts - 1):
            yield (first, *tail)


def multiset_count(types: int, total: int) -> int:
    require(types >= 0 and total >= 0, "invalid multiset request")
    if total == 0:
        return 1
    if types == 0:
        return 0
    return math.comb(types + total - 1, total)


def complement_shape_step(q: int, n_types: int, fixed_types: int) -> tuple[int, int]:
    require(q >= 1 and 0 <= fixed_types <= n_types, "invalid recurrence input")
    require((n_types - fixed_types) % 2 == 0, "non-fixed types do not pair")
    pairs = (n_types - fixed_types) // 2
    next_types = math.comb(n_types + q - 1, q)
    next_fixed = sum(
        multiset_count(pairs, r) * multiset_count(fixed_types, q - 2 * r)
        for r in range(q // 2 + 1)
    )
    return next_types, next_fixed


def child_involution(q: int, parent_height: int) -> tuple[int, int, int, int]:
    require(parent_height >= 1, "parent height must be positive")
    n_types, fixed_types = 2, 0
    for _ in range(parent_height - 1):
        n_types, fixed_types = complement_shape_step(q, n_types, fixed_types)
    pairs = (n_types - fixed_types) // 2
    return n_types, fixed_types, pairs, q // 2


def support_counts(pairs: int, paired_mass: int) -> dict[int, int]:
    require(pairs >= 1 and paired_mass >= 0, "invalid support row")
    if paired_mass == 0:
        return {0: 1}
    return {
        support: math.comb(pairs, support) * math.comb(paired_mass - 1, support - 1)
        for support in range(1, min(pairs, paired_mass) + 1)
    }


def support_rows(pairs: int, horizon: int) -> list[dict[int, Fraction]]:
    rows: list[dict[int, Fraction]] = []
    for paired_mass in range(horizon):
        counts = support_counts(pairs, paired_mass)
        denominator = math.comb(pairs + paired_mass - 1, paired_mass)
        row = {support: Fraction(count, denominator) for support, count in counts.items()}
        require(sum(row.values()) == 1, "support row not normalized")
        rows.append(row)
    return rows


def discovery(pairs: int, paired_mass: int, support: int) -> Fraction:
    require(0 <= support <= min(pairs, paired_mass), "invalid discovery state")
    return Fraction(pairs - support, pairs + paired_mass)


def expected_support(pairs: int, queries: int) -> Fraction:
    require(pairs >= 1 and queries >= 0, "invalid support expectation")
    if queries == 0:
        return Fraction(0)
    return Fraction(pairs * queries, pairs + queries - 1)


def fixed_marginal(pairs: int, query: int) -> Fraction:
    require(pairs >= 1 and query >= 1, "invalid fixed marginal")
    return expected_support(pairs, query) - expected_support(pairs, query - 1)


def fixed_value(pairs: int, budget: int, eta: Fraction) -> Fraction:
    return expected_support(pairs, budget) - eta * budget


def best_fixed(pairs: int, horizon: int, eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [fixed_value(pairs, budget, eta) for budget in range(horizon + 1)]
    optimum = max(values)
    return optimum, [budget for budget, value in enumerate(values) if value == optimum]


def predicted_budgets(pairs: int, horizon: int, eta: Fraction) -> list[int]:
    if pairs == 1:
        if eta == 0:
            return list(range(1, horizon + 1))
        if eta < 1:
            return [1]
        if eta == 1:
            return [0, 1]
        return [0]
    marginals = [fixed_marginal(pairs, query) for query in range(1, horizon + 1)]
    positive = sum(value > eta for value in marginals)
    tied = [query for query, value in enumerate(marginals, start=1) if value == eta]
    require(len(tied) <= 1, "fixed marginals are not strictly decreasing before zero")
    return [positive, positive + 1] if tied else [positive]


def adaptive_forward(pairs: int, horizon: int, eta: Fraction) -> Fraction:
    masses = {0: Fraction(1)}
    value = Fraction(0)
    for paired_mass in range(horizon):
        following: dict[int, Fraction] = {}
        for support, mass in masses.items():
            probability = discovery(pairs, paired_mass, support)
            if probability <= eta:
                continue
            value += mass * (probability - eta)
            if probability < 1:
                following[support] = following.get(support, Fraction()) + mass * (1 - probability)
            if probability:
                following[support + 1] = following.get(support + 1, Fraction()) + mass * probability
        masses = following
    return value


def adaptive_bellman(pairs: int, horizon: int, eta: Fraction) -> Fraction:
    following: dict[int, Fraction] = {}
    for paired_mass in range(horizon - 1, -1, -1):
        current: dict[int, Fraction] = {}
        supports = (0,) if paired_mass == 0 else range(1, min(pairs, paired_mass) + 1)
        for support in supports:
            probability = discovery(pairs, paired_mass, support)
            continuation = probability - eta
            continuation += probability * following.get(support + 1, Fraction())
            continuation += (1 - probability) * following.get(support, Fraction())
            current[support] = max(Fraction(0), continuation)
        following = current
    return following[0]


def adaptive_closed(
    pairs: int, eta: Fraction, rows: list[dict[int, Fraction]]
) -> Fraction:
    return sum(
        mass * max(Fraction(0), discovery(pairs, paired_mass, support) - eta)
        for paired_mass, row in enumerate(rows)
        for support, mass in row.items()
    )


def hinge_gap(
    pairs: int,
    eta: Fraction,
    budget: int,
    rows: list[dict[int, Fraction]],
) -> Fraction:
    before = sum(
        mass * max(Fraction(0), eta - discovery(pairs, paired_mass, support))
        for paired_mass, row in enumerate(rows[:budget])
        for support, mass in row.items()
    )
    after = sum(
        mass * max(Fraction(0), discovery(pairs, paired_mass, support) - eta)
        for paired_mass, row in enumerate(rows[budget:], start=budget)
        for support, mass in row.items()
    )
    return before + after


def check_monotonicity(pairs: int, horizon: int) -> tuple[int, int]:
    strict = 0
    absorbing = 0
    for paired_mass in range(horizon - 1):
        for support in support_counts(pairs, paired_mass):
            probability = discovery(pairs, paired_mass, support)
            repeat = discovery(pairs, paired_mass + 1, support)
            if probability:
                novel = discovery(pairs, paired_mass + 1, support + 1)
                require(repeat < probability and novel < probability, "positive discovery not strict")
                strict += 2
            else:
                require(repeat == 0 and support == pairs, "zero discovery not absorbing")
                absorbing += 1
    return strict, absorbing


def exhaustive_prices(pairs: int, horizon: int) -> tuple[Fraction, ...]:
    boundaries = {Fraction(0), Fraction(1), Fraction(3, 2)}
    boundaries.update(fixed_marginal(pairs, query) for query in range(1, horizon + 1))
    boundaries.update(
        discovery(pairs, paired_mass, support)
        for paired_mass in range(horizon)
        for support in support_counts(pairs, paired_mass)
    )
    ordered = sorted(boundaries)
    prices = set(ordered)
    prices.update((left + right) / 2 for left, right in itertools.pairwise(ordered))
    return tuple(sorted(prices))


def check_policy_case(pairs: int, horizon: int) -> dict[str, object]:
    rows = support_rows(pairs, horizon)
    strict, absorbing = check_monotonicity(pairs, horizon)
    settings: list[dict[str, object]] = []
    for eta in exhaustive_prices(pairs, horizon):
        forward = adaptive_forward(pairs, horizon, eta)
        backward = adaptive_bellman(pairs, horizon, eta)
        closed = adaptive_closed(pairs, eta, rows)
        require(forward == backward == closed, "adaptive value mismatch")
        fixed, budgets = best_fixed(pairs, horizon, eta)
        require(budgets == predicted_budgets(pairs, horizon, eta), "budget mismatch")
        gap = forward - fixed
        hinges = [hinge_gap(pairs, eta, budget, rows) for budget in budgets]
        require(all(value == gap for value in hinges), "hinge decomposition mismatch")
        settings.append(
            {
                "eta": fs(eta),
                "adaptive": fs(forward),
                "fixed": fs(fixed),
                "budgets": budgets,
                "gap": fs(gap),
                "hinges": [fs(value) for value in hinges],
            }
        )
    return {
        "pairs": pairs,
        "horizon": horizon,
        "strict_successor_checks": strict,
        "absorbing_zero_checks": absorbing,
        "settings": settings,
    }


def explicit_q4_height3_catalogue() -> dict[str, object]:
    child_shapes = list(weak_compositions(4, 5))
    require(len(child_shapes) == 70, "q=4 height-two child catalogue size")
    index = {shape: offset for offset, shape in enumerate(child_shapes)}
    complement = {offset: index[tuple(reversed(shape))] for offset, shape in enumerate(child_shapes)}
    fixed = sorted(offset for offset, image in complement.items() if offset == image)
    pair_representatives = sorted(offset for offset, image in complement.items() if offset < image)
    require(len(fixed) == 6 and len(pair_representatives) == 32, "child orbit split")
    pair_id = {
        member: pair
        for pair, representative in enumerate(pair_representatives)
        for member in (representative, complement[representative])
    }
    cells: Counter[tuple[int, int]] = Counter()
    fixed_parents = 0
    ambient = 0
    for parent in itertools.combinations_with_replacement(range(len(child_shapes)), 4):
        ambient += 1
        if tuple(sorted(complement[child] for child in parent)) != parent:
            continue
        fixed_parents += 1
        counts = Counter(parent)
        pair_multiplicities = [counts[representative] for representative in pair_representatives]
        require(
            all(counts[representative] == counts[complement[representative]] for representative in pair_representatives),
            "fixed parent has unequal pair multiplicity",
        )
        paired_mass = sum(pair_multiplicities)
        support = sum(value > 0 for value in pair_multiplicities)
        require(all(child in fixed or child in pair_id for child in parent), "unclassified child")
        cells[(paired_mass, support)] += 1
    require(ambient == math.comb(73, 4), "ambient q=4 height-three count")
    require(fixed_parents == 1326, "fixed q=4 height-three count")
    predicted: dict[tuple[int, int], int] = {}
    for paired_mass in range(3):
        fixed_factor = multiset_count(6, 4 - 2 * paired_mass)
        for support, count in support_counts(32, paired_mass).items():
            predicted[(paired_mass, support)] = count * fixed_factor
    require(dict(cells) == predicted, "explicit q=4 support cells disagree")
    return {
        "child_types": len(child_shapes),
        "child_fixed": len(fixed),
        "child_pairs": len(pair_representatives),
        "ambient_parents": ambient,
        "fixed_parents": fixed_parents,
        "cells": [
            {"paired_mass": n, "support": r, "count": count}
            for (n, r), count in sorted(cells.items())
        ],
    }


def structure_case(pairs: int, fixed: int, m: int) -> dict[str, object]:
    strata: list[dict[str, object]] = []
    total = 0
    for paired_mass in range(m + 1):
        fixed_factor = multiset_count(fixed, 2 * (m - paired_mass))
        pair_factor = math.comb(pairs + paired_mass - 1, paired_mass)
        count = fixed_factor * pair_factor
        total += count
        strata.append(
            {
                "paired_mass": paired_mass,
                "count": count,
                "classification": "nonempty" if count else "refused-empty-stratum",
            }
        )
    return {"pairs": pairs, "fixed": fixed, "m": m, "total": total, "strata": strata}


def negative_price_refusal() -> dict[str, str]:
    try:
        eta = Fraction(-1, 100)
        require(eta >= 0, "price outside nonnegative theorem scope")
    except VerificationError as error:
        return {"classification": "refused-negative-price", "message": str(error)}
    raise VerificationError("negative price was accepted")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_gzip_json(path: Path, payload: object) -> None:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as handle:
            handle.write(encoded)


def run(output_dir: Path, protocol: Path) -> dict[str, object]:
    explicit = explicit_q4_height3_catalogue()
    complete_specs = [
        ("height-two-recovery", 6, 2),
        ("explicit-height-three", 4, 3),
        ("adaptive-height-three", 6, 3),
        ("sealed-arity", 8, 3),
        ("sealed-depth", 6, 4),
    ]
    complete: list[dict[str, object]] = []
    policy_keys: set[tuple[int, int]] = set()
    for name, q, height in complete_specs:
        n_types, fixed, pairs, m = child_involution(q, height)
        require(fixed >= 1, "complete-tree sequential family lacks fixed child")
        policy_keys.add((pairs, m))
        complete.append(
            {
                "name": name,
                "q": q,
                "height": height,
                "child_types": n_types,
                "fixed": fixed,
                "pairs": pairs,
                "m": m,
            }
        )
    synthetic: list[dict[str, object]] = []
    f_zero: list[dict[str, object]] = []
    for pairs in range(1, 13):
        for fixed in range(9):
            for m in range(1, 8):
                structure = structure_case(pairs, fixed, m)
                if fixed == 0:
                    require(
                        all(row["count"] == 0 for row in structure["strata"][:-1])
                        and structure["strata"][-1]["count"] > 0,
                        "F=0 feasibility boundary mismatch",
                    )
                    f_zero.append(structure)
                else:
                    require(all(row["count"] > 0 for row in structure["strata"]), "F>=1 empty stratum")
                    policy_keys.add((pairs, m))
                synthetic.append(
                    {
                        "pairs": pairs,
                        "fixed": fixed,
                        "m": m,
                        "classification": "terminal-only" if fixed == 0 else "sequential",
                        "total": structure["total"],
                    }
                )
    policies = [check_policy_case(pairs, horizon) for pairs, horizon in sorted(policy_keys)]
    raw = {
        "schema": "theorica.involution-paired-support-global-policy.v1",
        "protocol_sha256": sha256(protocol),
        "explicit_q4_height3": explicit,
        "complete_tree_cases": complete,
        "synthetic_cases": synthetic,
        "f_zero_controls": f_zero,
        "policy_cases": policies,
        "negative_price_control": negative_price_refusal(),
        "frozen_prediction_counterexample": {
            "pairs": 1,
            "horizon": 2,
            "eta": "0/1",
            "actual_optimal_budgets": [1, 2],
            "frozen_adjacent_tie_claim": "false",
            "reformulation": "strict ladder for P>=2; exact degenerate P=1 policy separately",
        },
    }
    raw_path = output_dir / "raw_results.json.gz"
    write_gzip_json(raw_path, raw)
    settings = sum(len(case["settings"]) for case in policies)
    summary = {
        "status": "REFORMULATED_PASS",
        "frozen_prediction": "FALSIFIED_AT_P1_ZERO_PRICE",
        "claim_scope": "exact support, uniform conditional classes, unit discovery reward, finite horizon, nonnegative linear price",
        "protocol_sha256": raw["protocol_sha256"],
        "raw_results_sha256": sha256(raw_path),
        "explicit_fixed_parents": explicit["fixed_parents"],
        "complete_tree_cases": len(complete),
        "synthetic_involutions": len(synthetic),
        "f_zero_refusal_controls": len(f_zero),
        "unique_policy_cases": len(policies),
        "exact_price_settings": settings,
        "sealed_arity_pairs": complete[3]["pairs"],
        "sealed_depth_pairs": complete[4]["pairs"],
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    return summary


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=root / "results/involution_paired_support_global_policy",
    )
    parser.add_argument(
        "--protocol",
        type=Path,
        default=root / "docs/INVOLUTION_PAIRED_SUPPORT_GLOBAL_POLICY_PROTOCOL.md",
    )
    args = parser.parse_args()
    summary = run(args.output_dir, args.protocol)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
