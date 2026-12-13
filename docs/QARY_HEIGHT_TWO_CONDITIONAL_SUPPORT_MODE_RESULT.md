# Exact conditional-support mode law

Date: 2026-11-30 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol: `e83bdf54d77c304173d52605b6993ef657d9632c`

## Result

For even arity `q=2m`, condition a reusable height-two class on central mass
`T=t<m`, put `n=m-t`, and let `R` be its number of positive noncentral
coordinates.  The exact joint count

`J_m(t,r)=C(m,r) C(n-1,r-1)`

has adjacent ratio

`J_m(t,r+1)/J_m(t,r)=((m-r)(n-r))/(r(r+1))`.

The comparison with one cancels the quadratic terms:

`J_m(t,r+1) >= J_m(t,r)` exactly when `mn >= (m+n+1)r`.

Thus every conditional row is log-concave and unimodal.  Writing
`x=mn/(m+n+1)`, its modal support is `floor(x)+1` unless `x` is an integer;
in the integer case the two adjacent supports `x,x+1` tie exactly.  At
`t=m`, the sole support is zero.

This is a constant-time executable rule: an optimal deterministic first guess
of the largest conditional support stratum needs one multiplication, one
addition, and integer division, rather than a table construction or scan.

## Prospective holdouts

All ten sealed rows passed exactly.

| `q` | `t` | observed modal `r` | modal count | conditional total |
| ---: | ---: | :--- | ---: | ---: |
| 34 | 0 | `9` | 312,869,700 | 1,166,803,110 |
| 34 | 8 | `6` | 693,056 | 2,042,975 |
| 34 | 16 | `1` | 17 | 17 |
| 36 | 0 | `9` | 1,181,952,200 | 4,537,567,650 |
| 36 | 6 | `7` | 14,702,688 | 51,895,935 |
| 36 | 12 | `5` | 42,840 | 100,947 |
| 36 | 17 | `1` | 18 | 18 |
| 40 | 0 | `10` | 17,067,389,768 | 68,923,264,410 |
| 40 | 13 | `5,6` | 232,560 each | 657,800 |
| 40 | 19 | `1` | 20 | 20 |

The sealed `q=40,t=13` plateau is exact: the two modal cells both contain
232,560 classes.  This is the tie boundary, not numerical coincidence.

## Independent verification

- The primary implementation checked the formula, exact adjacent ratios,
  integer mode rule, strict rise/plateau/fall shape, and Vandermonde
  normalizer for all 230 conditional rows through `q=40`.
- A zero-production-import audit used coordinate-by-coordinate
  mass/support dynamic programming and reproduced every sealed modal set,
  count, total, and full-row digest.
- Direct weak-composition enumeration matched every row through `q=14`.
- The primary and audit artifacts were byte-identical across deterministic
  reruns.
- Six targeted tests passed, the complete local repository suite passed
  360/360, and targeted Ruff reported no findings.

Primary artifact SHA-256:
`b1bde8c68c6de693b52872df8ee6975eaf7aaf1638bac002be99c485e0efab40`.

Independent audit SHA-256:
`66d77dde86c4c5a809b33a604df1618535611525b5f65be56f0dcb9e8fda0c44`.

## Claim boundary

Binomial log-concavity and adjacent-ratio mode tests are classical.  The
bounded contribution is the exact constant-time modal rule and complete tie
boundary inside the already proved height-two complement-fixed query-policy
quotient, together with prospective unseen-family and independent-DP
validation.  The result is height-two only.  It does not make a higher-height
claim or assert that modal support alone optimizes an external loss.
