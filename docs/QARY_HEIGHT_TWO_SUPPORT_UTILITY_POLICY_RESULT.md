# Exact support-reward versus noncentral-cost policy

Date: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol: `cdde47fe72f1ed87a748ddb0cf27b363df7ab42d`

## Theorem

Let `q=2m`, choose noncentral mass `n in {0,...,m}`, earn reward `v>0` per
instantiated noncentral child type, and pay cost `c>=0` per noncentral unit.
With `eta=c/v`, maximize

`E[R_n] - eta*n`.

The exact mean and marginal support gain are

`E[R_n] = m*n/(m+n-1)`

and

`Delta_n = E[R_(n+1)]-E[R_n] = m(m-1)/((m+n)(m+n-1))`.

The marginals strictly decrease, so expected utility is discretely concave.
Write `eta=p/q` in lowest terms.  For `p>0`, let `y` be the largest integer in
`[m,2m-1]` satisfying

`p*y*(y-1) <= q*m*(m-1)`.

Then:

- if there is no such `y`, the unique optimum is `n=0`;
- if `p=0`, the unique optimum is `n=m`;
- if equality holds at `y`, the two exact optima are `n=y-m` and `n=y-m+1`;
- otherwise the unique optimum is `n=y-m+1`.

The optimal central mass is `T=m-n`.  The policy needs only exact integer
comparisons and logarithmic search; it never enumerates conditional classes or
uses floating point.

## Proof

Subtracting adjacent instances of the proved mean gives `Delta_n`.  Its
denominator strictly increases with `n`, so every utility increment
`Delta_n-eta` occurs in a strictly decreasing sequence.  Discrete concavity
therefore forces every positive increment to be taken and every negative
increment to be rejected.  The integer predicate above identifies the last
nonnegative increment.  A strict inequality gives one optimum after taking
that increment; equality makes the budgets immediately before and after it
co-optimal.  No third optimum is possible because the marginals are strictly
decreasing.

## Prospectively sealed unseen families

All four frozen regimes passed exactly.

| `q` | price `eta` | optimal `n` | optimal central mass | exact utility |
|---:|---:|---:|---:|---:|
| 82 | `1/4` | `41` | `0` | `3403/324` |
| 86 | `3/2` | `0` | `43` | `0` |
| 90 | `2/5` | `26` | `19` | `221/35` |
| 94 | `1081/1770` | `13,14` | `34,33` | `4277/1770` |

The preregistered tie at `q=94` was exact: budgets 13 and 14 both attain
`4277/1770`, while budgets 12 and 15 are strictly worse.

## Independent verification

- The primary exact checker matched 1,888 closed row means through `q=120`,
  1,829 adjacent marginals, 1,770 strict-concavity comparisons, and 6,141
  complete price-policy optimizations.
- It exercised 1,829 exact tie boundaries, including every transition price
  on the regression grid.
- A zero-production-import coordinate DP counted weak compositions by mass and
  support.  It independently checked 228 rows, 283 direct policy maxima, 209
  exact ties, and all four sealed families.
- Four targeted tests, targeted Ruff, and the complete 375-test repository
  regression passed.

## Executable consequence

THEORICA can now select the exact central/noncentral allocation from a declared
support reward and resource price.  The returned certificate contains the
optimal budget set, central mass set, exact expected support, and exact utility.
It explicitly returns both policies on a tie boundary rather than hiding an
arbitrary preference.

## Claim boundary

Discrete concavity and thresholding decreasing marginal rewards are classical.
The bounded contribution is the exact height-two algebraic specialization and
its executable central-mass policy with frozen cross-arity validation.  The
result assumes a fixed precommitted budget, linear support reward, linear mass
cost, and the uniform conditional prior.  It is not an adaptive stopping
policy, higher-height theorem, or empirical performance claim.
