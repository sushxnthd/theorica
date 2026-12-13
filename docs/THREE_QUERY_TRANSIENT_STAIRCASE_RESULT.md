# Exact three-query exchange path: frozen transient staircase falsified

Date: 2026-12-13 UTC

Frozen protocol commit: `4559878fa5bdb3e56890bed4aa60b0bce1606365`

Status: **prospective transient-staircase mechanism falsified; final active-support staircase survives**.

## Exact result

The protocol predicted that, after adding `k+1`, deterministic exact
constraint generation would add every state from `3` through `k`, giving
`[k+1,3,4,...,k]` and `k-1` additions.  All six unopened cases reject that
mechanism.

| P | k | frozen sequence | observed sequence | transient states | final active support |
|---:|---:|---|---|---|---|
| 19 | 5 | `[6,3,4,5]` | `[6,4,5]` | `{4}` | `{5,6,18}` |
| 20 | 5 | `[6,3,4,5]` | `[6,4,5]` | `{4}` | `{5,6,19}` |
| 21 | 5 | `[6,3,4,5]` | `[6,4,5]` | `{4}` | `{5,6,20}` |
| 22 | 6 | `[7,3,4,5,6]` | `[7,4,6]` | `{4}` | `{6,7,21}` |
| 23 | 6 | `[7,3,4,5,6]` | `[7,4,6]` | `{4}` | `{6,7,22}` |
| 24 | 6 | `[7,3,4,5,6]` | `[7,4,6]` | `{4}` | `{6,7,23}` |

Every selected state was the unique exact violation maximizer.  Every trace
terminated with no positive omitted-state violation, and every terminal
restricted optimum equalled the independently certified full-support optimum.
Thus the disagreement is not a tie-breaking or numerical artifact.

## Sharp counterexample

At `P=22`, the exchange path is exactly

```text
7 -> 4 -> 6
```

with maximum positive violations

```text
4421/11764800,
545659/7038360830,
10636/534700915.
```

The final active support is `{6,7,21}`.  State `4` is transient and state `5`
is never selected.  This is an exact counterexample to both of the structural
ideas behind the frozen prediction:

1. the post-first-addition path need not visit every intermediate support;
2. the number of additions need not grow as `k-1` even while the final active
   pair moves outward.

The observed addition count is three throughout `P=19..24`, rather than the
frozen four and five.  No universal three-addition theorem is claimed.

## Independent reconstruction

The primary trace records every rational LP certificate and omitted-state
violation.  A checker with no primary or production imports independently
reconstructs the stochastic walk, horizon-three oracle, regret coefficients,
LP constraints, primal feasibility, active basis, nonnegative dual,
stationarity, full violation tables, unique maximizers, terminal feasibility,
active support, and every frozen mismatch.

- primary evidence SHA-256:
  `acfb68836d41b717eda056d61c33fdee5bf63d722ebe18f8983dc449b7e45f97`;
- independent audit SHA-256:
  `e958a00d2352940067e9c3f929e7ba52d2bc126b49006886c7d20e4ee4c19aac`;
- six prospective cases independently verified;
- sealed holdouts remained closed.

## Significance and product consequence

The final active set remains predictable, but it is not a sufficient model of
the exchange path.  A planner or complexity estimator must not assume that
transient constraints form a contiguous staircase or infer iteration count
from the distance to the final active pair.  The safe executable policy
remains monotone constraint retention plus the exact global no-violation
stopping certificate.

The new negative result is sharper than the earlier `P=16` counterexample.
That case showed one transient constraint; `P=22` now proves that the exchange
path can jump non-monotonically to a transient support and then skip an
intermediate state on its way to the final active constraint, with all
maximizers unique.

## Limitations

- This is a bounded exact result for `P=19..24` in the frozen algebraic family,
  not an asymptotic theorem.
- The final active-support staircase has now survived prospective checks
  through `P=24`, but it remains unproved for arbitrary `P`.
- The constant three-addition count on these two blocks is descriptive only.
- Classical finite constraint-generation correctness is not claimed as novel.
- No sealed holdout, deployment, or runtime-scaling claim is involved.

## Next decisive test

Stop extrapolating trace strings.  Derive the exact violation envelope after
the first addition `k+1` and solve symbolically for the second maximizer as a
function of `P`.  A useful next result must be either a proved breakpoint law
with a newly frozen unseen block or an exact counterexample showing that no
simple chamber law controls the pivot.  Preserve monotone retention as the
certified baseline.
