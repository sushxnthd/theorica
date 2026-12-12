# Frozen protocol: exact support-reward versus noncentral-cost policy

Date frozen: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Decision problem

For a reusable height-two class at `q=2m`, choose noncentral mass
`n in {0,...,m}` before sampling the conditional class.  Each instantiated
noncentral child type yields reward `v>0`, while each unit of noncentral mass
costs `c>=0`.  With `R_n` denoting support under the proved conditional law,
maximize

`U(n) = v*E[R_n] - c*n`.

Equivalently set the dimensionless price `eta=c/v` and maximize
`E[R_n]-eta*n`.  Central mass is then `T=m-n`.

## Prospectively frozen theorem

For `m>=2`, the predicted mean and one-step marginal reward are

`E[R_n] = m*n/(m+n-1)`

and

`E[R_(n+1)]-E[R_n] = m(m-1)/((m+n)(m+n-1))`.

The marginal is strictly decreasing in `n`, so the utility sequence is
discretely concave.  Write `eta=p/q` in lowest terms with `p>=0`, `q>0`.
For `p>0`, define `y` as the largest integer in `[m,2m-1]` satisfying

`p*y*(y-1) <= q*m*(m-1)`.

If no such `y` exists, the unique optimum is `n=0`.  If `p=0`, the unique
optimum is `n=m`.  Otherwise:

- if equality holds at `y`, the exact optimal set is
  `{y-m, y-m+1}`;
- if the inequality is strict at `y`, the unique optimum is `n=y-m+1`.

The corresponding optimal central masses are `{m-n:n optimal}`.  The policy
is computable with an exact integer square-root boundary or logarithmic exact
search; no conditional-class enumeration or floating-point optimization is
required.

## Proof route fixed before unseen evaluation

1. Start from the already proved hypergeometric mean
   `E[R_n]=m*n/(m+n-1)`, with `E[R_0]=0`.
2. Subtract adjacent means to obtain the marginal formula.
3. Prove strict decrease from the increasing denominator.
4. Compare each marginal with `eta=p/q` using only the integer predicate
   `q*m(m-1) >= p*(m+n)(m+n-1)`.
5. Discrete concavity implies that all positive marginal increments must be
   taken, all negative increments rejected, and an exact zero increment gives
   the only possible adjacent tie.
6. Independently expand every conditional support row and directly maximize
   exact expected utility as a falsification baseline.

## Prospectively sealed unseen families

The following cases are frozen before computing any optimal budget or utility:

| case | `q` | price `eta=c/v` | regime intentionally tested |
|---|---:|---:|---|
| A | 82 | `1/4` | near-boundary full budget |
| B | 86 | `3/2` | zero budget |
| C | 90 | `2/5` | strict interior optimum |
| D | 94 | `1081/1770` | exact adjacent tie |

For case D, the price was constructed from the frozen marginal at `m=47` and
`n=13`; the predicted optimal set is therefore `{13,14}`.  This prediction is
part of the protocol, not a post-hoc fit.  The other three outputs remain
unopened until after the protocol is durable.

## Independent verification

- Primary checker: closed mean, adjacent marginal, exact integer boundary,
  and optimal-policy certificate.
- Independent audit: enumerate weak compositions or dynamic-program their
  support totals without importing the production checker, then maximize every
  exact utility row directly.
- Exhaustively compare the policy against direct rational maximization for a
  grid of arities and price ratios, including every transition price and
  values just above and below it.
- Verify zero-cost, over-unit-cost, full-budget, interior, and exact-tie
  boundaries separately.

## Falsification and scope

Any direct utility exceeding the returned policy, any missed co-optimum, any
floating-point dependence, or any sealed-case mismatch falsifies the theorem.
The result applies only to a fixed precommitted budget, a linear reward per
instantiated type, a linear cost per noncentral unit, the uniform conditional
class prior, and the proved height-two quotient.  It is not an adaptive
stopping theorem and makes no higher-height or external-performance claim.
Discrete concavity and thresholding decreasing marginal rewards are classical;
the bounded contribution sought here is the exact algebraic specialization
and executable central-mass policy with frozen cross-arity tests.
