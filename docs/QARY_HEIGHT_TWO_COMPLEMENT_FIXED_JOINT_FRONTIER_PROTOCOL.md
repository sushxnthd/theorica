# Frozen protocol: height-two central-support frontier

Date frozen: 2026-11-29 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Question

For a reusable height-two class at even arity `q=2m`, the current kernel has
separate exact laws for central multiplicity and distinct child-type support.
Does their joint law yield a sharp two-resource feasibility boundary and a
direct sampler under simultaneous central-mass and support constraints?

## Prospectively frozen theorem

Represent the class by the weak composition

`y_0+...+y_m=m`.

Let `T=y_m`, let `R` be the number of positive coordinates among
`y_0,...,y_(m-1)`, let central multiplicity be `C=2T`, and let instantiated
child-type support be `D=2R+1[T>0]`.

For `0<=t<m` and `1<=r<=m-t`, the predicted joint cell size is

`J_m(t,r)=C(m,r) C(m-t-1,r-1)`.

The terminal cell `(t,r)=(m,0)` has size one; every other cell is empty.
Consequently, when `C>0`, the exact Pareto boundary is

`C+D <= q+1`,

and all lattice points with odd `D` satisfying that bound occur. At `C=0`,
the feasible supports are the positive even values through `q`. The total
number of classes on the equality frontier `C+D=q+1` is predicted to be
`2^m-1`.

Conditioned on `T=t<m`, put `n=m-t` and

`p=n/(n+m-1)`,

`p_2=n(n-1)/((n+m-1)(n+m-2))`,

with `p_2=0` when `n=1`. Then

`E[R|T=t]=m p`

and

`Var(R|T=t)=m p(1-p)+m(m-1)(p_2-p^2)`.

Therefore `E[D|T=t]=2mp+1[t>0]` and
`Var(D|T=t)=4 Var(R|T=t)`. At `t=m`, `D=1` deterministically.

## Executable consequence

Within a nonterminal `(t,r)` cell, choose the active noncentral support in
`C(m,r)` ways and a positive composition of `m-t` into `r` parts in
`C(m-t-1,r-1)` ways. Their Cartesian rank is gap-free. Concatenating only
cells satisfying simultaneous constraints such as `C>=L` and `D<=B` gives a
direct uniform rank/unrank and sampler without constructing or rejecting an
infeasible class.

## Sealed unseen families

The implementation must not change these predictions after opening the
outputs.

| `q` | total classes | nonempty joint cells | equality-frontier classes | `M(L=4,B=5)` | `M(8,9)` | `M(12,13)` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 28 | 40,116,600 | 106 | 16,383 | 6,175 | 258,126 | 289,311 |
| 30 | 155,117,520 | 121 | 32,767 | 8,386 | 531,466 | 1,012,924 |
| 32 | 601,080,390 | 137 | 65,535 | 11,145 | 1,032,213 | 3,237,377 |

Here `M(L,B)` counts classes satisfying `C>=L` and `D<=B`.

## Independent checks

1. The primary implementation must build the closed-form joint table and a
   gap-free cell and constrained-catalogue rank/unrank.
2. A zero-production-import audit must obtain the same table by dynamic
   programming over coordinates and mass, not by calling the closed form.
3. Both implementations must match every joint cell, both previously proved
   marginals, the total `C(2m,m)`, frontier size, conditional moments, and all
   sealed dual-budget counts at `q=28,30,32`.
4. Every feasible cell must round-trip its first, middle, and final rank.
5. Deterministically selected ranks from every sealed dual-budget catalogue
   must round-trip through the concatenated index.
6. Small arities through at least `q=12` must be exhaustively checked against
   direct weak-composition enumeration.

Any mismatch is a falsification and must be retained. The protocol cannot be
weakened after results are opened.

## Claim boundary

Positive-composition counts, occupancy indicators, and stars-and-bars ranking
are classical. The bounded research claim is their exact bivariate integration
with the proved complete-tree query-policy quotient, yielding a sharp
central-multiplicity/support resource frontier and executable dual-budget
policy synthesis. This protocol is height-two only and makes no empirical
runtime or higher-height claim.
