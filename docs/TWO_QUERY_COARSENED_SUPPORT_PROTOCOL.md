# Frozen protocol: two-query coarsened-support transfer test

Date: 2026-12-12 UTC

Status: frozen before implementing the exact solver or searching any outcome.

## Decisive question

The one-query theorem is endpoint controlled: for a hidden support
`r in [L,U]`, only `L` and `U` determine the exact minimax mixture.  Does that
endpoint principle remain valid with two queries when the first
novel/repeat outcome carries information about the hidden support?

## Frozen model

At depth `n`, latent support `r` is adversarially chosen from every integer in
`[L,U]`.  A query costs `eta` and discovers a new type with probability

```text
p_r = (P-r)/(P+n).
```

The observer sees whether the first query was novel.  It uses three randomized
decisions: initial continuation probability `q0`, second-query probability
`qN` after novelty, and second-query probability `qR` after repetition.  Put
`x=q0`, `y=q0*qN`, and `z=q0*qR`, so

```text
0 <= y <= x <= 1,
0 <= z <= x <= 1.
```

For latent support `r`, the policy value is the linear form

```text
C_r = x*(p_r-eta)
    + y*p_r*((P-r-1)/(P+n+1)-eta)
    + z*(1-p_r)*((P-r)/(P+n+1)-eta).
```

The exact-state oracle value is

```text
V_r = max(0,
          p_r-eta
          + p_r*max(0,(P-r-1)/(P+n+1)-eta)
          + (1-p_r)*max(0,(P-r)/(P+n+1)-eta)).
```

The robust policy minimizes `max_r (V_r-C_r)` over the linear feasible region.

## Frozen transfer claim and falsifier

**Transfer claim:** solving the minimax linear program using only the endpoint
constraints `r=L,U` always gives the same optimum regret as solving it over
every latent support in `[L,U]`.

The claim is falsified by any exact rational instance for which the full
interval optimum is strictly larger than the endpoint relaxation.  Such an
instance proves that information value creates an interior controlling state
and that `(p_min,p_max)` is no longer a sufficient robust statistic.

If falsified, preserve the lexicographically first witness ordered by
`(P,n,U-L,L,eta)` and independently reconstruct both linear programs without
importing the production solver.  If it survives the opened grid, test sealed
large catalogues and state the strongest proved transfer boundary.

## Frozen search and checks

1. Open `2<=P<=16`, `0<=n<=12`, every reachable interval of width at least
   two, and prices formed by all current/next-step discovery thresholds and
   adjacent chamber midpoints.
2. Solve both linear programs exactly by enumerating feasible rational
   vertices; floating optimization is not evidence.
3. For any witness, verify every latent-state regret, active constraint,
   feasibility inequality, oracle value, and strict endpoint/full optimum gap.
4. A zero-production-import checker must independently enumerate the witness
   vertices and reproduce the lexicographic minimality scan through the
   preceding search prefix.

## Kill and boundary conditions

Any inexact comparison, infeasible reported policy, negative oracle regret,
independent disagreement, or failure of lexicographic minimality kills the
result.  This model has a two-query horizon, exact outcome observation,
trustworthy interval bounds, unit discovery reward, and linear query cost.  It
does not establish a general POMDP theorem, noisy outcome robustness, or
external practical prevalence.
