# Frozen protocol: exact conditional-support distribution law

Date frozen: 2026-11-30 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent result: `8ab13c41135566a72760c03cc91e8129a4b8074e`

## Question

The preceding result finds the largest conditional support stratum in constant
time.  Is the entire conditional law a named finite distribution with exact
moments and a direct sampler, so that randomized planning and uncertainty can
be computed without enumerating the catalogue?

## Prospectively frozen theorem

Let `q=2m`, condition a reusable height-two complement-fixed class on central
mass `T=t<m`, put `n=m-t`, and let `R` be its positive noncentral support.
With `N=m+n-1`, the proved joint count and Vandermonde normalizer imply

`P(R=r | T=t) = C(m,r) C(n-1,n-r) / C(N,n)`.

Therefore

`R | T=t ~ Hypergeometric(N=m+n-1, K=m, draws=n)`.

In particular,

`E[R | T=t] = mn/(m+n-1)`

and

`Var(R | T=t) = mn(m-1)(n-1) / ((m+n-1)^2 (m+n-2))`.

For `t=m`, `R=0` deterministically.  For `n=1`, `R=1`
deterministically.  The law gives an exact randomized prior over support
strata and can be sampled by drawing `n` items without replacement from a
population of `m` marked and `n-1` unmarked items.

## Sealed unseen rows

| `q` | `t` | predicted mean | predicted variance | conditional total |
|---:|---:|---:|---:|---:|
| 42 | 0 | `441/41` | `4410/1681` | 269,128,937,220 |
| 42 | 10 | `231/31` | `1540/961` | 84,672,315 |
| 42 | 20 | `1` | `0` | 21 |
| 46 | 5 | `207/20` | `12903/5200` | 113,380,261,800 |
| 46 | 17 | `69/14` | `1265/1764` | 376,740 |
| 50 | 8 | `425/41` | `4080/1681` | 151,584,480,450 |
| 50 | 24 | `1` | `0` | 25 |

## Independent checks

1. The primary checker must compare every probability numerator against the
   hypergeometric mass and verify exact rational first and second moments.
2. A zero-production-import audit must build the support/mass table by
   coordinate dynamic programming, then recover the same normalizer, mean,
   variance, and full-row digest without calling the primary implementation.
3. Direct weak-composition enumeration must match every row for all even
   `q<=14`.
4. The theorem must be checked for every conditional row through `q=50`,
   including terminal and one-unit-mass boundaries.
5. Primary and audit artifacts must reproduce byte-for-byte.

Any mismatch is a falsification and must be retained.  The protocol cannot be
weakened after outcomes are opened.

## Claim boundary

Hypergeometric distributions and their moments are classical.  The bounded
contribution is the exact identification inside the already proved
height-two complement-fixed query-policy quotient, yielding an executable
randomized support prior and uncertainty calculation.  No higher-height or
external-loss optimality claim is made.
