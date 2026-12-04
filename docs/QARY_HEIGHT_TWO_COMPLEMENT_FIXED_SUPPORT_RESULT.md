# Exact child-type support law for reusable height-two classes

Date: 2026-11-29 UTC  
Frozen protocol: `8817fffdf8b177168a0e71475c26d3d8894be3a9`

## Theorem

Let `q=2m` and represent a complement-fixed height-two class by the weak
composition `y_0+...+y_m=m`. Let `R` count positive noncentral coordinates,
let `Z=1[y_m>0]`, and let `D=2R+Z` be the number of distinct height-one child
types instantiated by the class. Then

`count(R=r,Z=0) = C(m,r) C(m-1,r-1)`

and

`count(R=r,Z=1) = C(m,r) C(m-1,r)`.

Thus `count(D=2r)` and `count(D=2r+1)` are given by the two displayed
formulas. The support distribution is exactly symmetric:

`count(D=d)=count(D=2m+1-d)`.

For a uniform reusable class,

`E[D]=(2m+1)/2`

and

`Var(D)=(4m^2-2m-1)/(4(2m-1))`.

In particular, exactly half of all reusable classes instantiate at most `m`
distinct child types. For every budget `B`, the exact feasible catalogue size
is the prefix sum `M(2m,B)=sum_{d<=B} count(D=d)`.

## Proof

Choose the `r` positive noncentral coordinates in `C(m,r)` ways. When the
central coordinate is zero, the selected `r` values are a positive
composition of `m`, counted by `C(m-1,r-1)`. When the central coordinate is
positive, the `r+1` selected values form a positive composition of `m`,
counted by `C(m-1,r)`. This proves the joint law.

Binomial symmetry sends the even cell at support `2r` to the odd cell at
support `2m+1-2r`, and likewise sends an odd cell to its even reflection.
Hence the complete distribution is symmetric around `(2m+1)/2`, proving the
mean and the exact half-catalogue boundary. For the variance, write `D` as
the weighted sum of the `m` noncentral positivity indicators (weight two) and
the central indicator (weight one). Every indicator has success probability
`1/2`, while two distinct indicators have covariance
`-1/(4(2m-1))`. Summing the weighted variances and covariances gives the
displayed formula.

## Constructive consequence

Inside a fixed `(R,Z)=(r,z)` cell, a class is specified by:

1. a rank among the `C(m,r)` active noncentral supports; and
2. a rank among the `C(m-1,r+z-1)` positive compositions.

Their Cartesian rank is gap-free. Concatenating cells in increasing `D`
gives a direct rank/unrank map for every budget-feasible catalogue. Sampling
a uniform integer in `[0,M(q,B))` therefore samples uniformly from reusable
classes that instantiate at most `B` child types, without constructing or
rejecting an over-budget class.

## Prospectively sealed evidence

Every frozen prediction passed.

| arity | reusable classes | `M(q,5)` | `M(q,7)` | `M(q,9)` | exact half boundary |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 705,432 | 3,147 | 30,372 | 139,272 | `M(22,11)=352,716` |
| 24 | 2,704,156 | 4,501 | 52,901 | 297,926 | `M(24,12)=1,352,078` |
| 26 | 10,400,600 | 6,254 | 88,050 | 599,275 | `M(26,13)=5,200,300` |

The primary implementation reconstructed and rank-round-tripped all
13,810,188 classes. A zero-production-import audit independently enumerated
the same weak compositions from bar positions, rebuilt every histogram, and
matched the full and selected budget-prefix stream commitments.

Deterministic evidence:

- primary result SHA-256:
  `42f373922952b003e3dbe09fd98e5df0172b20f8027d28152d87e940235dd8bf`;
- independent audit SHA-256:
  `2a5f95ab3fb767b6ad80ac703934602133c8263122dfb3bb46c250757322fc1b`;
- full catalogue stream SHA-256 at `q=22`:
  `9324536bcaf2e14ac0f9a0fe28b2833c98eb36f1378ece553e51a28514d1f443`;
- full catalogue stream SHA-256 at `q=24`:
  `517cf280d67f42886d135092fd9d8b6bdb6634a817880ae1f67d51c7563b5371`;
- full catalogue stream SHA-256 at `q=26`:
  `9f3f33db18634e3717aa2c01ac826cd57fbea84ebdbb1b9459764154d5bc90a5`.

## Claim boundary

Positive-composition counts, subset ranking, binomial symmetry, and indicator
moments are classical and are not claimed as standalone novelty. The bounded
contribution is their sharp integration into the complete-tree query-policy
quotient as an exact child-type resource boundary and executable
budget-feasible policy catalogue. The theorem is height-two only. It does not
establish a minimax value, runtime advantage on empirical tasks, or an
analogous law at greater height.
