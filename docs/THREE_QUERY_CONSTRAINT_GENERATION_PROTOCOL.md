# Frozen protocol: exact three-query constraint generation

Date: 2026-12-12 UTC

Parent evidence: `docs/THREE_QUERY_ACTIVE_SUPPORT_FAMILY_RESULT.md`

Status at freeze: **generic theorem derived; unseen staircase prediction not
evaluated**.

## Generic algorithm and theorem

For a finite support interval `[L,U]`, initialize the retained state set
`S={L,U}`. At each iteration:

1. solve the exact minimax-regret LP restricted to `S`;
2. evaluate every omitted state's exact regret at the returned policy;
3. if all omitted regrets are at most the restricted objective, stop;
4. otherwise add the smallest support attaining the largest positive
   violation and repeat.

Every nonterminal iteration adds a distinct state. Therefore the algorithm
terminates after at most `U-L-1` additions. At termination its policy is
feasible for the full LP, while the restricted dual objective is a lower bound
on the full optimum. Hence the returned primal and dual objectives coincide
with the exact full minimax value. This theorem is finite-dimensional and does
not depend on the family prediction below.

## Frozen family and predictive staircase

Use the same algebraic family

```text
n=P-1, L=1, U=P-1, eta=1/(2P-1).
```

Already opened derivation cases show:

```text
P=7..9:  active interior pair {1,2}; exchange adds 2.
P=10..12: active interior pair {2,3}; exchange adds 3, then 2.
```

Define

```text
k(P)=floor((P-4)/3).
```

For each prospectively unopened `P in {13,14,15,16,17,18}`, freeze these
predictions:

1. endpoint transfer fails strictly;
2. the exact full active set is `{k(P),k(P)+1,P-1}`;
3. endpoint-initialized exchange adds exactly `k(P)+1` and then `k(P)`, with
   both violations strict and unique;
4. after those two additions, the restricted exact objective equals the full
   objective and every omitted state is nonviolating;
5. the optimal policy remains in the chamber
   `x0=xN=xR=xNN=xNR=1`, with `xRN,xRR` strictly fractional.

## Pass, falsification, and stopping rules

The generic termination/correctness theorem passes only if a zero-primary-import
checker verifies every restricted primal/dual certificate, every selected
maximal violation, and final full feasibility.

The staircase prediction passes only if all six unseen cases satisfy predictions
1--5 exactly. A different first addition, tie, extra iteration, active set, or
action chamber falsifies the predictive law. Preserve such a failure and do not
extend or retune the family in this run.

Sealed holdouts remain unopened. No floating result may be reported as evidence;
floating optimization may nominate an active set, but all decisions and
certificates must be checked over exact fractions.

## Required durable evidence

- exact iteration trace for opened `P=7,...,12` and unseen `P=13,...,18`;
- exact primal/dual certificate at every iteration and for the full LP;
- all omitted-state violations and deterministic selection checks;
- zero-primary-import independent reconstruction;
- tests for the generic correctness theorem and frozen staircase;
- explicit significance, limitations, and next decisive test.
