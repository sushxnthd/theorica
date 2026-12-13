# Frozen protocol: three-query active-support family

Date: 2026-12-12 UTC

Parent evidence: `docs/THREE_QUERY_COARSENED_SUPPORT_RESULT.md`

Status at freeze: **prediction only; unseen family members not evaluated**.

## Question

Does the first exact endpoint-transfer counterexample extend to a compact
algebraic family with a sharp threshold and a predictable controlling interior
state?

## Family and derivation rationale

For integer `P >= 5`, define

```text
n = P - 1,  L = 1,  U = P - 1,  eta = 1 / (2P - 1).
```

At `r=U`, the root novelty probability is exactly `eta`; after either outcome,
all later novelty probabilities are at most `eta`. Hence the perfect-information
oracle value at the upper endpoint is exactly zero. The observed `P=7` witness
then suggests that the first interior state `r=2`, rather than an arbitrary grid
state, supplies the missing curvature constraint.

## Frozen predictions

1. `P=6` is on the transfer side of a sharp threshold: an endpoint-optimal
   policy is feasible for every state `r=1,...,5`.
2. For every prospectively unopened `P in {8,9,10,11,12}`, endpoint transfer
   fails strictly.
3. For each unseen failure, the exact full minimax optimum has precisely the
   three active support constraints `{1,2,P-1}`. All states `3,...,P-2` are
   strictly slack.
4. The full optimal policy remains in the same order-polytope chamber as the
   `P=7` witness: `x0=xN=xR=xNN=xNR=1`, with only `xRN` and `xRR` fractional.
5. Exact endpoint and full values, policies, strict gaps, and slack margins can
   be represented by rational functions of `P` on this family and independently
   checked without importing the primary verifier.

The already opened `P=7` witness is derivation evidence, not an unseen test.
The `P=6` boundary is a falsification control already covered by the prior opened
search. The five `P=8,...,12` cases are the prospective tests; the previous
search stopped at `P=7` and did not evaluate them.

## Pass, falsification, and stopping rules

The family law passes only if all five unseen cases satisfy predictions 2--4,
the exact rational-function representation in prediction 5 matches every case,
and a zero-primary-import checker independently reconstructs all objectives and
constraints. One unseen nonpositive gap, extra active state, missing `r=2`, or
order-chamber change rejects the claimed threshold law.

If rejected, preserve every case and reformulate the kernel around certified
constraint generation. Do not enlarge or tune the family in this run. Sealed
holdouts remain unopened under every outcome.

## Required durable evidence

- exact per-case primal/dual certificates;
- symbolic rational functions and their exact residuals;
- all state regrets and strict slack margins;
- a zero-production-import independent audit;
- tests for the `P=6` boundary, `P=7` witness, and all five unseen cases;
- explicit limitations and the next decisive test.
