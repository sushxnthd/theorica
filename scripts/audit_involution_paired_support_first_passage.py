from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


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


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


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
        fixed = sum(
            multisets(pairs, paired_mass)
            * multisets(fixed, q - 2 * paired_mass)
            for paired_mass in range(q // 2 + 1)
        )
        total = math.comb(total + q - 1, q)
    return total, fixed, (total - fixed) // 2, q // 2


def occupancy(pairs: int, draws: int) -> dict[int, Fraction]:
    if draws == 0:
        return {0: Fraction(1)}
    denominator = math.comb(pairs + draws - 1, draws)
    return {
        support: Fraction(
            math.comb(pairs, support) * math.comb(draws - 1, support - 1),
            denominator,
        )
        for support in range(1, min(pairs, draws) + 1)
    }


def propagated_occupancy(pairs: int, horizon: int) -> list[dict[int, Fraction]]:
    rows = [{0: Fraction(1)}]
    for draws in range(horizon):
        following: dict[int, Fraction] = {}
        for support, mass in rows[-1].items():
            novel = Fraction(pairs - support, pairs + draws)
            for next_support, branch in (
                (support, 1 - novel),
                (support + 1, novel),
            ):
                if branch:
                    following[next_support] = (
                        following.get(next_support, Fraction()) + mass * branch
                    )
        rows.append(following)
    return rows


def independent_process(pairs: int, horizon: int, eta: Fraction) -> dict[str, object]:
    live = {0: Fraction(1)}
    stops: dict[tuple[int, int], Fraction] = {}
    for draws in range(horizon):
        following: dict[int, Fraction] = {}
        for support, mass in live.items():
            novel = Fraction(pairs - support, pairs + draws)
            if novel <= eta:
                stops[(draws, support)] = stops.get((draws, support), Fraction()) + mass
                continue
            repeat_mass = mass * (1 - novel)
            novel_mass = mass * novel
            if repeat_mass:
                following[support] = following.get(support, Fraction()) + repeat_mass
            if novel_mass:
                following[support + 1] = following.get(support + 1, Fraction()) + novel_mass
        live = following
    terminal = sum(live.values())
    expected_draws = sum(draws * mass for (draws, _), mass in stops.items())
    expected_draws += horizon * terminal
    expected_support = sum(support * mass for (_, support), mass in stops.items())
    expected_support += sum(support * mass for support, mass in live.items())
    support_counts: dict[int, int] = {}
    for draws, _ in stops:
        support_counts[draws] = support_counts.get(draws, 0) + 1
    return {
        "terminal_mass": terminal,
        "expected_draws": expected_draws,
        "expected_support": expected_support,
        "value": expected_support - eta * expected_draws,
        "stop_cells": len(stops),
        "max_stop_supports_per_draw": max(support_counts.values(), default=0),
    }


def bellman(pairs: int, horizon: int, eta: Fraction) -> Fraction:
    following: dict[int, Fraction] = {}
    for draws in range(horizon - 1, -1, -1):
        current: dict[int, Fraction] = {}
        supports = (0,) if draws == 0 else range(1, min(pairs, draws) + 1)
        for support in supports:
            novel = Fraction(pairs - support, pairs + draws)
            continuation = novel - eta
            continuation += novel * following.get(support + 1, Fraction())
            continuation += (1 - novel) * following.get(support, Fraction())
            current[support] = max(Fraction(0), continuation)
        following = current
    return following.get(0, Fraction())


def audit_case(record: dict[str, object]) -> int:
    pairs = int(record["pairs"])
    horizon = int(record["horizon"])
    rows = propagated_occupancy(pairs, horizon)
    for draws, row in enumerate(rows):
        require(row == occupancy(pairs, draws), "occupancy reconstruction")
        require(sum(row.values()) == 1, "occupancy normalization")
    settings = list(record["settings"])
    for stored in settings:
        eta = frac(str(stored["eta"]))
        result = independent_process(pairs, horizon, eta)
        require(result["terminal_mass"] == frac(str(stored["terminal_mass"])), "terminal mass")
        require(result["expected_draws"] == frac(str(stored["expected_draws"])), "draw moment")
        require(
            result["expected_support"] == frac(str(stored["expected_support"])),
            "support moment",
        )
        require(result["value"] == frac(str(stored["value"])), "stored value")
        require(result["value"] == bellman(pairs, horizon, eta), "Bellman value")
        require(result["stop_cells"] == int(stored["stop_cells"]), "stop cell count")
        require(
            result["max_stop_supports_per_draw"]
            == int(stored["max_stop_supports_per_draw"]),
            "stop support count",
        )
        require(int(stored["max_stop_supports_per_draw"]) <= 2, "two-support bound")
    return len(settings)


def run(raw_path: Path, summary_path: Path, protocol: Path, output: Path) -> dict[str, object]:
    with gzip.open(raw_path, "rt") as handle:
        raw = json.load(handle)
    summary = json.loads(summary_path.read_text())
    require(summary["raw_results_sha256"] == sha256(raw_path), "raw digest")
    require(raw["protocol_sha256"] == sha256(protocol), "protocol digest")
    opened = list(raw["opened_cases"])
    unseen = list(raw["unseen_cases"])
    require(len(opened) == 24 * 17, "opened case count")
    require(len(unseen) == 3 * 8, "unseen case count")
    checked = sum(audit_case(record) for record in opened + unseen)
    specs = [(6, 2), (4, 3), (6, 3), (8, 3), (6, 4)]
    complete = list(raw["complete_tree_cases"])
    require(len(complete) == len(specs), "complete-tree case count")
    for record, spec in zip(complete, specs):
        total, fixed, pairs, horizon = recurrence(*spec)
        require(
            (record["child_types"], record["fixed"], record["pairs"], record["horizon"])
            == (total, fixed, pairs, horizon),
            "complete-tree recurrence",
        )
    require(
        raw["negative_price_control"]["classification"] == "refused-negative-price",
        "negative-price refusal",
    )
    require(summary["exact_price_settings"] == checked, "setting aggregate")
    require(summary["maximum_stop_supports_per_draw"] <= 2, "summary support bound")
    require(summary["sealed_arity_pairs"] == 6_400, "sealed arity")
    require(summary["sealed_depth_pairs"] == 439_243_762_050_048, "sealed depth")
    result = {
        "status": "INDEPENDENT_PASS",
        "raw_results_sha256": sha256(raw_path),
        "protocol_sha256": sha256(protocol),
        "opened_pair_horizon_cases": len(opened),
        "unseen_pair_horizon_cases": len(unseen),
        "complete_tree_cases": len(complete),
        "exact_price_settings": checked,
        "maximum_stop_supports_per_draw": summary["maximum_stop_supports_per_draw"],
        "zero_primary_imports": True,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    base = root / "results/involution_paired_support_first_passage"
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", type=Path, default=base / "raw_results.json.gz")
    parser.add_argument("--summary", type=Path, default=base / "summary.json")
    parser.add_argument(
        "--protocol",
        type=Path,
        default=root / "docs/INVOLUTION_PAIRED_SUPPORT_FIRST_PASSAGE_PROTOCOL.md",
    )
    parser.add_argument("--output", type=Path, default=base / "independent_audit.json")
    args = parser.parse_args()
    result = run(args.raw, args.summary, args.protocol, args.output)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
