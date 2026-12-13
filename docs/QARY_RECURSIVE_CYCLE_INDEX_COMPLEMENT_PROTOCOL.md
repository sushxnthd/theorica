# Frozen protocol: recursive cycle index for complement-fixed query classes

Status: frozen before opening the two decisive holdouts.

## Claim under test

Let (W_{q,h}=S_q\wr\cdots\wr S_q) (h levels) act on the (q^h)
leaves of the complete rooted q-ary tree.  Write

[
Z_{q,h}(p_1,p_2,ldots)=|W_{q,h}|^{-1}
\sum_{g\in W_{q,h}}\prod_j p_j^{c_j(g)}.
]

The predicted exact recurrence is the wreath-product plethysm

[
Z_{q,0}=p_1,qquad
Z_{q,h+1}=Z(S_q)\big[
 Z_{q,h}(p_j),Z_{q,h}(p_{2j}),\ldots,Z_{q,h}(p_{qj})
\big].
]

For leaf complement (C), the number of (W_{q,h})-orbits fixed by
complement is predicted to be

[
F_{q,h}=Z_{q,h}(p_j=0\ (j\ {m odd}), p_j=2\ (j\ {m even})).
]

This is an evaluator, not a new Burnside identity: it computes the complete
rooted-tree specialization without enumerating the group or the labelled
power set.

## Prospectively reserved holdouts

1. Binary height five: (q=2,h=5), 32 leaves,
   (|W_{2,5}|=2^{31}=2,147,483,648), and 26,796 total suffix-shape classes.
2. Quaternary height two: (q=4,h=2), 16 leaves,
   (|W_{4,2}|=24^5=7,962,624), and 70 total suffix-shape classes.

The complement-fixed orbit counts, all-even cycle mass, twisted weights, and
cycle-type distributions are deliberately left unopened until this protocol
is committed.

## Independent checks

The primary calculation will propagate exact leaf-cycle-type distributions
through the full (S_q) wreath recurrence, using integer multiplicities.
A zero-production-import audit will instead enumerate canonical unordered
child-shape multisets, propagate complement recursively, and count fixed
shapes at half density.  The methods share no cycle-distribution code.

Success requires:

- every cycle multiplicity and group order to remain integral;
- the twisted weight to be divisible by the exact group order;
- its quotient to equal the independently counted fixed shapes in both
  holdouts;
- the old (q=2,h=4) result to regress exactly to 23 fixed classes and
  twisted weight 753,664; and
- deterministic byte-identical evidence on rerun.

Any mismatch is preserved as falsification.

## Novelty boundary frozen before manuscript drafting

The following are prior art, not THEORICA novelty:

- Cauchy--Frobenius--Burnside and Pólya cycle-index enumeration;
- rooted-tree automorphism groups as iterated wreath products;
- the even-cycle criterion for a permutation composed with color complement.
  In particular, Dover, *Computational Enumeration of André Planes*
  (arXiv:2105.07439), Proposition 3.3, states the same criterion and
  (2^{o(g)}) fixed-set count in a different subset-orbit problem;
- general subset-orbit cycle-index formulas, e.g. Feinsilver--McSorley,
  arXiv:1710.00788, Proposition 2.3 and Theorem 2.4.

The bounded contribution under test is therefore only the integrated
complete-tree evaluator, its independently checked unseen-family predictions,
and its executable consequence for the already proved explicit-sentinel
query-policy quotient.  No field-first claim is permitted.
