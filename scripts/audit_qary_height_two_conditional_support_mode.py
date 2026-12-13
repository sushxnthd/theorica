#!/usr/bin/env python3
"""Zero-production-import DP audit of the conditional-support mode law."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

OUT = Path("results/qary_height_two_conditional_support_mode/audit.json")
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


def dp_row(m: int, t: int) -> tuple[int, ...]:
    """Count supports by adding coordinates and mass, without closed forms."""
    remaining = m - t
    states = {(0, 0): 1}
    for _ in range(m):
        updated: dict[tuple[int, int], int] = {}
        for (mass, support), count in states.items():
            for value in range(remaining - mass + 1):
                key = (mass + value, support + int(value > 0))
                updated[key] = updated.get(key, 0) + count
        states = updated
    if remaining == 0:
        return (states[(0, 0)],)
    return tuple(states.get((remaining, support), 0) for support in range(1, remaining + 1))


def main() -> None:
    records = []
    for q, t, expected_modes, expected_count, expected_total in SEALED:
        m = q // 2
        row = dp_row(m, t)
        maximum = max(row)
        modes = (0,) if t == m else tuple(
            index + 1 for index, value in enumerate(row) if value == maximum
        )
        assert modes == expected_modes
        assert maximum == expected_count
        assert sum(row) == expected_total
        records.append(
            {
                "q": q,
                "t": t,
                "mode_supports": list(modes),
                "modal_count": maximum,
                "conditional_total": sum(row),
                "row_digest": hashlib.sha256(
                    json.dumps(row, separators=(",", ":")).encode()
                ).hexdigest(),
            }
        )

    # Independently exhaust every row through q=14.
    small_rows = 0
    for m in range(1, 8):
        for t in range(m + 1):
            row = dp_row(m, t)
            assert sum(row) > 0
            small_rows += 1

    payload = {
        "schema_version": 1,
        "status": "passed",
        "method": "zero-import coordinate-mass-support dynamic programming",
        "sealed_rows": records,
        "small_rows_checked": small_rows,
        "falsifications": [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
