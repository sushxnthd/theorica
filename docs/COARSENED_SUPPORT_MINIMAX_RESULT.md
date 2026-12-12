# Exact minimax law under coarsened support observation

Date: 2026-12-12 UTC

Status: **PASS for the frozen one-query theorem; independent audit PASS;
multi-step separation and external novelty remain open.**

## Result

At depth `n`, suppose the exact paired-support count is hidden inside
`r in [L,U]`.  Continuing for one query has incremental value

```text
g(r) = (P-r)/(P+n) - eta,
```

while stopping has value zero.  Define

```text
p_max = (P-L)/(P+n),
p_min = (P-U)/(P+n).
```

The exact minimax probability `q*` of continuing, relative to an oracle that
sees `r`, is

```text
q*=1                                  if eta <= p_min,
q*=0                                  if eta >= p_max,
q*=(p_max-eta)/(p_max-p_min)          if p_min < eta < p_max.
```

The corresponding worst-case regret is zero in the first two regimes and

```text
R*=(p_max-eta)(eta-p_min)/(p_max-p_min)
```

in the strict straddle.  No deterministic observation-only policy is
oracle-optimal throughout a strict straddle.  Since discovery probability is
affine and decreasing in support, only the two interval endpoints can control
worst-case regret.  The randomized formula equalizes their regrets and is
therefore an exact constant-time robust planner, independent of catalogue size
and bin width.

## Evidence

- 37,904 opened support intervals for every `2<=P<=24`, `1<=n<=24`.
- 240,764 exact opened price cases: zero, one, both endpoint thresholds, the
  midpoint, and two asymmetric interior points for every non-singleton bin.
- 97,428 strict randomized cases, 72,956 certain-continue cases, and 70,380
  certain-stop cases in the opened grid.
- 195 sealed cases across eight unseen `(P,n)` families with
  `P in {31,257,65537}` and depths through 40; all passed.
- Every closed value and strict-straddle mixture matched exact enumeration of
  all latent supports and every candidate affine-regret intersection.
- A zero-production-import audit independently reconstructed all 240,764
  opened cases and every regime aggregate.
- Primary result SHA-256:
  `d86d3ea372afb05e131f1ea0125cfd533f1a6f5a55a9482da5c559d0edaf6c28`.
- Independent audit SHA-256:
  `8414d9fc3fdbc119bc6ef19fcbb2c28cfcebf5d3d54188160ed403a1f34c754a`.
- Frozen protocol SHA-256:
  `8208bb7f974e1b7de44a92d34353eba1e41a1e57be2c07398d63a1ec91e1de3b`.

The verifier initially treated the minimax mixture as unique when every latent
gain was exactly zero.  That is false: all mixtures tie at zero regret.  The
checker now fixes the stated endpoint convention, verifies value and action
attainment in tied regimes, and requires mixture uniqueness only in strict
straddles.

## Executable consequence

An algebraic reasoner that can certify only a support interval no longer needs
to guess a representative support or apply a brittle threshold.  It can
return a deterministic exact action when the interval lies on one side of the
price, or the unique minimax mixture and a quantitative residual-risk
certificate when the interval crosses it.  The certificate is computed from
`(P,n,L,U,eta)` with two rational endpoint evaluations.

## Research-quality gates

### Significance

**PASS for a sharp impossibility boundary and executable randomized policy;
practical significance UNKNOWN.**  Exact support is not merely convenient:
when a coarsening bin straddles the price, no deterministic observation-only
action can match the exact-state oracle.  The theorem returns both the optimal
randomization and unavoidable regret.  It is too incremental if this remains
only a one-step two-action calculation and does not generate a multi-step
separation or a real algebraic-observation consequence.

### Competitive position

**UNKNOWN and deliberately bounded.**  The audit falsified novelty of the
underlying missing-mass threshold and treats the occupancy law as classical.
No inspected primary source supplied this exact algebraic-coarsening result,
but absence in a focused search is not a novelty proof.  The next comparison
must target robust partially observed stopping, imprecise-probability control,
and interval MDPs.

### Evidence

**PASS for the frozen one-query scope.**  Exact exhaustive cases, asymmetric
prices, equality controls, singleton/wide bins, unseen large catalogues, and a
zero-import reconstruction passed.  The evidence does not establish a
multi-step policy, stochastic observation errors, empirical prevalence, or
deployment value.

## Next decisive test

Do not expand this one-query grid.  Freeze the smallest two-step coarsened
observation process and ask whether endpoint-only randomization remains
minimax or whether information value creates an interior-state counterexample.
Either outcome is substantive: a transfer theorem yields a robust dynamic
planner; a smallest counterexample sharply limits the one-step law and
identifies the missing belief-state statistic.
