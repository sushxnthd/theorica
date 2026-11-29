# Protocol: exact height-two complement-fixed law

## Question frozen before opening the holdouts

The current two-scalar recurrence counts complement-fixed complete-tree
shapes at arbitrary height.  At height two, can that recurrence be solved in
closed form for every branching arity, yielding an exact reusable-class
fraction and a sharp parity boundary?

## Frozen theorem

Let `N(q,2)` be the number of automorphism classes of subsets of the leaves of
the complete rooted q-ary tree of height two, and let `F(q,2)` be the number of
those classes fixed by leaf complement.  Then

`N(q,2)=C(2q,q)`

and

`F(q,2)=0` for odd `q`, while `F(q,2)=C(q,q/2)` for even `q`.

Consequently the exact fraction of height-two classes admitting an internal
complement transporter is

`rho(q)=C(q,q/2)/C(2q,q)` for even `q`, and zero for odd `q`.

Along the even arities,

`rho(q) ~ sqrt(2) * 2^(-q)`.

Reason: a height-one shape is its occupied-leaf count `k in {0,...,q}` and
complement sends `k` to `q-k`.  If `q=2m`, there are `m` non-fixed pairs and
one fixed singleton.  A complement-fixed size-`q` multiset is determined by a
size-`r` multiset of the `m` pair types, for some `0<=r<=m`; all remaining
children are copies of the fixed singleton.  Thus

`F(2m,2)=sum_{r=0}^m C(m+r-1,r)=C(2m,m)`

by the hockey-stick identity.  If `q` is odd, there is no fixed singleton and
an invariant multiset has even size, so none has size `q`.

## Prospectively sealed holdouts

After this protocol is durable, open exactly these previously untested
height-two arities:

1. `(q,h)=(8,2)`: predict `N=12,870` and `F=70`;
2. `(q,h)=(9,2)`: predict `N=48,620` and `F=0`; and
3. `(q,h)=(10,2)`: predict `N=184,756` and `F=252`.

The even cases jointly test the closed form beyond the previously opened
quaternary and senary families.  The odd case is a new explicit-enumeration
check of the sharp parity boundary.

## Required checks

- Regress `(q,h)=(4,2)` to `F=6` and `(6,2)` to `F=20`.
- Evaluate the theorem directly using exact binomial arithmetic.
- Independently enumerate every unordered size-`q` multiset of the `q+1`
  height-one child types for `q=8,9,10`, with no import from the production
  verifier, and count exactly those fixed under `k -> q-k`.
- Require the explicit enumerator to visit exactly `C(2q,q)` shapes.
- Preserve raw counts, deterministic stream hashes, tests, and every
  mismatch.  Do not weaken or replace a holdout after opening it.

## Executable consequence and novelty boundary

A passing result gives a constant-size exact decision/counting rule for
height-two complete-tree query-policy classes: odd arity makes internal
complement reuse impossible, while even arity admits exactly `C(q,q/2)` such
classes, an exponentially shrinking fraction of all classes.  Central
binomial asymptotics and the hockey-stick identity are classical; no
standalone combinatorics novelty is claimed.  The bounded contribution is the
complete-tree query-policy specialization, its sharp executable boundary, and
prospective explicit-shape validation on unseen arities.
