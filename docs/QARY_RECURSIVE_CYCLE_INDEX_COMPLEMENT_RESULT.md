# Recursive cycle index closes the complement-fixed orbit count

## Exact theorem

Let `W(q,h)` be the automorphism group of the complete rooted q-ary tree of
height `h`, acting on its `q^h` leaves.  If

`Z(q,h)=|W(q,h)|^-1 sum_g product_j p_j^c_j(g)`,

then the full leaf-cycle index obeys the standard wreath-product plethysm

`Z(q,0)=p_1` and

`Z(q,h+1)=Z(S_q)[Z(q,h)(p_j),Z(q,h)(p_2j),...,Z(q,h)(p_qj)]`.

For leaf complement `C`, the number of tree-automorphism orbits fixed by
complement is the specialization

`F(q,h)=Z(q,h)(p_j=0 for odd j, p_j=2 for even j)`.

The first recurrence computes the exact cycle distribution without enumerating
the group.  The specialization follows because membership must alternate around
each leaf cycle: an odd cycle is impossible and each even cycle admits two
assignments.

## Prospectively frozen results

Both unopened holdouts passed.

| Family | Group order | Cycle types | All-even automorphisms | Twisted weight | Fixed orbits |
|---|---:|---:|---:|---:|---:|
| binary, height 5 | 2,147,483,648 | 202 | 1,664,474,849 | 816,043,786,240 | **380** |
| quaternary, height 2 | 7,962,624 | 109 | 3,645,729 | 47,775,744 | **6** |

The binary height-five result classifies a labelled power set of size `2^32`
using 202 aggregated cycle types.  The quaternary result crosses arity rather
than merely increasing depth.

## Independent check

A zero-production-import audit never constructs a group cycle.  It enumerates
canonical unordered child-shape multisets, propagates complement recursively,
and counts half-density fixed shapes directly.

| Family | All shapes | Half-density shapes | Fixed shapes |
|---|---:|---:|---:|
| binary, height 4 regression | 231 | 35 | 23 |
| binary, height 5 holdout | 26,796 | 2,682 | **380** |
| quaternary, height 2 holdout | 70 | 8 | **6** |

The independent counts equal the twisted-cycle quotients exactly.  The old
binary height-four result also regressed to twisted weight 753,664 and 23
fixed classes.

Primary artifact SHA-256:
`55425d5f72decac69aef29fea0735920a974ff95f6cee51236a758b5507f418a`.

Independent audit SHA-256:
`0f67bdd3ec3dafe6210d923dc091658831c6e69540b751a0b54008188d3540a4`.

## Executable consequence

Under the already proved explicit-sentinel suffix-trie quotient, a fixed shape
means the corresponding family and its complement lie in the same query-policy
class.  THEORICA can therefore count exactly how many classes admit a
complement transporter before synthesizing any policy, and can reject any
candidate transporter immediately when its leaf permutation contains an odd
cycle.  This is a structural pruning and classification capability, not merely
an orbit-count table.

## Prior-art correction and bounded novelty

The general machinery is classical.  In particular, Dover,
*Computational Enumeration of André Planes* (arXiv:2105.07439), Proposition
3.3, already states the same even-cycle criterion and `2^o(g)` fixed-subset
count for a different complement-extended group action.  Feinsilver and
McSorley (arXiv:1710.00788, Proposition 2.3 and Theorem 2.4) give general
cycle-index subset-orbit formulas.  Rooted-tree wreath recursions are also
standard.

No novelty is claimed for Burnside, the parity lemma, or wreath products.  The
bounded contribution is their integration into the complete-tree
explicit-sentinel query quotient, an exact evaluator that avoids group/power-
set enumeration, and two prospectively frozen cross-family checks with an
independent shape-level audit.

## Limits

The query-policy consequence assumes the complete rooted-tree action, binary
cube base, complete prefix-query library, a separate outside sentinel, and
positive level-only costs.  It does not cover incomplete libraries, aliased
outside responses, non-level costs, or DAGs with cross-branch sharing.  The
counts do not by themselves prove a runtime improvement for arbitrary group
representations, nor do they imply that non-fixed complement pairs share a
policy.
