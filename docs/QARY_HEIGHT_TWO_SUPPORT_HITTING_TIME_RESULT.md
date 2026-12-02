# Exact support hitting times and the algebraic horizon boundary

Date: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol: `d31b9b0e8d9491d2339ed651c20ccedea12cd33d`

## Theorem

Let `q=2m`, run the proved unit-initialized Polya coupling, let `R_n` be the
number of colours observed after `n` reinforced draws, and define

`tau_r = min { n >= 0 : R_n >= r }`.

For `2<=r<=m` and `n>=r`,

`P(tau_r=n) = r*C(m,r)*C(n-2,r-2) / (n*C(m+n-1,n))`.

Equivalently,

`P(tau_r<=n) = sum_(k=r)^min(m,n) C(m,k)C(n-1,k-1)/C(m+n-1,n)`.

The height-two quotient permits only `0<=n<=m`, with central mass `T=m-n`.
Consequently a support target `r` at confidence `1-alpha` is feasible exactly
when the displayed CDF at `n=m` is at least `1-alpha`.  When feasible, exact
binary search returns the least draw budget and therefore the largest allowed
central mass.

Full support has the sharp boundary

`max_(0<=n<=m) P(R_n=m) = 1/C(2m-1,m)`.

There is only one full-support composition `(1,...,1)` at `n=m`, among
`C(2m-1,m)` weak compositions.  Pathwise monotonicity proves no earlier valid
row can do better.  Thus rejection sampling is exponentially inadequate at
this boundary, while the already proved constructive index remains exact.

If the urn sampler is continued beyond the algebraic horizon, then

`E[tau_r] = 1 + m(m-1)/(m-r) - m` for `1<=r<m`,

but `E[tau_m]=infinity`, despite almost-sure eventual full coverage.  This is
a sampler-tail warning only; `n>m` is not interpreted as a height-two row.

## Proof

The preceding result gives the exact row probability

`P(R_n=k)=C(m,k)C(n-1,k-1)/C(m+n-1,n)`.

First hitting `r` at step `n` requires `R_(n-1)=r-1` and a growth transition.
Multiplying that row probability by `(m-r+1)/(m+n-1)` and simplifying with
`(m-r+1)C(m,r-1)=rC(m,r)` yields the first-passage mass.  Summing the row tail
gives the CDF, and the proved pathwise monotonicity makes its threshold search
exact.

For `k<=m-2`, a beta-integral summation gives

`sum_(n>=1) P(R_n=k) = m(m-1)/((m-k)(m-k-1))`.

Summing over `k<r` telescopes to the finite mean formula.  At `k=m-1` the
summand has harmonic tail coefficient `m(m-1)`, so the full-support mean
diverges.

## Prospectively sealed unseen families

All four frozen targets were infeasible.  This negative result was preserved
without changing targets or thresholds.

| `q` | target `r` | required confidence | best valid success | result |
|---:|---:|---:|---:|---|
| 62 | 31 | `1/2` | `1/232714176627630544` | infeasible |
| 66 | 24 | `9/10` | `335554832057/974281839948214` | infeasible |
| 70 | 30 | `1/2` | `15466424903/9348856484721903786` | infeasible |
| 74 | 28 | `19/20` | `6485348209971775/436532641083906552458` | infeasible |

At `q=74`, even the best valid row reaches support 28 with probability only
about 0.00149%, versus the frozen 95% requirement.  Its full-support success
probability is exactly `1/873065282167813104916`.

## Independent verification

- The primary exact-rational checker verified 860 conditional rows through
  `q=80`, 22,960 CDF/mass identities, 3,280 threshold-planner decisions, 40
  reciprocal full-support boundaries, and 819 finite/infinite mean checks.
- Direct reinforced-sequence enumeration independently checked 20 small first
  passages.
- A zero-production-import audit propagated integer weights over reinforced
  paths, extracted first-hit masses by successive CDF differences, and matched
  all 860 rows, 22,960 first hits, 22,140 monotonicity comparisons, and every
  sealed fraction.
- Four targeted tests, targeted Ruff, and the complete 371-test repository
  regression passed.

## Executable consequence

THEORICA now returns one of two exact certificates for a requested support and
confidence: the least feasible noncentral budget (and largest central mass),
or an impossibility certificate containing the maximum attainable success
probability.  Full-support requests are routed to constructive indexing rather
than exponentially inefficient rejection sampling.

## Claim boundary

Occupancy first-passage identities, beta integrals, Polya urns, and harmonic
tail arguments are classical.  The bounded contribution is their exact
integration with the proved height-two complement-fixed query-policy quotient,
including the finite algebraic horizon, executable feasibility certificate,
and prospectively preserved negative cases.  The result does not extend to
higher height, assert empirical speedups, or constitute external review.
