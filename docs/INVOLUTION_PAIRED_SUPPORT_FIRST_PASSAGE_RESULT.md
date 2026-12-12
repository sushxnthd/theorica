# Exact sparse first-passage law for paired-support planning

Date: 2026-12-11 UTC

Status: **PASS inside the frozen quotient; independent audit PASS; external
novelty and practical significance remain unproved.**

## Result

Let `P>=1`, horizon `H>=0`, and `0<=eta<1`.  In the uniform
weak-composition paired-support process,

```text
pi_n(r) = C(P,r) C(n-1,r-1) / C(P+n-1,n),
p(n,r)  = (P-r)/(P+n).
```

The optimal policy stops at equality and continues exactly when
`p(n,r)>eta`.  For `n>=1`, its exact first-stop mass is

```text
s_n(r) = 1[p(n,r)<=eta] * (
           1[p(n-1,r)>eta]   pi_(n-1)(r)   (n-1+r)/(P+n-1)
         + 1[p(n-1,r-1)>eta] pi_(n-1)(r-1) (P-r+1)/(P+n-1)).
```

This is a genuine first-passage formula, not an unstopped occupancy
approximation: discovery probability decreases along every path, so reaching a
continuing predecessor certifies that every earlier state on that path also
continued.

Put `b_n=P-eta(P+n)`.  Every nonzero first-stop cell satisfies

```text
b_n <= r < b_n + eta + 1.
```

The half-open interval has length below two.  Consequently, each draw count
has at most two possible stopping supports (at most one when `eta=0`).  Exact
stop probabilities, terminal survival, expected draws, expected discovered
support, and optimal value therefore require `O(H)` closed-form occupancy
evaluations and `O(1)` streaming memory, independent of the catalogue size
`P`.  `H=0` is terminal survival without a draw; `eta>=1` stops at `(0,0)`;
negative price is explicitly refused.

## Frozen evidence

- 408 opened `(P,H)` families: every `1<=P<=24`, `0<=H<=16`.
- 24 unseen families: `P in {31,257,65537}` and horizons through 40.
- 32,542 exact price settings covering every reachable boundary and every
  chamber midpoint.
- Five complete-tree transfers, including sealed `P=6,400` and
  `P=439,243,762,050,048` catalogues.
- Maximum observed number of stopping supports at one draw count: exactly 2.
- Exact first-stop distributions, terminal masses, both moments, and values
  matched direct forward propagation; values also matched backward Bellman
  recursion.
- A zero-production-import audit independently rebuilt every occupancy row,
  forward stopped process, Bellman value, complete-tree recurrence, digest,
  and aggregate.
- Raw evidence SHA-256:
  `b4e13b0c86a4d660ab33b477fe25991c3c75d401023371cca10e2545af79d290`.
- Protocol SHA-256:
  `bbc1c1cbe311155075588aabdd18757fe6bb07dd60ffe860956e489d69e058df`.

The implementation smoke test initially misclassified `H=0` as an immediate
price stop and retained a zero-probability transition in the direct checker.
Both failures were fixed before the frozen matrix was opened.  The regression
suite now pins these endpoint semantics.

## Executable consequence

Given `(P,H,eta)`, the verifier enumerates only the one or two candidate
first-stop supports at each `n`, evaluates their exact rational masses, and
adds the terminal survivor row.  This replaces a triangular Bellman table of
`Theta(H min(P,H))` states with a catalogue-independent exact evaluator.  The
complete-tree involution recurrence supplies `P`; no catalogue materialization
is needed.

## Research-quality gates

### Significance

**PASS for a theorem-level algorithmic consequence; external practical
significance UNKNOWN.**  The prior result supplied an optimal action at each
state.  This result supplies the full stopped distribution and collapses exact
evaluation to linear time in the horizon, even for a sealed catalogue with
more than `4e14` paired types.  Researchers in exact query planning,
symmetry-reduced stochastic control, and occupancy stopping may care.  The
contribution is too incremental if classical occupancy-stopping work already
states this two-cell first-passage sparsity and its quotient-to-planner
consequence.

### Competitive position

**UNKNOWN.**  The strongest internal baselines are full exact forward
propagation and backward Bellman recursion, both matched exactly.  Classical
occupancy probabilities and monotone stopping are not claimed as novel.  A
focused primary-source comparison against exchangeable occupancy first
passage, Dirichlet-multinomial stopping, and monotone boundary-crossing work is
still required before any novelty claim.

### Evidence

**PASS for the frozen mathematical scope.**  The opened grid, unseen algebraic
families, two very large sealed catalogues, independent reformulation, endpoint
controls, mass conservation, and exact distribution/Bellman equality all
passed.  The result does not establish noisy-observation robustness, external
loss optimality, empirical prevalence, or deployed performance.

## Next decisive test

Do not expand the exact grid again.  Conduct the focused primary-source audit
that asks whether the exact two-support first-passage law or an immediately
equivalent boundary-crossing theorem is already known.  If it is, reformulate
the kernel around the executable complement-recurrence-to-stopped-distribution
compiler or close this expansion as a correct specialization.  If it is not,
freeze the smallest coarsened/noisy-support observation model and seek a sharp
separation or impossibility boundary.
