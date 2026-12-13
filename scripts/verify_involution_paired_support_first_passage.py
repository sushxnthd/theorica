from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def ceil_fraction(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def multiset_count(types: int, size: int) -> int:
    if size == 0:
        return 1
    if types == 0:
        return 0
    return math.comb(types + size - 1, size)


def complement_step(q: int, total: int, fixed: int) -> tuple[int, int]:
    require(q >= 1 and 0 <= fixed <= total and (total - fixed) % 2 == 0, "recurrence input")
    pairs = (total - fixed) // 2
    next_fixed = sum(
        multiset_count(pairs, paired_mass)
        * multiset_count(fixed, q - 2 * paired_mass)
        for paired_mass in range(q // 2 + 1)
    )
    return math.comb(total + q - 1, q), next_fixed


def child_involution(q: int, height: int) -> tuple[int, int, int, int]:
    require(height >= 1, "height")
    total, fixed = 2, 0
    for _ in range(height - 1):
        total, fixed = complement_step(q, total, fixed)
    return total, fixed, (total - fixed) // 2, q // 2


def valid_state(pairs: int, draws: int, support: int) -> bool:
    if draws == 0:
        return support == 0
    return 1 <= support <= min(pairs, draws)


def occupancy_mass(pairs: int, draws: int, support: int) -> Fraction:
    if not valid_state(pairs, draws, support):
        return Fraction(0)
    if draws == 0:
        return Fraction(1)
    numerator = math.comb(pairs, support) * math.comb(draws - 1, support - 1)
    return Fraction(numerator, math.comb(pairs + draws - 1, draws))


def discovery(pairs: int, draws: int, support: int) -> Fraction:
    require(valid_state(pairs, draws, support), "discovery state")
    return Fraction(pairs - support, pairs + draws)


def support_values(pairs: int, draws: int) -> range | tuple[int]:
    if draws == 0:
        return (0,)
    return range(1, min(pairs, draws) + 1)


def candidate_stops(pairs: int, draws: int, eta: Fraction) -> tuple[int, ...]:
    boundary = Fraction(pairs) - eta * (pairs + draws)
    upper = boundary + eta + 1
    lower_integer = max(0, ceil_fraction(boundary))
    upper_integer = min(min(pairs, draws) + 1, ceil_fraction(upper))
    return tuple(
        support
        for support in range(lower_integer, upper_integer)
        if valid_state(pairs, draws, support)
    )


def first_stop_cell(pairs: int, draws: int, support: int, eta: Fraction) -> Fraction:
    require(draws >= 1, "positive draw count")
    if discovery(pairs, draws, support) > eta:
        return Fraction(0)
    denominator = pairs + draws - 1
    mass = Fraction(0)
    if valid_state(pairs, draws - 1, support):
        predecessor = discovery(pairs, draws - 1, support)
        if predecessor > eta:
            mass += occupancy_mass(pairs, draws - 1, support) * Fraction(
                draws - 1 + support, denominator
            )
    if valid_state(pairs, draws - 1, support - 1):
        predecessor = discovery(pairs, draws - 1, support - 1)
        if predecessor > eta:
            mass += occupancy_mass(pairs, draws - 1, support - 1) * Fraction(
                pairs - support + 1, denominator
            )
    return mass


def first_passage(pairs: int, horizon: int, eta: Fraction) -> dict[str, object]:
    require(pairs >= 1 and horizon >= 0, "first-passage input")
    require(eta >= 0, "price outside nonnegative theorem scope")
    if horizon == 0:
        return {
            "stops": [],
            "terminal_mass": "1/1",
            "expected_draws": "0/1",
            "expected_support": "0/1",
            "value": "0/1",
            "max_stop_supports_per_draw": 0,
            "occupancy_evaluations": 1,
        }
    if eta >= 1:
        return {
            "stops": [{"draws": 0, "support": 0, "mass": "1/1"}],
            "terminal_mass": "0/1",
            "expected_draws": "0/1",
            "expected_support": "0/1",
            "value": "0/1",
            "max_stop_supports_per_draw": 1,
            "occupancy_evaluations": 1,
        }

    stops: list[dict[str, object]] = []
    stop_probability = Fraction(0)
    stopped_support = Fraction(0)
    stopped_draws = Fraction(0)
    max_supports = 0
    evaluations = 0
    for draws in range(1, horizon):
        candidates = candidate_stops(pairs, draws, eta)
        require(len(candidates) <= 2, "first-passage support bound")
        positive = 0
        for support in candidates:
            mass = first_stop_cell(pairs, draws, support, eta)
            evaluations += 2
            if not mass:
                continue
            positive += 1
            stop_probability += mass
            stopped_draws += draws * mass
            stopped_support += support * mass
            stops.append({"draws": draws, "support": support, "mass": fs(mass)})
        max_supports = max(max_supports, positive)

    terminal_mass = Fraction(0)
    terminal_support = Fraction(0)
    predecessor_draws = horizon - 1
    for support in support_values(pairs, predecessor_draws):
        probability = occupancy_mass(pairs, predecessor_draws, support)
        evaluations += 1
        novel = discovery(pairs, predecessor_draws, support)
        if novel <= eta:
            continue
        terminal_mass += probability
        terminal_support += probability * (support + novel)
    require(stop_probability + terminal_mass == 1, "first-passage mass conservation")
    expected_draws = stopped_draws + horizon * terminal_mass
    expected_support = stopped_support + terminal_support
    return {
        "stops": stops,
        "terminal_mass": fs(terminal_mass),
        "expected_draws": fs(expected_draws),
        "expected_support": fs(expected_support),
        "value": fs(expected_support - eta * expected_draws),
        "max_stop_supports_per_draw": max_supports,
        "occupancy_evaluations": evaluations,
    }


def direct_forward(pairs: int, horizon: int, eta: Fraction) -> dict[str, object]:
    states = {0: Fraction(1)}
    stops: dict[tuple[int, int], Fraction] = {}
    for draws in range(horizon):
        following: dict[int, Fraction] = {}
        for support, mass in states.items():
            probability = discovery(pairs, draws, support)
            if probability <= eta:
                stops[(draws, support)] = stops.get((draws, support), Fraction()) + mass
                continue
            repeat_mass = mass * (1 - probability)
            novel_mass = mass * probability
            if repeat_mass:
                following[support] = following.get(support, Fraction()) + repeat_mass
            if novel_mass:
                following[support + 1] = following.get(support + 1, Fraction()) + novel_mass
        states = following
    terminal_mass = sum(states.values())
    expected_draws = sum(draws * mass for (draws, _), mass in stops.items())
    expected_draws += horizon * terminal_mass
    expected_support = sum(support * mass for (_, support), mass in stops.items())
    expected_support += sum(support * mass for support, mass in states.items())
    return {
        "stops": stops,
        "terminal_mass": terminal_mass,
        "expected_draws": expected_draws,
        "expected_support": expected_support,
        "value": expected_support - eta * expected_draws,
    }


def bellman_value(pairs: int, horizon: int, eta: Fraction) -> Fraction:
    future: dict[int, Fraction] = {}
    for draws in range(horizon - 1, -1, -1):
        current: dict[int, Fraction] = {}
        for support in support_values(pairs, draws):
            probability = discovery(pairs, draws, support)
            continuation = probability - eta
            continuation += probability * future.get(support + 1, Fraction())
            continuation += (1 - probability) * future.get(support, Fraction())
            current[support] = continuation if continuation > 0 else Fraction(0)
        future = current
    return future.get(0, Fraction())


def price_grid(pairs: int, horizon: int) -> tuple[Fraction, ...]:
    boundaries = {Fraction(0), Fraction(1)}
    for draws in range(horizon):
        boundaries.update(
            discovery(pairs, draws, support)
            for support in support_values(pairs, draws)
        )
    ordered = sorted(boundaries)
    values = set(ordered)
    values.update((left + right) / 2 for left, right in itertools.pairwise(ordered))
    return tuple(sorted(values))


def parse(text: str) -> Fraction:
    numerator, denominator = text.split("/")
    return Fraction(int(numerator), int(denominator))


def check_case(pairs: int, horizon: int) -> dict[str, object]:
    settings: list[dict[str, object]] = []
    max_supports = 0
    for eta in price_grid(pairs, horizon):
        closed = first_passage(pairs, horizon, eta)
        forward = direct_forward(pairs, horizon, eta)
        stored_stops = {
            (int(row["draws"]), int(row["support"])): parse(str(row["mass"]))
            for row in closed["stops"]
        }
        require(stored_stops == forward["stops"], "first-stop distribution mismatch")
        require(parse(str(closed["terminal_mass"])) == forward["terminal_mass"], "terminal mass")
        require(parse(str(closed["expected_draws"])) == forward["expected_draws"], "expected draws")
        require(
            parse(str(closed["expected_support"])) == forward["expected_support"],
            "expected support",
        )
        require(parse(str(closed["value"])) == forward["value"], "forward value")
        require(forward["value"] == bellman_value(pairs, horizon, eta), "Bellman value")
        max_supports = max(max_supports, int(closed["max_stop_supports_per_draw"]))
        settings.append(
            {
                "eta": fs(eta),
                "expected_draws": closed["expected_draws"],
                "expected_support": closed["expected_support"],
                "value": closed["value"],
                "terminal_mass": closed["terminal_mass"],
                "stop_cells": len(closed["stops"]),
                "max_stop_supports_per_draw": closed["max_stop_supports_per_draw"],
                "occupancy_evaluations": closed["occupancy_evaluations"],
            }
        )
    return {
        "pairs": pairs,
        "horizon": horizon,
        "price_settings": len(settings),
        "max_stop_supports_per_draw": max_supports,
        "settings": settings,
    }


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_gzip(path: Path, payload: object) -> None:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as stream:
            stream.write(encoded)


def run(output_dir: Path, protocol: Path) -> dict[str, object]:
    opened = [check_case(pairs, horizon) for pairs in range(1, 25) for horizon in range(17)]
    unseen = [
        check_case(pairs, horizon)
        for pairs in (31, 257, 65_537)
        for horizon in (1, 2, 3, 5, 8, 13, 21, 40)
    ]
    complete_specs = [
        ("height-two", 6, 2),
        ("height-three-q4", 4, 3),
        ("height-three-q6", 6, 3),
        ("sealed-arity", 8, 3),
        ("sealed-depth", 6, 4),
    ]
    complete = []
    for name, q, height in complete_specs:
        total, fixed, pairs, horizon = child_involution(q, height)
        record = check_case(pairs, horizon)
        complete.append(
            {
                "name": name,
                "q": q,
                "height": height,
                "child_types": total,
                "fixed": fixed,
                "pairs": pairs,
                "horizon": horizon,
                "price_settings": record["price_settings"],
                "max_stop_supports_per_draw": record["max_stop_supports_per_draw"],
            }
        )
    try:
        first_passage(7, 4, Fraction(-1, 100))
    except VerificationError as error:
        negative = {"classification": "refused-negative-price", "message": str(error)}
    else:
        raise VerificationError("negative price accepted")
    raw = {
        "schema": "theorica.involution-paired-support-first-passage.v1",
        "protocol_sha256": sha256(protocol),
        "opened_cases": opened,
        "unseen_cases": unseen,
        "complete_tree_cases": complete,
        "negative_price_control": negative,
    }
    raw_path = output_dir / "raw_results.json.gz"
    write_gzip(raw_path, raw)
    all_cases = opened + unseen
    summary = {
        "status": "PASS",
        "claim": (
            "exact first-passage law with at most two stop supports per draw "
            "and O(H) evaluation"
        ),
        "protocol_sha256": raw["protocol_sha256"],
        "raw_results_sha256": sha256(raw_path),
        "opened_pair_horizon_cases": len(opened),
        "unseen_pair_horizon_cases": len(unseen),
        "complete_tree_cases": len(complete),
        "exact_price_settings": sum(int(case["price_settings"]) for case in all_cases),
        "maximum_stop_supports_per_draw": max(
            int(case["max_stop_supports_per_draw"]) for case in all_cases
        ),
        "sealed_arity_pairs": complete[3]["pairs"],
        "sealed_depth_pairs": complete[4]["pairs"],
        "negative_price_classification": negative["classification"],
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
        default=root / "results/involution_paired_support_first_passage",
    )
    parser.add_argument(
        "--protocol",
        type=Path,
        default=root / "docs/INVOLUTION_PAIRED_SUPPORT_FIRST_PASSAGE_PROTOCOL.md",
    )
    args = parser.parse_args()
    print(json.dumps(run(args.output_dir, args.protocol), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
