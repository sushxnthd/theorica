# Frozen protocol: coarsened-support minimax decision law

Date: 2026-12-12 UTC

Status: frozen before implementing the verifier or opening any held-out family.

## Motivation and novelty correction

Rasmussen and Starr (1979) already proved the general missing-mass stopping
rule for sequential species discovery.  The exact-observation threshold in the
current paired-support kernel is therefore not a new optimal-stopping
principle.  This protocol preserves that negative novelty result and changes
the experiment: it asks for the sharp decision boundary when the sufficient
support count is not identifiable from the observation.

## Frozen model

At a fixed state depth `n`, the exact paired-support state is
`r in {L,...,U}` with

```text
p(r) = (P-r)/(P+n),
g(r) = p(r)-eta.
```

Stopping has incremental payoff zero.  Continuing for one query has
incremental payoff `g(r)`.  The observer sees only the interval `[L,U]`, not
`r`, and may continue with probability `q`.  Regret is measured against an
oracle that sees `r` and chooses `max(0,g(r))`.

Write

```text
p_max = (P-L)/(P+n),
p_min = (P-U)/(P+n).
```

## Frozen claim

The exact minimax action is:

```text
q*=1, R*=0                         if eta <= p_min,
q*=0, R*=0                         if eta >= p_max,
q*=(p_max-eta)/(p_max-p_min)       if p_min < eta < p_max,
R*=(p_max-eta)(eta-p_min)/(p_max-p_min).
```

In the strict straddling case, no deterministic observation-only action is
oracle-optimal for every latent support.  Its least worst-case regret is
`min(p_max-eta, eta-p_min)`, whereas randomization strictly improves this to
`R*` whenever the two endpoint gaps differ and equals half that deterministic
regret only when the gaps are equal.  The formula follows by equalizing the
endpoint regrets

```text
(1-q)(p_max-eta)  and  q(eta-p_min).
```

All interior supports are dominated by an endpoint because `p(r)` is affine
and decreasing.  Thus the robust decision is computable from only `(P,n,L,U,
eta)` in constant time, regardless of catalogue size or bin width.

## Frozen falsification matrix

1. Exhaust every reachable interval for `2<=P<=24`, `1<=n<=24`, and every
   exact endpoint threshold plus every chamber midpoint.
2. Compare the closed law with independent exact enumeration of all latent
   supports and all candidate mixtures formed by endpoints and pairwise regret
   intersections.
3. Verify zero regret outside strict straddling, strict randomized improvement
   over the best deterministic action for every asymmetric strict straddle,
   and exact endpoint equalization inside it.
4. Open only after the exhaustive grid passes: `P in {31,257,65537}` with
   depths `{3,17,40}`, adversarial singleton/wide/near-full bins, and prices at
   endpoints, mediants, and chamber midpoints.
5. A zero-production-import audit must reconstruct all formulas and aggregate
   classifications independently.

## Kill conditions

Any exact regret mismatch, an interior latent support exceeding both endpoint
regrets, a deterministic universally optimal action in a strict straddle, a
failed held-out family, or an independent-audit disagreement falsifies the
claim.  Preserve the first lexicographic counterexample.  Do not drop equality
cases or singleton bins to obtain a pass.

## Claim boundary

This is a sharp one-query robust decision law, not yet a partially observed
multi-step stopping theorem.  It assumes the interval is trustworthy and that
the one-query incremental value is `p-eta`.  It establishes a precise
identifiability boundary and an executable randomized policy; it does not
establish empirical sensor noise, deployed utility, or novelty beyond the
focused sources recorded in the accompanying audit.
