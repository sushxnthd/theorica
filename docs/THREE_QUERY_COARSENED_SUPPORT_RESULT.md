# Three-query endpoint transfer fails exactly

Date: 2026-12-12 UTC

Protocol: `docs/THREE_QUERY_COARSENED_SUPPORT_PROTOCOL.md`

Status: exact counterexample with independent rational audit.  The sealed
holdouts were not opened because the opened grid already falsified transfer.

## Central result

Endpoint-only robust planning is not sound at a three-query horizon.  The
lexicographically first failure in the frozen opened grid is

```text
(P,n,L,U,eta) = (7,6,1,6,1/13).
```

The endpoint relaxation has exact minimax regret

```text
R_end = 147/5200,
```

whereas the full six-state problem has exact minimax regret

```text
R_full = 4872/172315.
```

Therefore

```text
R_full - R_end = 63/13785200 > 0.
```

The interior support `r=2` is active in the full optimum together with
`r=1,6`.  Thus the interval endpoints are not a sufficient robust statistic
once two observations can inform a third contingent query.

## Executable policy consequence

Path-flow coordinates are ordered as
`(x0,xN,xR,xNN,xNR,xRN,xRR)`.  One endpoint-optimal policy is

```text
(1,1,1,1,1,1,229/320).
```

It equalizes endpoint regrets at `147/5200`, but its `r=2` regret is `3/104`,
strictly above the endpoint value.  A full minimax policy is

```text
(1,1,1,1,1,25691/26510,7783/10604).
```

Its worst-case regret is exactly `4872/172315`, attained at `r=1,2,6`.
The planner must therefore retain at least the controlling interior state for
this instance; blindly compiling `[L,U]` to its endpoints returns an
over-optimistic certificate.

## Exact evidence

- The opened search processed 110 intervals and 2,652 price cases in the
  preregistered lexicographic order.
- Every one of the preceding 2,651 cases had an exact endpoint-optimal policy
  feasible for all interior constraints.
- The preceding-certificate stream SHA-256 is
  `0ee754855d81761b26dd8904ae020da2344f2a0538cad81c018dcfb93694f348`.
- Both endpoint and full optima have exact rational primal and dual
  certificates with equal objectives.
- The independent checker imports no production module, regenerates all 26
  deterministic depth-three policies and every preceding case, verifies both
  primal/dual certificates, and reproduces the strict gap.
- Primary JSON SHA-256:
  `4a1e00eba52c85e59d0be6be6c046dacbd9bea8f396736f11700510c1fe4c359`.
- Independent audit JSON SHA-256:
  `55d1668c8012b6b40d2654f04477f4f03a0fcf86fd19bc45efc1fb2efd54a1b3`.

Floating optimization is used only to nominate an active set.  All reported
values, policies, inequalities, stationarity equations, dual multipliers,
lexicographic ordering, and the strict comparison are checked over exact
fractions.

## Significance and limitations

This result supplies a sharp theorem-level impossibility boundary for the
current kernel: the completed endpoint mechanism transfers through the
bounded two-query experiment but fails at horizon three.  It changes the
executable planner by requiring fail-closed interior-state validation and
provides the smallest witness in the frozen search order.

It is not a general POMDP impossibility theorem and does not prove that three
states always suffice.  Minimality is relative to the frozen grid and price
construction, not every rational parameterization.  The model assumes exact
novel/repeat observations, trustworthy integer support bounds, unit novelty
reward, linear query cost, and the stated reinforced-occupancy transition.
External practical prevalence and field-level novelty remain unknown.

## Next decisive test

Do not enlarge the completed grid.  Derive the exact chamber inequalities
that make `r=2` active, turn them into a predictive active-support rule, and
test that rule on prospectively selected unseen `(P,n,L,U)` families.  If no
compact rule or unseen prediction closes in the next substantive run,
reformulate the kernel around certified constraint generation rather than an
endpoint law.
