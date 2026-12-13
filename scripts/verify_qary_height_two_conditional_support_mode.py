#!/usr/bin/env python3
"""Verify the constant-time conditional-support mode law."""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

OUT = Path("results/qary_height_two_conditional_support_mode/results.json")
PROTOCOL_COMMIT = "e83bdf54d77c304173d52605b6993ef657d9632c"

SEALED = (
    (34, 0, (9,), 312_869_700, 1_166_803_110),
    (34, 8, (6,), 693_056, 2_042_975),
    (34, 16, (1,), 17, 17),
    (36, 0, (9,), 1_181_952_200, 4_537_567_650),
    (36, 6, (7,), 14_702_688, 51_895_935),
    (36, 12, (5,), 42_840, 100_947),
    (36, 17, (1,), 18, 18),
    (40, 0, (10,), 17_067_389_768, 68_923_264_410),
    (40, 13, (5, 6), 232_560, 657_800),
    (40, 19, (1,), 20, 20),
)


def cell_count(m: int, t: int, r: int) -> int:
    """Number of weak compositions in the exact `(T,R)=(t,r)` cell."""
    if t == m and r == 0:
        return 1
    if not (0 <= t < m and 1 <= r <= m - t):
        return 0
    return math.comb(m, r) * math.comb(m - t - 1, r - 1)


def mode_supports(m: int, t: int) -> tuple[int, ...]:
    """Return all modal supports using only exact integer arithmetic."""
    if not 0 <= t <= m:
        raise ValueError("central mass must lie in [0,m]")
    if t == m:
        return (0,)
    n = m - t
    numerator = m * n
    denominator = m + n + 1
    quotient, remainder = divmod(numerator, denominator)
    return (quotient, quotient + 1) if remainder == 0 else (quotient + 1,)


def conditional_row(m: int, t: int) -> tuple[int, ...]:
    if t == m:
        return (1,)
    return tuple(cell_count(m, t, r) for r in range(1, m - t + 1))


def classify_shape(row: tuple[int, ...], modes: tuple[int, ...], terminal: bool) -> None:
    """Assert strict rise/plateau/fall around exactly the predicted modes."""
    if terminal:
        assert row == (1,) and modes == (0,)
        return
    maximum = max(row)
    observed = tuple(index + 1 for index, value in enumerate(row) if value == maximum)
    assert observed == modes
    for support, (left, right) in enumerate(itertools.pairwise(row), 1):
        if support < modes[0]:
            assert left < right
        elif len(modes) == 2 and support == modes[0]:
            assert left == right
        else:
            assert left > right


def verify_adjacent_ratios(m: int, t: int, row: tuple[int, ...]) -> None:
    n = m - t
    for r in range(1, n):
        left = row[r - 1]
        right = row[r]
        assert right * r * (r + 1) == left * (m - r) * (n - r)


def make_record(q: int, t: int) -> dict[str, object]:
    m = q // 2
    n = m - t
    row = conditional_row(m, t)
    modes = mode_supports(m, t)
    classify_shape(row, modes, t == m)
    if t < m:
        verify_adjacent_ratios(m, t, row)
    total = sum(row)
    expected_total = 1 if t == m else math.comb(2 * m - t - 1, m - 1)
    assert total == expected_total
    return {
        "q": q,
        "m": m,
        "t": t,
        "n": n,
        "mode_supports": list(modes),
        "modal_count": max(row),
        "conditional_total": total,
        "ratio_threshold_numerator": m * n,
        "ratio_threshold_denominator": m + n + 1,
        "row_digest": __import__("hashlib").sha256(
            json.dumps(row, separators=(",", ":")).encode()
        ).hexdigest(),
    }


def main() -> None:
    records = []
    for q, t, expected_modes, expected_count, expected_total in SEALED:
        record = make_record(q, t)
        assert tuple(record["mode_supports"]) == expected_modes
        assert record["modal_count"] == expected_count
        assert record["conditional_total"] == expected_total
        records.append(record)

    # Exercise every row, including the terminal cell, through the largest holdout.
    for m in range(1, 21):
        for t in range(m + 1):
            make_record(2 * m, t)

    payload = {
        "schema_version": 1,
        "status": "passed",
        "protocol_commit": PROTOCOL_COMMIT,
        "theorem": "conditional support rows are log-concave with an exact integer mode law",
        "sealed_rows": records,
        "checked_rows": sum(m + 1 for m in range(1, 21)),
        "largest_q": 40,
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
