# Exact joint central-multiplicity/support frontier

Date: 2026-11-29 UTC
Frozen protocol: `0a318bd436cd3ac0db1d920d8d1d96b2dc5022fd`

## Theorem

Let `q=2m` and represent a reusable height-two class by the weak composition

`y_0+...+y_m=m`.

Write `T=y_m`, let `R` be the number of positive coordinates among
`y_0,...,y_(m-1)`, let the central multiplicity be `C=2T`, and let the total
child-type support be `D=2R+1[T>0]`. For `0<=t<m` and
`1<=r<=m-t`,

`J_m(t,r)=C(m,r) C(m-t-1,r-1)`.

The terminal cell `(t,r)=(m,0)` has size one and every other cell is empty.
Therefore, for positive central multiplicity, the exact feasible region is

`C+D <= q+1`,

with every odd-support lattice point in the region attained. When `C=0`,
every positive even support through `q` occurs. The equality frontier
`C+D=q+1` contains exactly `2^m-1` classes.

Conditioned on `T=t<m`, put `n=m-t`,

`p=n/(n+m-1)` and
`p2=n(n-1)/((n+m-1)(n+m-2))`,

with `p2=0` when `n=1`. Then

`E[D|T=t]=2mp+1[t>0]`

and

`Var(D|T=t)=4(mp(1-p)+m(m-1)(p2-p^2))`.

At `t=m`, `D=1` deterministically.

## Proof

Fixing `T=t` leaves total noncentral mass `m-t`. Choose the `r` positive
noncentral coordinates in `C(m,r)` ways. Their values are a positive
composition of `m-t` into `r` parts, counted by
`C(m-t-1,r-1)`. This proves the joint formula. Since a positive composition
requires `r<=m-t`, positive central mass gives

`C+D=2t+2r+1<=2m+1=q+1`.

Taking `r=m-t` reaches equality. On that frontier every positive selected
coordinate equals one, so summing over `t=1,...,m` gives
`sum_t C(m,m-t)=2^m-1`.

Conditioned on `T=t`, the remaining weak composition is uniform over `m`
coordinates with total `n=m-t`. A given coordinate is positive with
probability `p`, and a specified pair is jointly positive with probability
`p2`. Summing the occupancy indicators gives the displayed conditional
moments.

## Executable consequence

Inside a joint cell, independently rank:

1. the active noncentral support among `C(m,r)` subsets; and
2. the positive composition among `C(m-t-1,r-1)` values.

Their Cartesian rank is gap-free. Concatenating only cells satisfying
`C>=L` and `D<=B` yields an exact dual-budget catalogue. It supports direct
rank, unrank, and uniform sampling without constructing or rejecting an
infeasible policy class.

## Prospectively sealed evidence

Every frozen prediction passed.

| arity | classes | joint cells | frontier | `M(4,5)` | `M(8,9)` | `M(12,13)` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 28 | 40,116,600 | 106 | 16,383 | 6,175 | 258,126 | 289,311 |
| 30 | 155,117,520 | 121 | 32,767 | 8,386 | 531,466 | 1,012,924 |
| 32 | 601,080,390 | 137 | 65,535 | 11,145 | 1,032,213 | 3,237,377 |

Here `M(L,B)` counts classes with `C>=L` and `D<=B`. The primary verifier
matched every joint cell, both previously proved marginals, the conditional
moments, all cell rank endpoints, and selected dual-budget ranks. A
zero-production-import dynamic program independently reconstructed every cell
and all sealed counts. Direct weak-composition enumeration matched the dynamic
program through `q=12`.

Deterministic evidence:

- primary result SHA-256:
  `62313c82b41a7bd99fd44989a3851dd6e4839e9523cdf9a92b44f26a4f896843`;
- independent audit SHA-256:
  `9621c856b8f574faa7e2f80648d91ce48ab1b85cb8499be526cfec52d07e91aa`.

## Claim boundary

Stars-and-bars, positive-composition counts, occupancy moments, and subset
ranking are classical and are not claimed as standalone novelty. The bounded
contribution is their exact bivariate integration with the proved complete-tree
query-policy quotient: a sharp two-resource feasibility boundary and an
executable dual-budget policy catalogue, prospectively checked on unseen
families by an independent algorithm. The theorem is height-two only and does
not establish an empirical runtime advantage, a higher-height analogue, or a
general minimax-value law.
