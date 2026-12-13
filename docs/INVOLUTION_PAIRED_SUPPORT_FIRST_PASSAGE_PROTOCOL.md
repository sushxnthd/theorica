# Frozen protocol: paired-support first-passage law

Date: 2026-12-11 UTC

Status: frozen before implementing the first-passage verifier or opening any
sealed result.

## Significance question

The arbitrary-height theorem gives the optimal adaptive action at a state
`(n,r)`, but an exact value calculation can still appear to require Bellman
propagation over `Theta(H min(P,H))` occupancy states.  Can pathwise monotonicity
collapse the entire stopped process to a closed first-passage law with at most
two stopping states per draw count, yielding an exact `O(H)` evaluator whose
cost is independent of the algebraic child catalogue size?

## Frozen claim

Let `P>=1`, horizon `H>=0`, and `0<=eta<1`.  Under the uniform weak-composition
process, write

```text
pi_n(r) = C(P,r) C(n-1,r-1) / C(P+n-1,n)     (n>=1),
pi_0(0) = 1,
p(n,r) = (P-r)/(P+n).
```

The optimal rule continues exactly when `p(n,r)>eta`.  For `n>=1`, define the
two incoming unstopped transition masses

```text
A_n(r) = pi_(n-1)(r)   (n-1+r)/(P+n-1),
B_n(r) = pi_(n-1)(r-1) (P-r+1)/(P+n-1),
```

with invalid occupancy cells equal to zero.  The exact first-stop mass is

```text
s_n(r) = 1[p(n,r)<=eta] * (
           1[p(n-1,r)>eta]   A_n(r)
         + 1[p(n-1,r-1)>eta] B_n(r)).
```

This formula is valid because `p(n,r)` decreases along both transitions: any
path reaching a continuing predecessor has necessarily continued at every
earlier state.

Put `b_n=P-eta(P+n)`.  Every nonzero `s_n(r)` must satisfy

```text
b_n <= r < b_n + eta + 1.
```

The half-open interval has length below two, so there are at most two integer
first-stop support values at each `n`.  At `eta=0` there is at most one.  At
`eta>=1`, the process stops at `(0,0)` without a draw.  Negative prices are
outside scope and must be refused.

For finite horizon `H`, all stops at `n<H` are evaluated from those at-most-two
cells.  The terminal survivor mass and terminal expected support are obtained
from the continuing cells of `pi_(H-1)` and one final transition.  Therefore
the exact distributional summaries

```text
Pr(tau=n), E[tau], E[R_tau], E[R_tau-eta*tau]
```

are computable with `O(H)` closed-form occupancy evaluations and `O(H)` memory
or `O(1)` streaming memory, independently of `P`, `F`, and the ambient child
catalogue size.  The value must equal an independent finite Bellman recursion.

## Frozen falsification matrix

1. Exhaust all `1<=P<=24`, `0<=H<=16`, and the rational price grid consisting
   of zero, one, every reachable state boundary, and one rational midpoint on
   each nonempty chamber.
2. Compare the first-passage law against an independent Bellman recursion for
   value, expected draws, and expected discoveries, with a deterministic
   tie convention of stopping at equality.
3. Check mass conservation, nonnegativity, and the two-state support bound for
   every opened case.
4. Open complete-tree cases only after the generic checks: height-two recovery,
   `q=4,6,8` at height three, sealed arity `P=6,400`, and sealed depth
   `P=439,243,762,050,048`.
5. Open unseen synthetic values `P=31,257,65,537` with horizons through 40 and
   all their boundary/chamber prices.
6. A zero-production-import audit must independently reconstruct occupancy
   masses, first passage, Bellman values, complete-tree `(P,F)` recurrence, and
   every aggregate classification.

## Kill conditions

Any mass mismatch, Bellman mismatch, more than two first-stop support values at
one draw count, invalid endpoint behavior, recurrence mismatch, or independent
audit disagreement falsifies the claim.  Preserve the first lexicographic
counterexample.  Do not weaken strict stopping at equality or remove `P=1`,
`H=0`, `eta=0`, or `eta=1` endpoints to obtain a pass.

## Claim boundary

This is an exact theorem only for the uniform weak-composition quotient, exact
support observation, unit reward for a newly observed pair, finite horizon,
and nonnegative linear query price.  It does not establish noisy-observation
robustness, empirical prevalence, external-loss optimality, or novelty of
classical occupancy/first-passage ingredients.  The claimed advance is the
two-state first-passage sparsity and catalogue-independent exact evaluator for
the THEORICA involution quotient.
