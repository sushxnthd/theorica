# Exact hypergeometric conditional-support law

Date: 2026-11-30 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol: `691743a0507fd2c373f979c5f90f9e0839286db2`

## Theorem and executable consequence

For `q=2m`, condition a reusable height-two class on central mass `T=t<m`,
put `n=m-t`, and let `R` be positive noncentral support. The complete law is

`R | T=t ~ Hypergeometric(N=m+n-1, K=m, draws=n)`.

Thus `P(R=r|T=t)=C(m,r)C(n-1,n-r)/C(m+n-1,n)`,
`E[R|T=t]=mn/(m+n-1)`, and
`Var(R|T=t)=mn(m-1)(n-1)/((m+n-1)^2(m+n-2))`.

The theorem upgrades the prior constant-time mode rule to the entire
distribution. A randomized planner can sample the exact support prior by
drawing `n` objects without replacement from `m` marked and `n-1` unmarked
objects; exact uncertainty needs only rational arithmetic.

## Prospective holdouts

All seven sealed unseen rows passed exactly.

| `q` | `t` | exact mean | exact variance | conditional total |
|---:|---:|---:|---:|---:|
| 42 | 0 | `441/41` | `4410/1681` | 269,128,937,220 |
| 46 | 5 | `207/20` | `12903/5200` | 113,380,261,800 |
| 50 | 8 | `425/41` | `4080/1681` | 151,584,480,450 |
| 50 | 24 | `1` | `0` | 25 |

## Independent verification

- The primary checker verified all 350 conditional rows through `q=50`.
- A zero-production-import coordinate dynamic program independently recovered
  every sealed row, normalizer, mean, variance, and row digest.
- Direct weak-composition enumeration matched every row through `q=14`.
- Three targeted tests, targeted Ruff, and all 363 repository tests passed.

Primary artifact SHA-256:
`4ca23b5a0b23ccf40885b22520b5cfb7a074d57bcee83e32adb80f60c8c639e0`.

Independent audit SHA-256:
`7d1e417fce322d8751f7c6b5c4cecb2f4e9f77ccae8defbef4d469ac60fb97f9`.

## Claim boundary

The hypergeometric law and its moments are classical. The bounded
contribution is its exact identification inside the proved height-two
complement-fixed policy quotient and the resulting executable randomized
support prior, with prospective unseen-family and independent-DP validation.
No higher-height law or external-loss optimality is claimed.
