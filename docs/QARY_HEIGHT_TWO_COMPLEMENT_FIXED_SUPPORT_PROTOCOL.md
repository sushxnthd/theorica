# Prospective protocol: exact support law for reusable height-two classes

Date frozen: 2026-11-29 UTC

## Question

For an even arity `q=2m`, how many distinct height-one child types must a
complement-fixed height-two class instantiate?  Can THEORICA decide exactly
how many reusable classes fit a hard child-type budget `B`, and rank, unrank,
or sample those classes without enumerating classes that exceed the budget?

This is a resource question, not another total-count check.  In the existing
weak-composition representation `y_0+...+y_m=m`, let

- `R = #{i<m : y_i>0}` be the number of active complementary child-type
  pairs;
- `Z = 1[y_m>0]` record whether the self-complementary central type is active;
  and
- `D = 2R+Z` be the number of distinct child types instantiated by the class.

## Frozen theorem under test

For `0<=r<=m`, the exact joint counts should be

`N(r,0) = C(m,r) C(m-1,r-1)` and

`N(r,1) = C(m,r) C(m-1,r)`,

with an out-of-range binomial interpreted as zero.  Consequently the support
count is

`N_D(2r)=N(r,0)` and `N_D(2r+1)=N(r,1)`.

The distribution should be symmetric:

`N_D(d)=N_D(2m+1-d)` for `1<=d<=2m`.

For a uniformly chosen reusable class,

`E[D]=(2m+1)/2`

and

`Var(D)=(4m^2-2m-1)/(4(2m-1))`.

Therefore exactly half of the classes satisfy `D<=m`.  For any budget `B`,
the feasible catalogue size should be

`M(2m,B)=sum_{d<=B} N_D(d)`.

A support-cell index `(r,z, support_rank, positive_composition_rank)` should
give a gap-free constructive catalogue within every `(R,Z)` cell.  Prefixing
the cells in increasing `D`, then `Z`, should rank and unrank the complete
budget-feasible catalogue directly.

## Frozen unseen families

The complete support histograms below are fixed before either implementation
is written.  Entries are `D:count`.

- `q=22` (705,432 reusable classes):
  `1:1, 2:11, 3:110, 4:550, 5:2475, 6:7425, 7:19800, 8:39600,
  9:69300, 10:97020, 11:116424, 12:116424, 13:97020, 14:69300,
  15:39600, 16:19800, 17:7425, 18:2475, 19:550, 20:110, 21:11,
  22:1`.
- `q=24` (2,704,156 reusable classes):
  `1:1, 2:12, 3:132, 4:726, 5:3630, 6:12100, 7:36300, 8:81675,
  9:163350, 10:261360, 11:365904, 12:426888, 13:426888,
  14:365904, 15:261360, 16:163350, 17:81675, 18:36300, 19:12100,
  20:3630, 21:726, 22:132, 23:12, 24:1`.
- `q=26` (10,400,600 reusable classes):
  `1:1, 2:13, 3:156, 4:936, 5:5148, 6:18876, 7:62920, 8:157300,
  9:353925, 10:637065, 11:1019304, 12:1359072, 13:1585584,
  14:1585584, 15:1359072, 16:1019304, 17:637065, 18:353925,
  19:157300, 20:62920, 21:18876, 22:5148, 23:936, 24:156,
  25:13, 26:1`.

Frozen budget checks are:

| arity | `M(q,5)` | `M(q,7)` | `M(q,9)` | half-catalogue boundary |
| ---: | ---: | ---: | ---: | ---: |
| 22 | 3,147 | 30,372 | 139,272 | `M(22,11)=352,716` |
| 24 | 4,501 | 52,901 | 297,926 | `M(24,12)=1,352,078` |
| 26 | 6,254 | 88,050 | 599,275 | `M(26,13)=5,200,300` |

## Primary implementation

1. Evaluate the closed-form joint and marginal counts exactly.
2. Implement support-cell rank/unrank by independently ranking the chosen
   active pair indices and a positive composition of `m-z` into `r+z` parts.
3. Concatenate cells into a budget-feasible global rank/unrank map.
4. Reconstruct every unseen-family class, check its exact `D`, round-trip its
   rank, and persist deterministic stream commitments.

## Independent audit

The audit must import no production implementation.  It will enumerate weak
compositions directly from bar positions, compute `R`, `Z`, and `D`, and
rebuild the complete histograms for `q=22,24,26`.  It must independently
reconstruct the budget-feasible streams and match the primary commitments.

## Falsification conditions

Any incorrect frozen histogram or budget count; asymmetry; moment mismatch;
missing, repeated, or non-round-tripping rank; support-cell overlap; a class
whose realized support differs from its cell; or any primary/audit commitment
disagreement kills the theorem or implementation.

## Scope and novelty boundary

Stars-and-bars, subset ranking, positive-composition counts, and indicator
moments are classical and are not claimed as standalone novelty.  The bounded
claim is the sharp child-type resource law and direct budget-feasible policy
catalogue inside the existing complete-tree query-policy quotient.  The result
is height-two only and does not establish empirical performance or a minimax
value.
