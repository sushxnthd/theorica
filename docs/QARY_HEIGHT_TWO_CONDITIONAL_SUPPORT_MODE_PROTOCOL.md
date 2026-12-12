# Frozen protocol: conditional support mode law

Date frozen: 2026-11-30 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent result: `f5f825e4c7e75b2c4eebc989e2f523941b612698`

## Question

For an even-arity reusable height-two class, conditioning on exact central
multiplicity leaves a finite catalogue of possible noncentral supports.  Can
the most populated support stratum be found in constant time, without
enumerating the joint table, and can ties be characterized exactly?

## Prospectively frozen theorem

Write `q=2m`.  Under the existing weak-composition bijection, condition on
central mass `T=t<m`, put `n=m-t`, and let `R` be the number of positive
noncentral coordinates.  The already proved joint cell count is

`J_m(t,r)=C(m,r) C(n-1,r-1)`, for `1<=r<=n`.

The adjacent ratio is predicted to be

`J_m(t,r+1)/J_m(t,r)=((m-r)(n-r))/(r(r+1))`.

Therefore every conditional row is log-concave and unimodal.  With

`x=mn/(m+n+1)`,

the exact modal support is:

- the unique value `r=floor(x)+1` when `x` is not an integer;
- the two adjacent values `r=x` and `r=x+1` when `x` is an integer.

Equivalently, the mode transition is determined by the affine comparison

`mn >= (m+n+1)r`.

For the terminal condition `t=m`, the unique cell is `r=0`.

## Executable consequence

Given `(q,t)`, an optimal deterministic first guess for the noncentral
support stratum is obtained with integer arithmetic only.  It requires no
joint-table construction and no scan over `r`.  In the integer case the two
guesses have exactly equal catalogue size; a caller may preserve both or use
a documented deterministic tie-break.

The conditional normalizer must also satisfy the Vandermonde identity

`sum_r J_m(t,r)=C(2m-t-1,m-1)`.

## Sealed unseen families

The implementation must not change these predictions after opening outputs.

| `q` | `t` | predicted modal `r` | modal cell count | conditional total |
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

The `q=40,t=13` row is a sealed exact plateau: `mn=140` and
`m+n+1=28`, so `x=5`.

## Independent checks

1. The primary checker must evaluate the closed form, adjacent ratios, exact
   integer mode rule, modal counts, and conditional normalizers.
2. A zero-production-import audit must recover every sealed row by dynamic
   programming over noncentral coordinates and mass, not by using the closed
   form or importing the primary implementation.
3. Direct weak-composition enumeration must verify every conditional row for
   all even `q<=14`.
4. Every checked row must satisfy strict increase before its modal set,
   equality only on a predicted two-mode plateau, and strict decrease after
   it.
5. The primary and independent audit artifacts must be deterministic and
   byte-stable across reruns.

Any mismatch is a falsification and must be retained.  The protocol cannot be
weakened after results are opened.

## Claim boundary

Binomial log-concavity and ratio tests are classical.  The bounded research
claim is the exact constant-time modal policy for the height-two
complement-fixed query-policy quotient, including the complete tie boundary
and prospective unseen-family validation.  It is not a higher-height law and
does not assert that the modal stratum alone is an optimal policy for any
external loss function.
