# Three-query active support moves

Date: 2026-12-12 UTC

Protocol: `docs/THREE_QUERY_ACTIVE_SUPPORT_FAMILY_PROTOCOL.md`

Frozen protocol commit: `8998a72f1da657e83b55c3fb5cf50337845ce5fa`

Status: **the endpoint-transfer threshold prediction passed, but the fixed
interior-support law was prospectively falsified**. Sealed holdouts were not
opened.

## Exact result

The frozen family was

```text
n=P-1, L=1, U=P-1, eta=1/(2P-1).
```

The `P=6` boundary transfers exactly. Every case from `P=7` through `P=12`
has a strict full-versus-endpoint minimax gap, including all five unseen
`P=8,...,12` cases. However, the active interior support is not fixed:

| P | exact full-endpoint gap | active full constraints |
|---:|---:|:---|
| 6 | `0` | `{1,5}` |
| 7 | `63/13785200` | `{1,2,6}` |
| 8 | `679224/29793805175` | `{1,2,7}` |
| 9 | `2402640/80564352197` | `{1,2,8}` |
| 10 | `594297/21871300444` | `{2,3,9}` |
| 11 | `38573485/1752078366003` | `{2,3,10}` |
| 12 | `2808299/152692693250` | `{2,3,11}` |

Thus predictions 2 and 4 passed, prediction 3 failed, and the global
rational-function representation in prediction 5 was not established after
that chamber failure. The preregistered claim that `{1,2,U}` controls every
unseen family member is rejected at `P=10`.

## Exact chamber-transition certificate

At `P=9`, the `{1,2,8}` restricted optimum is globally feasible and leaves
the next interior state `r=3` slack by

```text
74454/101851267 > 0.
```

The competing `{2,3,8}` chamber violates `r=1` by

```text
1390/329137.
```

At `P=10`, the signs reverse. The old `{1,2,9}` chamber violates `r=3` by

```text
15/99617,
```

while the `{2,3,9}` optimum is globally feasible and leaves `r=1` slack by

```text
105894/213825563 > 0.
```

All four values come from exact rational primal/dual certificates. This is a
support-front transition, not numerical optimizer noise.

## Executable consequence

A planner may not compile the interval to its endpoints plus a permanently
chosen interior state. The sound replacement is certified constraint
generation:

1. solve the endpoint relaxation;
2. evaluate every omitted support exactly;
3. add a maximally violated support constraint; and
4. repeat until every omitted regret is at most the certified objective.

The present family shows why step 2 must remain dynamic: the controlling
interior pair moves from `(1,2)` to `(2,3)` between adjacent values of `P`.

## Evidence and independent check

- Seven exact endpoint and full LP pairs have rational primal/dual
  certificates.
- All state regrets and slacks are preserved in the primary JSON.
- A separate checker reconstructs the 26 deterministic depth-three policies,
  endpoint minima, LP rows, dual stationarity, active sets, and transition
  margins with no primary or production import.
- Primary JSON SHA-256:
  `f7ba1d531c103e7fccdf9f914f6f8bae46f23988059c750cbe48aaa0082b50c2`.
- Independent audit JSON SHA-256:
  `c7926708a403f43384436d0ffd30885ff0a5d17a92d80a8938ed12a02406f4d6`.
- Sealed holdouts opened: **false**.

## Significance, competition, and limitations

The theorem-level consequence is negative but operational: horizon three has
both an endpoint-sufficiency threshold and a moving active-support front. This
changes the executable planner from a fixed coarsening rule to a
certificate-generating algorithm. Researchers in exact robust planning and
symmetry-reduced stopping would care because the smallest omitted state is not
uniformly the controlling one even inside a one-parameter algebraic family.

This run does not establish a closed formula for the entire staircase, a
general termination bound better than the finite interval size, practical
prevalence, or field-level novelty. The outstanding competitive gate remains
comparison with robust POMDP/interval-MDP constraint generation and classical
occupancy stopping. The tested range ends at the preregistered `P=12`; no
post-falsification enlargement was performed.

## Next decisive test

Reformulate around certified constraint generation. Derive a symbolic oracle
for the maximally violated omitted support and a bound on the number of added
constraints. Freeze a new unseen family before testing. Do not rescue the
rejected fixed-`r=2` law.

Reproduce:

```bash
python scripts/verify_three_query_active_support_family.py \
  --output results/three_query_active_support_family/primary.json
python scripts/audit_three_query_active_support_family.py \
  --primary results/three_query_active_support_family/primary.json \
  --output results/three_query_active_support_family/audit.json
```
