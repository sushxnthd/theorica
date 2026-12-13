# Protocol: closed recurrence for complement-fixed suffix shapes

## Question frozen before opening the holdouts

The current exact evaluator propagates the complete leaf-cycle distribution of
the rooted-tree automorphism group.  The independent checker enumerates every
canonical unordered child shape.  Can complement-fixed policy classes instead
be counted from only two integers per height: the total number of shape classes
and the number fixed by complement?

## Frozen theorem

Let `N(q,h)` be the number of automorphism classes of subsets of the leaves of
the complete rooted q-ary tree of height h, and let `F(q,h)` be the number of
those classes fixed by leaf complement.  Set

`N(q,0)=2`, `F(q,0)=0`, and `P(q,h)=(N(q,h)-F(q,h))/2`.

Then

`N(q,h+1)=C(N(q,h)+q-1,q)`

and

`F(q,h+1)=sum_{r=0}^{floor(q/2)} C(P(q,h)+r-1,r) * C(F(q,h)+q-2r-1,q-2r)`,

with the standard weak-composition convention `C(-1,0)=1`.

Reason: a height-`h+1` shape is a q-multiset of height-h shapes.  Complement
acts as an involution on the child-shape set.  Every non-fixed complement pair
must occur with equal multiplicity, contributing `2r` children in total, while
the remaining children are drawn as a multiset from the fixed child shapes.

For binary trees this must collapse to the scalar law

`F(2,h+1)=(F(2,h)^2+N(2,h))/2`.

For quaternary trees it must collapse to

`F(4,h+1)=C(F+3,4)+P*C(F+1,2)+C(P+1,2)`.

For odd q, `F(q,h)=0` at every height because the leaf count is odd; the
recurrence must reproduce this without a separate override.

## Prospectively sealed holdouts

Open exactly these unseen families after this protocol is durable:

1. binary height six, `(q,h)=(2,6)`, testing a depth beyond the 26,796-shape
   enumeration at height five;
2. senary height two, `(q,h)=(6,2)`, testing a new even arity; and
3. ternary height four, `(q,h)=(3,4)`, testing the structural zero prediction.

The exact values of `N` and `F` for the first two holdouts are not recorded in
this protocol.  They must be computed only after the protocol commit.

## Required checks

- Regress `(2,4)->23`, `(2,5)->380`, and `(4,2)->6`.
- Require the two-scalar recurrence to give an integer at every step.
- Independently evaluate the binary-height-six and senary-height-two fixed
  counts using the existing wreath-cycle method, with no import from the new
  recurrence implementation.
- Independently enumerate all 924 senary-height-two shapes and compare its
  fixed count.
- Require ternary height four to return zero by both methods.
- Preserve exact raw counts, cycle-type counts, hashes, tests, and any
  mismatch.  Do not weaken the holdouts after opening them.

## Executable consequence

A passing result replaces a full group-cycle distribution or full shape
catalogue by an `O(hq)` big-integer recurrence for the number of policy classes
admitting an internal complement transporter.  It is a counting and pruning
capability under the existing explicit-sentinel suffix-trie assumptions, not a
claim of novelty for multiset fixed points or involution orbit counting.
