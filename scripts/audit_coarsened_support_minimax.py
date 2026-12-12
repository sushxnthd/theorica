from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def p(pairs: int, draws: int, support: int) -> Fraction:
    return Fraction(pairs - support, pairs + draws)


def loss(gain: Fraction, mix: Fraction) -> Fraction:
    if gain > 0:
        return gain * (1 - mix)
    if gain < 0:
        return (-gain) * mix
    return Fraction(0)


def independent_solution(
    pairs: int, draws: int, lower: int, upper: int, price: Fraction
) -> tuple[str, Fraction, Fraction]:
    gains = [p(pairs, draws, support) - price for support in range(lower, upper + 1)]
    candidates = {Fraction(0), Fraction(1)}
    affine = []
    for gain in gains:
        affine.append((gain, -gain) if gain >= 0 else (Fraction(0), -gain))
    for i, (a, b) in enumerate(affine):
        for c, d in affine[i + 1 :]:
            if b != d:
                mix = (c - a) / (b - d)
                if 0 <= mix <= 1:
                    candidates.add(mix)
    worst, mix = min((max(loss(gain, q) for gain in gains), q) for q in candidates)
    regime = "CONTINUE" if mix == 1 else "STOP" if mix == 0 else "RANDOMIZE"
    return regime, mix, worst


def price_set(low: Fraction, high: Fraction) -> set[Fraction]:
    values = {Fraction(0), Fraction(1), low, high}
    if low < high:
        values |= {(low + high) / 2, (3 * low + high) / 4, (low + 3 * high) / 4}
    return values


def audit(source: Path) -> dict[str, object]:
    stored = json.loads(source.read_text())
    regimes = {"CONTINUE": 0, "STOP": 0, "RANDOMIZE": 0}
    opened_bins = 0
    opened_cases = 0
    for pairs in range(2, 25):
        for draws in range(1, 25):
            maximum = min(pairs, draws)
            for lower in range(maximum + 1):
                for upper in range(lower, maximum + 1):
                    opened_bins += 1
                    for price in sorted(price_set(p(pairs, draws, upper), p(pairs, draws, lower))):
                        regime, mix, worst = independent_solution(pairs, draws, lower, upper, price)
                        high = p(pairs, draws, lower)
                        low = p(pairs, draws, upper)
                        if price <= low:
                            expected = ("CONTINUE", Fraction(1), Fraction(0))
                        elif price >= high:
                            expected = ("STOP", Fraction(0), Fraction(0))
                        else:
                            mix0 = (high - price) / (high - low)
                            expected = (
                                "RANDOMIZE",
                                mix0,
                                (high - price) * (price - low) / (high - low),
                            )
                        expected_regime, expected_mix, expected_worst = expected
                        if worst != expected_worst:
                            raise ValueError((pairs, draws, lower, upper, price, worst, expected_worst))
                        gains = [p(pairs, draws, support) - price for support in range(lower, upper + 1)]
                        if max(loss(gain, expected_mix) for gain in gains) != worst:
                            raise ValueError("closed mixture does not attain enumerated minimax regret")
                        if expected_regime == "RANDOMIZE" and mix != expected_mix:
                            raise ValueError("strict-straddle mixture is not unique minimax intersection")
                        regimes[expected_regime] += 1
                        opened_cases += 1

    if stored["opened_bins"] != opened_bins or stored["opened_exact_cases"] != opened_cases:
        raise ValueError("stored primary aggregate differs from independent reconstruction")
    if stored["opened_regimes"] != regimes:
        raise ValueError("stored regime counts differ from independent reconstruction")
    return {
        "status": "INDEPENDENT_PASS",
        "opened_bins": opened_bins,
        "opened_exact_cases": opened_cases,
        "regimes": regimes,
        "primary_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "production_imports": 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.source)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
