# THEORICA research-quality gate ledger

Last updated: 2026-12-11 UTC

Active kernel: arbitrary-height complement-fixed paired-support planning.

Active branch: `breakthrough-engine/additive-product-minimax-law-20261021`.

Draft PR: #13.

This ledger separates mathematical validity inside the frozen quotient from
field-level significance and novelty. No acceptance or broad-impact claim is
implied.

## Current central result

For any child-type complement involution with `P` non-fixed pairs and `F>=1`
fixed types, conditioning a complement-fixed size-`2m` parent on paired mass
`n` makes the pair multiplicities a uniform weak composition. Therefore

```text
Pr(R_n=r)=C(P,r)C(n-1,r-1)/C(P+n-1,n),
Pr(new pair | n,r)=(P-r)/(P+n).
```

The height-two threshold, fixed-budget ladder, and two-sided hinge theorem
transfer to every complete-tree height. For `P>=2`, continue exactly while
`(P-r)/(P+n)>eta`, and threshold the strict marginal ladder

```text
d(P,1)=1,
d(P,j)=P(P-1)/[(P+j-1)(P+j-2)]  (j>=2).
```

The frozen claim was correctly falsified at `P=1,H=2,eta=0`, where all
positive budgets tie rather than at most two adjacent budgets. The exact
degenerate `P=1` policy is now stated separately. `F=0` is a second sharp
boundary: only the terminal stratum exists, so no sequential policy is
defined.

Evidence:

- protocol lineage: `b9ccfd2`, `83aabda`, `87c5282`;
- result: `docs/INVOLUTION_PAIRED_SUPPORT_GLOBAL_POLICY_RESULT.md`;
- raw evidence SHA-256:
  `bc3b14eb7fbfde5e2f726554a5556d20ecd7a1c43469c56f60b71a9bc7cfc3f8`;
- independent audit SHA-256:
  `0c6634e8f85c5c6ac9ea828182bfb1da8a4b45ae41a98ac5a59c846ee7e85223`.

## Significance gate

Status: **PASS for theorem-level consequence; external practical significance
UNKNOWN**.

Exact change: the prior theorem was confined to height two. The new result
shows height is irrelevant after quotienting the child complement involution:
the exact planning state is `(P,n,r)` even when the child catalogue is huge.
For the sealed height-four case this compresses a child catalogue of
`878,487,565,272,240` types to the same two observed counters plus the derived
constant `P=439,243,762,050,048`.

What changes: a planner no longer needs to derive a new Bellman table at each
tree height. The complement recurrence supplies `(P,F)` and one closed
threshold policy applies. The theorem also gives sharp impossibility/refusal
boundaries at `F=0` and the exact fixed-budget degeneracy at `P=1`.

Who cares: researchers in exact query planning, hierarchical symmetry
reduction, reinforced occupancy, and analytic adaptivity gaps. No deployed
system consequence has been demonstrated.

Too-incremental criterion: the contribution is too narrow if prior work
already proves this exact involution-quotient transfer and two-sided hinge
identity, or if the complete-tree/query-policy interpretation fails external
mathematical review. Classical weak-composition, Polya, and stopping
ingredients are not claimed as novel.

## Competitive gate

Status: **UNKNOWN; focused primary-source audit remains the largest blocker**.

Strongest internal baselines are exact full-state Bellman recursion, exact
fixed-budget enumeration, and the previous height-two theorem. The new closed
law matches both exact algorithms and strictly extends height scope.

External comparators inspected remain Shepp (1969), Chen and Starr (1980),
and Dehghanian and Kharoufeh (2019). They establish strong urn/optimal-stopping
structure for different dynamics and rewards. The present audit has not
verified an exact uniform-composition support-discovery theorem over arbitrary
involution quotients. Absence found so far is not evidence of novelty.

Competitive weakness: the result is still a bounded specialization rather
than a recognized general stochastic-control class. The next audit must
compare the theorem explicitly with exchangeable partition/occupancy stopping
and symmetry-reduced MDP literature, not merely broad urn papers.

## Evidence gate

Status: **PASS for the reformulated frozen scope**.

- Full explicit height-three catalogue: 1,088,430 ambient parents and 1,326
  fixed parents; every support cell matched.
- Five complete-tree cases, including sealed arity and depth.
- 756 synthetic involutions and 84 preserved `F=0` refusal controls.
- 88 policy families and 1,810 exact boundary/chamber prices.
- Independent constructive catalogue, recurrence, Bellman, fixed-budget, and
  hinge reconstruction with zero primary imports.
- Preserved negative: frozen adjacent-tie prediction fails at
  `P=1,H=2,eta=0`.
- Six targeted regressions passed, including unseen `q=4,h=4` transfer.
- Negative price is refused; immediate stopping and all exact ties are tested.

Strongest rival explanation: the policy law may be a direct classical
occupancy-stopping corollary. That would reduce novelty but not invalidate the
exact complement-involution reduction or executable recurrence-to-policy map.

## Next decisive test

Priority: **focused novelty/significance discriminator, then noisy-observation
boundary only if novelty survives**.

Compare the exact arbitrary-height theorem against primary work on
Dirichlet-multinomial occupancy stopping, exchangeable partition discovery,
and symmetry-reduced MDPs. Record whether existing results already imply the
same state quotient, strict fixed ladder, and two-sided hinge decomposition.
If yes, reformulate around the sharp complement-recursion-to-policy compiler
or close the kernel as a correct bounded specialization. If no, freeze the
smallest noisy/coarsened-support observation model and seek a sharp transfer
or impossibility boundary.

Kill/reformulate rule: one more substantive run that only expands exact grids
without resolving competitive novelty changes the experiment; two such runs
kill the current expansion direction.
