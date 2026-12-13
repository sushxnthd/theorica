# Frozen protocol: exact support hitting times and algebraic horizon boundary

Date frozen: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Question

The preceding theorem couples every conditional noncentral-support row by one
Polya urn.  Can THEORICA turn this coupling into an exact first-passage
planner, and is there a sharp boundary separating achievable support targets
from targets that random conditional sampling cannot reliably realize inside
the algebraically valid horizon?

## Prospectively frozen theorem

Let `q=2m`, start with one ball of each of `m` colours, and let `R_n` be the
number of colours observed after `n` reinforced draws.  Define

`tau_r = min { n >= 0 : R_n >= r }`.

For `2 <= r <= m` and `n >= r`, the predicted first-passage law is

`P(tau_r=n) = r*C(m,r)*C(n-2,r-2) / (n*C(m+n-1,n))`.

The boundary cases are `tau_0=tau_1=0,1`, respectively.  Equivalently,

`P(tau_r<=n) = sum_(k=r)^min(m,n) C(m,k)C(n-1,k-1)/C(m+n-1,n)`.

Only `0<=n<=m` corresponds to a reusable height-two class, through central
mass `T=m-n`.  Therefore, for confidence `1-alpha`, an algebraically valid
support target `r` is feasible exactly when `P(tau_r<=m) >= 1-alpha`; when it
is feasible, the least draw budget is the least `n<=m` satisfying the exact
tail inequality and the largest permitted central mass is `T=m-n`.

For full support, the predicted sharp boundary is

`max_(0<=n<=m) P(R_n=m) = P(R_m=m) = 1/C(2m-1,m)`.

Thus no choice of valid central-mass row makes uniform random conditional
sampling a reliable full-support generator; its best success probability is
exponentially small.  Constructive indexing remains exact and is therefore
not replaceable by rejection sampling at this boundary.

For completeness, if the urn is continued beyond the algebraic horizon, the
predicted mean hitting time is

`E[tau_r] = 1 + m(m-1)/(m-r) - m` for `1<=r<m`,

while `E[tau_m]=infinity` despite `tau_m<infinity` almost surely.  This last
statement is a sampler-tail warning only; it is not claimed to describe a
height-two row for `n>m`.

## Proof route fixed before unseen evaluation

1. Use the already proved conditional row
   `P(R_n=k)=C(m,k)C(n-1,k-1)/C(m+n-1,n)`.
2. Multiply `P(R_(n-1)=r-1)` by the proved growth probability
   `(m-r+1)/(m+n-1)` and simplify to the proposed first-passage mass.
3. Sum the row tail to obtain the CDF and use pathwise monotonicity to prove
   minimal-budget optimality.
4. At `n=m`, full support has the unique positive composition `(1,...,1)`
   among `C(2m-1,m)` weak compositions.  Earlier rows cannot have larger
   support probability by pathwise monotonicity.
5. For the optional infinite urn continuation, sum
   `P(R_n=k)` over `n>=1`.  The fixed-`k` sum is predicted to equal
   `m(m-1)/((m-k)(m-k-1))` for `k<=m-2`, which telescopes.  For `k=m-1`,
   the tail is harmonic, proving the infinite full-support mean.

## Prospectively sealed unseen families

The following inputs are frozen before computing their exact probabilities or
minimal feasible budgets:

| case | `q` | target support `r` | confidence `1-alpha` | required output |
|---|---:|---:|---:|---|
| A | 62 | 31 | `1/2` | feasibility, best success, exact full-support boundary |
| B | 66 | 24 | `9/10` | feasibility, least `n`, largest central mass `T` |
| C | 70 | 30 | `1/2` | feasibility, least `n`, largest central mass `T` |
| D | 74 | 28 | `19/20` | feasibility, least `n`, largest central mass `T` |

No threshold or target may be changed after inspecting these cases.  An
infeasible target is a preserved negative result, not a reason to retune it.

## Independent checks

- Primary implementation: exact rational first-passage mass, row-tail CDF,
  monotone binary search, and regression against the existing support law.
- Independent audit: integer-weight path propagation with no production-code
  import and direct first-hit extraction from the path weights.
- Exhaustive sequence check on small `m,n` and weak-composition enumeration on
  a separate small range.
- Verify normalization, CDF/mass equivalence, minimality of every returned
  budget, the full-support reciprocal, finite partial means, and divergence of
  the full-support mean lower bound.

## Falsification and scope

Any exact mismatch, nonminimal returned budget, feasible/infeasible boundary
mismatch, or failure of the reciprocal full-support law falsifies the claim.
The result is restricted to the proved height-two complement-fixed quotient
and uniform conditional class prior.  Polya urns, occupancy first-passage
laws, beta integrals, and harmonic divergence are classical; the bounded
contribution sought here is their exact executable identification with this
algebraic query-policy horizon and its sharp rejection-sampling boundary.
