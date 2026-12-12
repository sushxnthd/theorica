# Frozen protocol: three-query coarsened-support endpoint transfer

Date: 2026-12-12 UTC

Status: frozen before implementing either linear program or opening any search
outcome.

## Decisive question

The exact one-query endpoint theorem and the bounded two-query experiment both
say that the two latent-support endpoints determine minimax regret.  Does this
remain true with a third query, when two observed novel/repeat outcomes can
change both the posterior ambiguity and the value of the final contingent
query?

This is the smallest untested horizon.  A strict endpoint/full optimum gap is
a constructive impossibility boundary: interval endpoints cease to be a
sufficient robust statistic.  Equality throughout the frozen experiment is
only bounded evidence and is not a theorem.

## Frozen process and exact-state oracle

There are `P` possible types.  Before querying, the adversary chooses an
integer latent support `r in [L,U]`.  At state `(r,n)`, the next query costs
`eta` and is novel with probability

```text
p(r,n) = (P-r)/(P+n).
```

A novel outcome moves to `(r+1,n+1)`; a repeat moves to `(r,n+1)`.  The
observer sees only the novel/repeat outcome, not the initial support.  Each
novel query earns one unit and the observer may stop at every history.  At
most three queries are allowed.

The oracle knows the exact state.  Its rational Bellman recursion is

```text
W_0(r,n) = 0,
W_h(r,n) = max(0,
                 p(r,n)-eta
                 + p(r,n) W_(h-1)(r+1,n+1)
                 + (1-p(r,n)) W_(h-1)(r,n+1)),
V_r = W_3(r,n).
```

## Coarsened randomized policy

Use path-flow variables

```text
x0,
xN, xR,
xNN, xNR, xRN, xRR.
```

`x_h` is the joint probability, over the policy's internal randomization, of
querying along every prefix through history `h`.  The exact behavioral-policy
polytope is

```text
0 <= x0 <= 1,
0 <= xN,xR <= x0,
0 <= xNN,xNR <= xN,
0 <= xRN,xRR <= xR.
```

For a history `h` of length at most two, let `N(h)` be its number of novel
symbols.  Let `Pr_r(h)` be the exact probability of that history when queries
are always continued, obtained by multiplying the corresponding transition
probabilities from initial state `(r,n)`.  The coarsened policy value is the
linear form

```text
C_r(x) = sum_{h in {empty,N,R,NN,NR,RN,RR}}
             x_h Pr_r(h) [p(r+N(h),n+|h|)-eta].
```

The full robust program minimizes `t` subject to the path-flow inequalities
and

```text
V_r - C_r(x) <= t  for every integer r in [L,U].
```

The endpoint relaxation keeps only the constraints for `r=L,U`.

## Frozen claim, falsifier, and ordering

**Transfer claim:** the endpoint relaxation and full robust program always
have the same optimum regret.

**Falsifier:** an exact rational instance with

```text
optimum(full interval) > optimum(endpoints).
```

Preserve the first falsifier in lexicographic order
`(P,n,U-L,L,eta)`.  Report the endpoint policy, a full optimal policy, every
latent-state regret, the first interior controlling state, exact primal and
dual certificates for both optima, and the strict rational gap.  Do not retune
the grid after seeing a candidate.

## Frozen opened grid

1. Use `2 <= P <= 10` and `0 <= n <= 8`.
2. Reachable initial supports are `{0}` when `n=0` and
   `{1,...,min(P,n)}` otherwise.  Test every contiguous interval with
   `U-L >= 2`.
3. For each `(P,n,L,U)`, form the exact price set from every discovery
   probability reachable at history lengths zero, one, or two from any
   `r in [L,U]`, together with `0`, `1`, and the midpoint of each adjacent
   pair of distinct sorted thresholds.
4. Process cases in the frozen lexicographic order above.  Numerical linear
   programming may nominate an active set but is never evidence.
5. Certify every reported optimum with exact rational primal feasibility,
   exact rational dual feasibility, and equal objectives.  If no falsifier is
   found, retain aggregate counts and the maximum exact interior slack; do
   not promote bounded survival to a universal claim.

## Sealed holdouts and independent check

The holdout families are `(P,n)=(11,9),(13,7),(17,11),(31,16)`.  They remain
sealed unless the opened grid contains no falsifier.  For each holdout, use
all reachable intervals of widths 2, 3, and the full reachable range, with
the same frozen price construction.

A zero-production-import checker must independently:

- reconstruct transition probabilities, Bellman values, and path-flow
  coefficients;
- verify both primal/dual certificates for a witness or every sealed case;
- reproduce the strict gap and lexicographic minimality through the preceding
  opened prefix if a witness exists; and
- reject any infeasible flow, negative certified regret, inexact comparison,
  or mismatched active constraint.

## Claim boundary and stopping rule

The model assumes exact novel/repeat observations, trustworthy integer
support bounds, a three-query horizon, unit novelty reward, linear query cost,
and the reinforced occupancy transition above.  It does not establish a
general POMDP result, noisy-observation robustness, Bayesian calibration, or
external practical prevalence.

If the opened grid and sealed holdouts both transfer exactly, the next action
is an analytic proof attempt using the certified dual structure, not a larger
grid.  If this run and the following substantive run yield neither a strict
falsifier nor a proof lemma, kill or reformulate endpoint transfer rather than
expanding computation.
