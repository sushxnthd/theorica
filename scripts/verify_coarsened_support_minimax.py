from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


class VerificationError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def fs(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def parse(value: str) -> Fraction:
    numerator, denominator = value.split("/")
    return Fraction(int(numerator), int(denominator))


def discovery(pairs: int, draws: int, support: int) -> Fraction:
    require(pairs >= 1 and draws >= 0, "invalid catalogue or depth")
    require(0 <= support <= min(pairs, draws), "unreachable support")
    return Fraction(pairs - support, pairs + draws)


def minimax_law(
    pairs: int, draws: int, lower: int, upper: int, eta: Fraction
) -> dict[str, str]:
    require(0 <= lower <= upper <= min(pairs, draws), "invalid support bin")
    p_max = discovery(pairs, draws, lower)
    p_min = discovery(pairs, draws, upper)
    if eta <= p_min:
        regime, q, regret = "CONTINUE", Fraction(1), Fraction(0)
    elif eta >= p_max:
        regime, q, regret = "STOP", Fraction(0), Fraction(0)
    else:
        width = p_max - p_min
        q = (p_max - eta) / width
        regret = (p_max - eta) * (eta - p_min) / width
        regime = "RANDOMIZE"
    return {
        "regime": regime,
        "continue_probability": fs(q),
        "worst_regret": fs(regret),
        "p_min": fs(p_min),
        "p_max": fs(p_max),
    }


def regret(gain: Fraction, q: Fraction) -> Fraction:
    return (1 - q) * gain if gain >= 0 else q * (-gain)


def brute_minimax(
    pairs: int, draws: int, lower: int, upper: int, eta: Fraction
) -> tuple[Fraction, Fraction]:
    gains = [discovery(pairs, draws, support) - eta for support in range(lower, upper + 1)]
    candidates = {Fraction(0), Fraction(1)}
    lines = []
    for gain in gains:
        if gain >= 0:
            lines.append((gain, -gain))
        else:
            lines.append((Fraction(0), -gain))
    for left in range(len(lines)):
        a1, b1 = lines[left]
        for right in range(left + 1, len(lines)):
            a2, b2 = lines[right]
            if b1 == b2:
                continue
            q = (a2 - a1) / (b1 - b2)
            if 0 <= q <= 1:
                candidates.add(q)
    scored = [(max(regret(gain, q) for gain in gains), q) for q in candidates]
    return min(scored)


def prices(p_min: Fraction, p_max: Fraction) -> tuple[Fraction, ...]:
    values = {Fraction(0), Fraction(1), p_min, p_max}
    if p_min < p_max:
        values.add((p_min + p_max) / 2)
        values.add((2 * p_min + p_max) / 3)
        values.add((p_min + 2 * p_max) / 3)
    return tuple(sorted(values))


def verify_case(pairs: int, draws: int, lower: int, upper: int, eta: Fraction) -> str:
    closed = minimax_law(pairs, draws, lower, upper, eta)
    q = parse(closed["continue_probability"])
    claimed = parse(closed["worst_regret"])
    brute_regret, brute_q = brute_minimax(pairs, draws, lower, upper, eta)
    require(claimed == brute_regret, "closed law disagrees with exact minimax regret")
    require(
        max(regret(discovery(pairs, draws, support) - eta, q) for support in range(lower, upper + 1))
        == brute_regret,
        "closed action is not minimax",
    )
    if closed["regime"] == "RANDOMIZE":
        require(q == brute_q, "strict-straddle mixture disagrees with exact minimax")

    endpoint_regrets = (
        regret(discovery(pairs, draws, lower) - eta, q),
        regret(discovery(pairs, draws, upper) - eta, q),
    )
    all_regrets = [
        regret(discovery(pairs, draws, support) - eta, q)
        for support in range(lower, upper + 1)
    ]
    require(max(all_regrets) == max(endpoint_regrets), "interior support controls regret")

    if closed["regime"] == "RANDOMIZE":
        require(endpoint_regrets[0] == endpoint_regrets[1] == claimed, "endpoints not equalized")
        deterministic = min(
            max(regret(discovery(pairs, draws, support) - eta, action) for support in range(lower, upper + 1))
            for action in (Fraction(0), Fraction(1))
        )
        require(claimed <= deterministic, "randomization is worse than deterministic action")
        if endpoint_regrets[0] and endpoint_regrets[1]:
            require(claimed < deterministic, "strict straddle did not improve")
    else:
        require(claimed == 0, "identified regime has nonzero regret")
    return closed["regime"]


def heldout_bins(pairs: int, draws: int) -> tuple[tuple[int, int], ...]:
    maximum = min(pairs, draws)
    candidates = {
        (0, 0),
        (maximum, maximum),
        (0, maximum),
        (max(0, maximum // 2 - 1), min(maximum, maximum // 2 + 1)),
        (max(0, maximum - 3), maximum),
    }
    return tuple(sorted(candidates))


def run() -> dict[str, object]:
    counts = {"CONTINUE": 0, "STOP": 0, "RANDOMIZE": 0}
    opened_cases = 0
    opened_bins = 0
    for pairs in range(2, 25):
        for draws in range(1, 25):
            maximum = min(pairs, draws)
            for lower in range(maximum + 1):
                for upper in range(lower, maximum + 1):
                    opened_bins += 1
                    p_max = discovery(pairs, draws, lower)
                    p_min = discovery(pairs, draws, upper)
                    for eta in prices(p_min, p_max):
                        regime = verify_case(pairs, draws, lower, upper, eta)
                        counts[regime] += 1
                        opened_cases += 1

    opened_regimes = counts.copy()
    heldout_regimes = {"CONTINUE": 0, "STOP": 0, "RANDOMIZE": 0}
    heldout_cases = 0
    heldout_families = []
    for pairs in (31, 257, 65_537):
        for draws in (3, 17, 40):
            if draws > pairs:
                continue
            heldout_families.append([pairs, draws])
            for lower, upper in heldout_bins(pairs, draws):
                p_max = discovery(pairs, draws, lower)
                p_min = discovery(pairs, draws, upper)
                for eta in prices(p_min, p_max):
                    regime = verify_case(pairs, draws, lower, upper, eta)
                    counts[regime] += 1
                    heldout_regimes[regime] += 1
                    heldout_cases += 1

    return {
        "status": "PASS",
        "opened_bins": opened_bins,
        "opened_exact_cases": opened_cases,
        "heldout_families": heldout_families,
        "heldout_exact_cases": heldout_cases,
        "regimes": counts,
        "opened_regimes": opened_regimes,
        "heldout_regimes": heldout_regimes,
        "claim": "exact coarsened-support one-query minimax law",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload)
    digest = hashlib.sha256(payload.encode()).hexdigest()
    print(json.dumps({**result, "sha256": digest}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
