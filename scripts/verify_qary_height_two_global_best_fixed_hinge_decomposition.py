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


def parse_fraction(text: str) -> Fraction:
    numerator, denominator = text.split("/")
    return Fraction(int(numerator), int(denominator))


def discovery(m: int, n: int, r: int) -> Fraction:
    return Fraction(m - r, m + n)


def fixed_marginal(m: int, j: int) -> Fraction:
    require(m >= 2 and 1 <= j <= m, "fixed marginal outside scope")
    return Fraction(m * (m - 1), (m + j - 1) * (m + j - 2))


def support_rows(m: int) -> list[dict[int, Fraction]]:
    rows: list[dict[int, Fraction]] = [{0: Fraction(1)}]
    for n in range(1, m):
        denominator = math.comb(m + n - 1, n)
        row = {
            r: Fraction(math.comb(m, r) * math.comb(n - 1, r - 1), denominator)
            for r in range(1, min(m, n) + 1)
        }
        require(sum(row.values()) == 1, "support row not normalized")
        rows.append(row)
    return rows


def fixed_value(m: int, budget: int, eta: Fraction) -> Fraction:
    require(0 <= budget <= m, "fixed budget outside horizon")
    if budget == 0:
        return Fraction(0)
    return Fraction(m * budget, m + budget - 1) - eta * budget


def best_fixed(m: int, eta: Fraction) -> tuple[Fraction, list[int]]:
    values = [fixed_value(m, budget, eta) for budget in range(m + 1)]
    optimum = max(values)
    return optimum, [budget for budget, value in enumerate(values) if value == optimum]


def predicted_budgets(m: int, eta: Fraction) -> list[int]:
    positive = sum(fixed_marginal(m, j) > eta for j in range(1, m + 1))
    tied = [j for j in range(1, m + 1) if fixed_marginal(m, j) == eta]
    require(len(tied) <= 1, "fixed marginal thresholds not strict")
    return [positive, positive + 1] if tied else [positive]


def adaptive_forward(
    m: int, eta: Fraction
) -> tuple[Fraction, int, int]:
    masses = {0: Fraction(1)}
    value = Fraction(0)
    states = 0
    transitions = 0
    for n in range(m):
        following: dict[int, Fraction] = {}
        for r, mass in masses.items():
            if not mass:
                continue
            states += 1
            probability = discovery(m, n, r)
            if probability <= eta:
                continue
            value += mass * (probability - eta)
            following[r + 1] = following.get(r + 1, Fraction()) + mass * probability
            following[r] = following.get(r, Fraction()) + mass * (1 - probability)
            transitions += 2
        masses = following
    return value, states, transitions


def bellman(m: int, eta: Fraction) -> tuple[Fraction, int]:
    following = {r: Fraction(0) for r in range(m + 1)}
    states = 0
    for n in range(m - 1, -1, -1):
        current: dict[int, Fraction] = {}
        for r in range(0 if n == 0 else 1, min(m, n) + 1):
            probability = discovery(m, n, r)
            continuation = (
                probability
                - eta
                + probability * following.get(r + 1, Fraction())
                + (1 - probability) * following.get(r, Fraction())
            )
            current[r] = max(Fraction(0), continuation)
            states += 1
        following = current
    return following[0], states


def adaptive_closed(
    m: int, eta: Fraction, rows: list[dict[int, Fraction]]
) -> Fraction:
    return sum(
        mass * max(Fraction(0), discovery(m, n, r) - eta)
        for n, row in enumerate(rows)
        for r, mass in row.items()
    )


def hinge_gap(
    m: int,
    eta: Fraction,
    budget: int,
    rows: list[dict[int, Fraction]],
) -> Fraction:
    before = sum(
        mass * max(Fraction(0), eta - discovery(m, n, r))
        for n, row in enumerate(rows[:budget])
        for r, mass in row.items()
    )
    after = sum(
        mass * max(Fraction(0), discovery(m, n, r) - eta)
        for n, row in enumerate(rows[budget:], start=budget)
        for r, mass in row.items()
    )
    return before + after


def state_signature(
    m: int, eta: Fraction, rows: list[dict[int, Fraction]]
) -> tuple[int, int, int, str]:
    positive: list[tuple[int, int]] = []
    tied: list[tuple[int, int]] = []
    negative: list[tuple[int, int]] = []
    for n, row in enumerate(rows):
        for r, mass in row.items():
            if not mass:
                continue
            probability = discovery(m, n, r)
            if probability > eta:
                positive.append((n, r))
            elif probability == eta:
                tied.append((n, r))
            else:
                negative.append((n, r))
    payload = json.dumps(
        {"negative": negative, "positive": positive, "tied": tied},
        sort_keys=True,
        separators=(",", ":"),
    ).encode()
    return (
        len(positive),
        len(tied),
        len(negative),
        hashlib.sha256(payload).hexdigest(),
    )


def check_pathwise_monotonicity(m: int, rows: list[dict[int, Fraction]]) -> int:
    checks = 0
    for n, row in enumerate(rows[:-1]):
        for r, mass in row.items():
            if not mass:
                continue
            probability = discovery(m, n, r)
            require(discovery(m, n + 1, r) < probability, "repeat successor")
            require(discovery(m, n + 1, r + 1) < probability, "new successor")
            checks += 2
    return checks


def check_setting(
    m: int, eta: Fraction, rows: list[dict[int, Fraction]] | None = None
) -> tuple[dict[str, object], int, int, int]:
    require(eta >= 0, "price outside nonnegative theorem scope")
    rows = support_rows(m) if rows is None else rows
    forward, forward_states, transitions = adaptive_forward(m, eta)
    backward, bellman_states = bellman(m, eta)
    closed = adaptive_closed(m, eta, rows)
    require(forward == backward == closed, "adaptive value mismatch")
    fixed, budgets = best_fixed(m, eta)
    predicted = predicted_budgets(m, eta)
    require(budgets == predicted, "best fixed budget prediction mismatch")
    gap = forward - fixed
    decompositions = [hinge_gap(m, eta, budget, rows) for budget in budgets]
    require(all(candidate == gap for candidate in decompositions), "hinge mismatch")
    require(len(set(decompositions)) == 1, "tied cutoff decompositions disagree")
    positive, tied, negative, signature = state_signature(m, eta, rows)
    return (
        {
            "m": m,
            "q": 2 * m,
            "eta": fs(eta),
            "adaptive_value": fs(forward),
            "best_fixed_value": fs(fixed),
            "best_fixed_budgets": budgets,
            "gap": fs(gap),
            "hinge_decompositions": [fs(value) for value in decompositions],
            "positive_state_count": positive,
            "tied_state_count": tied,
            "negative_state_count": negative,
            "state_signature_sha256": signature,
        },
        forward_states,
        bellman_states,
        transitions,
    )


def exhaustive_prices(m: int, rows: list[dict[int, Fraction]]) -> tuple[Fraction, ...]:
    boundaries = {Fraction(0), Fraction(1)}
    boundaries.update(
        discovery(m, n, r)
        for n, row in enumerate(rows)
        for r, mass in row.items()
        if mass
    )
    boundaries.update(fixed_marginal(m, j) for j in range(1, m + 1))
    ordered = sorted(boundaries)
    prices = {*ordered, Fraction(3, 2)}
    prices.update((left + right) / 2 for left, right in itertools.pairwise(ordered))
    return tuple(sorted(prices))


def coarse_prices(m: int) -> tuple[Fraction, ...]:
    middle = (m + 1) // 2
    return tuple(
        sorted(
            {
                Fraction(0),
                fixed_marginal(m, m),
                (fixed_marginal(m, m - 1) + fixed_marginal(m, m)) / 2,
                fixed_marginal(m, middle),
                (fixed_marginal(m, middle) + fixed_marginal(m, middle + 1)) / 2,
                fixed_marginal(m, 2),
                Fraction(1),
                Fraction(3, 2),
            }
        )
    )


def sealed_cases() -> tuple[tuple[str, int, Fraction], ...]:
    return (
        ("A", 131, fixed_marginal(131, 7)),
        ("B", 137, (fixed_marginal(137, 23) + fixed_marginal(137, 24)) / 2),
        ("C", 149, discovery(149, 80, 75)),
        ("D", 163, Fraction(1)),
        ("E", 197, Fraction(201, 200)),
        ("F", 2, fixed_marginal(2, 2)),
    )


def prior_recovery(path: Path) -> dict[str, object]:
    with gzip.open(path, "rt") as handle:
        prior = json.load(handle)
    entries = [*prior["grid"], *prior["sealed"]]
    rows_by_m: dict[int, list[dict[int, Fraction]]] = {}
    for old in entries:
        m = int(old["m"])
        eta = parse_fraction(str(old["eta"]))
        rows = rows_by_m.setdefault(m, support_rows(m))
        new, _, _, _ = check_setting(m, eta, rows)
        require(new["adaptive_value"] == old["adaptive_value"], "prior adaptive value")
        require(new["best_fixed_value"] == old["best_fixed_value"], "prior fixed value")
        require(new["best_fixed_budgets"] == old["best_fixed_budgets"], "prior budgets")
        require(new["gap"] == old["gap"], "prior gap")
    return {
        "settings": len(entries),
        "arities": len(rows_by_m),
        "prior_grid_sha256": prior["grid_sha256"],
    }


def negative_price_refusal() -> dict[str, object]:
    try:
        check_setting(23, Fraction(-1, 100))
    except VerificationError as error:
        return {
            "m": 23,
            "eta": "-1/100",
            "classification": "refused-negative-price",
            "message": str(error),
        }
    raise VerificationError("negative price was not refused")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summary-output", type=Path, required=True)
    parser.add_argument("--prior-result", type=Path, required=True)
    args = parser.parse_args()

    grid: list[dict[str, object]] = []
    forward_states = 0
    bellman_states = 0
    transitions = 0
    monotonicity_checks = 0
    exhaustive_settings = 0
    coarse_settings = 0
    for m in range(2, 129):
        rows = support_rows(m)
        monotonicity_checks += check_pathwise_monotonicity(m, rows)
        prices = exhaustive_prices(m, rows) if m <= 48 else coarse_prices(m)
        for eta in prices:
            entry, forward, backward, transition_count = check_setting(m, eta, rows)
            grid.append(entry)
            forward_states += forward
            bellman_states += backward
            transitions += transition_count
        if m <= 48:
            exhaustive_settings += len(prices)
        else:
            coarse_settings += len(prices)

    sealed: list[dict[str, object]] = []
    for case, m, eta in sealed_cases():
        entry, forward, backward, transition_count = check_setting(m, eta)
        sealed.append({"case": case, **entry})
        forward_states += forward
        bellman_states += backward
        transitions += transition_count

    grid_bytes = (json.dumps(grid, sort_keys=True, separators=(",", ":")) + "\n").encode()
    result = {
        "schema": "theorica.qary-height-two-global-best-fixed-hinge-decomposition/1",
        "status": "passed",
        "theorem": {
            "scope": "m>=2 and eta>=0",
            "policy": "continue iff current discovery probability is strictly above eta",
            "fixed_budget": "count j with d(m,j)>eta; add adjacent budget on equality",
            "gap": "negative hinges before an optimal fixed cutoff plus positive hinges after it",
        },
        "checks": {
            "grid_settings": len(grid),
            "exhaustive_chamber_settings": exhaustive_settings,
            "coarse_settings": coarse_settings,
            "sealed_settings": len(sealed),
            "forward_states": forward_states,
            "bellman_states": bellman_states,
            "adaptive_transitions": transitions,
            "pathwise_monotonicity_checks": monotonicity_checks,
        },
        "prior_global_hinge_recovery": prior_recovery(args.prior_result),
        "sealed": sealed,
        "out_of_scope_control": negative_price_refusal(),
        "grid_sha256": hashlib.sha256(grid_bytes).hexdigest(),
        "grid": grid,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    summary = {key: value for key, value in result.items() if key != "grid"}
    args.summary_output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
