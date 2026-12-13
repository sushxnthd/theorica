# Frozen protocol: arbitrary-height paired-support policy transfer

Date: 2026-12-11 UTC

Status: frozen before enumerating any height-three support cell, running any
new policy grid, or opening any sealed outcome.

## Pre-outcome feasibility correction

Before any enumeration or policy evaluation, the frozen synthetic matrix
exposed a boundary case that the theorem statement must not silently treat as
a sequential process.  If `F=0`, a complement-fixed parent of size `2m` can
exist only at paired mass `n=m`: for every `n<m`, the required fixed-type
multiset has positive size but no available type.  Thus the conditional law is
defined only on nonempty strata, and the sequential policy theorem requires
`F>=1`.  The `F=0` synthetic cases remain frozen as refusal/feasibility
controls: the verifier must reject all nonterminal strata and confirm the
terminal `n=m` stratum.  This correction was recorded before observing any
height-three or sealed outcome; the original overbroad prediction remains in
Git history.

The same pre-outcome edge audit records two endpoint conventions.  At support
saturation `r=P`, discovery is already zero: a repeat successor leaves it zero
rather than making it strictly smaller.  Required monotonicity is therefore
strict while discovery is positive and absorbing at zero.  Also, the displayed
closed form for `d(P,j)` has a removable `0/0` singularity at `P=j=1`; define
`d(P,1)=1` for every `P>=1`, with the displayed formula applying otherwise.
The synthetic `P=1` cases are retained specifically to test these endpoints.

## Decisive question

The current theorem is confined to height two, where the child-type
complement involution has `P=m` non-fixed pairs and one fixed singleton. Is the
threshold/hinge law genuinely height-two, or is it a consequence of a more
general involution quotient?

Let a finite child-type set carry an involution with `P>=1` non-fixed pairs
and `F>=0` fixed singleton types. Form complement-fixed size-`2m` child
multisets. If the common total multiplicity assigned to the non-fixed pairs is
`n`, call `n` the paired mass, and let `R_n` be the number of non-fixed pairs
with positive multiplicity.

## Frozen theorem prediction

For every nonempty paired-mass stratum, conditioning a uniformly sampled
complement-fixed parent class on paired mass `n` makes the `P` common pair
multiplicities a uniform weak composition of `n`. The fixed-type multiset is
independent of those multiplicities. Consequently

```text
Pr(R_n=r) = C(P,r) C(n-1,r-1) / C(P+n-1,n),
Pr(new pair | n,r) = (P-r)/(P+n).
```

The second formula supplies an exact sufficient state `(n,r)` and both
successors have strictly smaller discovery probability whenever they exist.
For `F>=1`, unit reward per newly instantiated pair, nonnegative price `eta`,
and horizon `H=m`, predict:

```text
optimal adaptive action: continue iff (P-r)/(P+n) > eta;
d(P,j) = P(P-1)/[(P+j-1)(P+j-2)];
optimal fixed budgets: count j<=H with d(P,j)>eta,
                       plus the adjacent budget on equality;
adaptive gap: negative hinges before any optimal fixed cutoff
              plus positive hinges after it.
```

This must hold for every height and arity once `P` and `F` are supplied by the
already proved complement-shape recurrence. Height two must be recovered by
`P=m,F=1`.

## Frozen falsification matrix

1. **Height-two recovery:** every exact price boundary and chamber for
   `q=6`, where `m=3,P=3,F=1`.
2. **First explicit height-three catalogue:** `q=4,h=3`, whose child
   involution has `P=32,F=6`. Explicitly enumerate the 70 height-two child
   types, their complement orbits, and all 1,326 complement-fixed height-three
   parents. Compare every paired-mass/support cell with the formula.
3. **Smallest nontrivial height-three adaptive family:** `q=6,h=3`, with
   `m=3,P=452,F=20`. Check every policy boundary and chamber, including the
   price interval separating the two reachable final-stage support states.
4. **Sealed unseen arity:** `q=8,h=3`, with `m=4,P=6400,F=70`; open only after
   the implementation and independent checker are fixed.
5. **Sealed unseen depth:** `q=6,h=4`, whose child involution must be derived
   independently from the recurrence rather than copied from primary output;
   open only after the height-three cases pass.
6. **Generic synthetic involutions:** all `1<=P<=12`, `0<=F<=8`,
   `1<=m<=7`, including `F=0`, exact ties, immediate stopping, and prices
   above one.

The test set includes every distinct discovery boundary, every fixed-marginal
boundary, all adjacent midpoints, zero, one, and `3/2`. Negative price is an
explicit refusal control.

## Independent check

A zero-primary-import checker must:

- reconstruct complement orbits directly for the explicit `q=4,h=3`
  catalogue;
- independently derive `(N,F,P)` for all complete-tree cases;
- recompute support-cell counts, transition probabilities, Bellman values,
  fixed-budget optima, and hinge decompositions from raw evidence; and
- agree on every setting and sealed case.

## Stopping rule

Any valid support cell, reachable successor, price, arity, or depth violating
the predicted transition monotonicity, Bellman policy, fixed-budget ladder, or
hinge identity kills the arbitrary-height transfer. Preserve the
lexicographically first counterexample and reformulate height two as a sharp
boundary. A pass authorizes the arbitrary-height theorem only for exact
support observation, uniform conditional parent classes, unit discovery
reward, finite paired-mass horizon, and nonnegative linear query price.

No empirical materiality, noisy-observation robustness, external-loss
optimality, or standalone novelty for classical Pólya/optimal-stopping
ingredients is implied.
