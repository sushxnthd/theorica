# THEORICA research-quality gate ledger

Last updated: 2026-12-11 UTC

Active kernel: exact height-two support-query planning under the complete
explicit-sentinel quotient.

Active branch: `breakthrough-engine/additive-product-minimax-law-20261021`.

Draft PR: #13.

This ledger distinguishes mathematical validity inside the frozen model from
field-level significance and novelty. A passing theorem experiment is not by
itself a claim of broad importance, venue competitiveness, or prior-art
novelty.

## Current central result

For every arity `q=2m`, finite horizon `m`, and nonnegative query price
`eta`, the best fixed query budget is obtained by thresholding the exact
decreasing marginal ladder

```text
d(m,j)=m(m-1)/[(m+j-1)(m+j-2)].
```

The optimal adaptive policy continues exactly while current discovery
probability exceeds `eta`. Its advantage over the best fixed budget is the
sum of negative state hinges before an optimal fixed cutoff and positive
state hinges after it. Adjacent-cutoff formulas agree exactly when two fixed
budgets tie.

Evidence:

- frozen protocol: `c4b897a406ce39cbb0f411603764fa632a401754`;
- result report:
  `docs/QARY_HEIGHT_TWO_GLOBAL_BEST_FIXED_HINGE_DECOMPOSITION_RESULT.md`;
- compressed raw grid:
  six closed parts under
  `results/qary_height_two_global_best_fixed_hinge_decomposition/`, bound by
  `chunk_manifest.json` and full gzip SHA-256
  `15c1f61d47bc6fd01efadbf47e40c5fbd3b129389cd95faf0ff16d83297d099c`;
- independent audit:
  `results/qary_height_two_global_best_fixed_hinge_decomposition/audit.json`;
- grid commitment:
  `172a300c0ffe70b95aebe329f65fe5fb9ad7c2ccfe12e1976c06e7fdf4a91483`.

## Significance gate

Status: **PASS inside the active kernel; UNKNOWN outside it**.

Exact change: the prior result required nine local chamber proofs and then
stopped at the first fixed-comparator change. The new theorem replaces that
boundary refusal with one exact law over the entire nonnegative price axis.
It eliminates both dynamic-program policy-table synthesis and fixed-budget
enumeration after the theorem is known.

What existing practice it changes: inside this quotient, planning can use one
closed comparator rule and one state threshold instead of chamber search or
Bellman recomputation. The decomposition also attributes the value of feedback
to saved pre-cutoff losses and captured post-cutoff gains.

Who would care: researchers studying exact policy reuse in hierarchical query
systems, sequential discovery under reinforced occupancy, or analytically
solvable adaptivity gaps. The result is not yet shown to affect a deployed
planner or a standard benchmark.

Incrementality/failure criterion: the field-level contribution is too narrow
if prior work already contains this exact support-reward model and two-sided
hinge law, or if the mechanism fails immediately outside height two and exact
support observation. No broad-impact claim is authorized until one of those
risks is resolved.

## Competitive gate

Status: **UNKNOWN; focused prior-art audit required**.

Strongest internal baselines:

1. exact backward Bellman recursion at every state;
2. exact enumeration of all fixed budgets;
3. the preceding global one-sided hinge theorem, which refused prices above
   `m/[2(2m-1)]`; and
4. the nine earlier chamber-specific formulas.

The new theorem matches both exact algorithms on every tested setting and
strictly dominates the preceding theorem's scope.

Directly relevant external work inspected so far:

- Shepp (1969) gives explicit threshold structure for classical optimal
  stopping problems, including an urn formulation with plus/minus rewards.
- Chen and Starr (1980) study optimal stopping in an urn and derive structural
  properties for that without-replacement payoff model.
- Dehghanian and Kharoufeh (2019) generalize Shepp's urn with capacity
  constraints, use an MDP, and prove a monotone threshold policy.

These are stronger field comparators than a generic dynamic-program baseline,
but their inspected claims use different urn dynamics and reward structures.
The current audit has not verified a paper proving the exact reinforced
support-discovery comparator ladder or the two-sided hinge decomposition.
That absence is not evidence of novelty; the novelty status remains unknown.

Competitive weakness: the theorem currently lives in a bespoke height-two
policy quotient, whereas outstanding optimal-stopping work typically resolves
a recognized stochastic model, a broad structural class, or an asymptotic
boundary. The present result needs either a higher-height structural theorem,
a minimal impossibility boundary, or a compelling standard-model translation.

## Evidence gate

Status: **PASS within frozen scope**.

- Prospective exact grid: 36,790 settings, including every adaptive and fixed
  chamber through `m=48`.
- Sealed tests: six unseen regimes through `m=197`.
- Prior-result recovery: all 4,903 preceding settings.
- Independent reconstruction: 36,796 entries and 27,468,895 Bellman states,
  importing no primary implementation.
- Adversarial boundaries: interior fixed-budget changes, 1,498 exact ties,
  root tie at `eta=1`, immediate stopping above one, and negative-price
  refusal.
- Full regression: 451 tests passed; targeted Ruff and manifest validation
  passed.
- Preserved failure: the first audit exposed noncanonical signature ordering;
  the audit-only defect was corrected without changing primary evidence.

Strongest remaining rival explanation: the result may be a direct classical
consequence of pathwise-decreasing marginal reward rather than a distinctive
query-policy theorem. The manuscript therefore treats optimal-stopping and
occupancy ingredients as classical and claims only the assembled bounded
specialization pending external review.

## Next decisive test

Priority: **height-three transfer-or-counterexample**.

Freeze the smallest nontrivial height-three explicit-sentinel family before
enumeration. Test whether every successor state still has nonincreasing
discovery probability under the exact sufficient state. If yes, derive the
corresponding global comparator/hinge theorem and validate it on an unseen
family. If no, preserve the lexicographically first minimal counterexample and
reformulate the height-two result as a sharp impossibility boundary.

Kill/reformulate rule: two substantive runs that add only more height-two
checks without resolving field novelty or higher-height transfer trigger a
change of experiment; a third kills the current expansion direction.
