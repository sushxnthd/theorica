# Frozen protocol: transient staircase beyond final support

Date: 2026-12-12 UTC

Parent evidence commit: `1d7298f8d30f90db60b62451e8466cd08a9f90ec`

Status: **prospective protocol; P=19..24 unopened at freeze time**.

## Question

The exact exchange trace on the opened blocks `P=13..15` and `P=16..18`
changed from `[4,3]` to `[5,3,4]` while the final active support remained
`{k,k+1,P-1}`, where `k=floor((P-4)/3)`.  The first new state is therefore
one above the final lower pair, after which the exchange trace appears to
climb from state 3 to the final lower state.  This protocol tests that
transient-staircase mechanism without repairing the falsified two-addition
claim.

## Frozen family and algorithm

- `n=P-1`, `L=1`, `U=P-1`, `eta=1/(2P-1)`;
- exact rational arithmetic only;
- start with retained states `{1,U}`;
- at each step solve the exact restricted minimax LP;
- add the smallest state among all maximally violated omitted constraints;
- stop only when the exact global violation oracle returns no positive
  violation.

The prospective cases are exactly `P=19,20,21,22,23,24`.  No sealed holdout
is opened by this protocol.

## Frozen predictions

Let `k=floor((P-4)/3)`.

1. The final active support is exactly `{k,k+1,U}`.
2. The selected sequence is exactly `[k+1,3,4,...,k]`.
3. The transient selected states are exactly `{3,4,...,k-1}`.
4. The number of additions is exactly `k-1`.
5. Every selected state is the unique positive violation maximizer at its
   iteration.
6. The terminal restricted solution equals the exact full-support optimum and
   satisfies every omitted constraint.

Thus the block predictions are:

| P | k | selected sequence | transient states | final active support |
|---:|---:|---|---|---|
| 19, 20, 21 | 5 | `[6,3,4,5]` | `{3,4}` | `{5,6,P-1}` |
| 22, 23, 24 | 6 | `[7,3,4,5,6]` | `{3,4,5}` | `{6,7,P-1}` |

Any mismatch falsifies the corresponding claim; no post-opening retuning is
allowed.  A pass is evidence for this bounded algebraic family, not a proof
for arbitrary `P` or arbitrary exchange problems.

## Required evidence

- full exact trace, rational violation table, LP primal/dual certificate, and
  active-support reconstruction for all six cases;
- a zero-production-import independent checker that reconstructs the walk,
  oracle, LP constraints, deterministic maximizers, terminal feasibility, and
  frozen predictions;
- raw primary and audit JSON with SHA-256 digests;
- preservation of every failure and explicit statement that sealed holdouts
  remain closed.

## Gate consequence

A pass would replace the already-falsified final-support iteration heuristic
with a stronger executable prediction: for this family, sparse final support
coexists with a growing, explicitly located transient staircase.  A failure
would rule out that mechanism and force reformulation toward a looser bound
or an impossibility result.  Neither outcome licenses a generic complexity
claim without proof.
