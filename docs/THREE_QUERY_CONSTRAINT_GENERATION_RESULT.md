# Exact three-query constraint generation: certified convergence and a transient-constraint counterexample

Date: 2026-12-12 UTC

Protocol commit: `3b67b26768468951851df461314e3793efd13008`

Status: **generic theorem certified; active-support staircase transferred;
two-addition iteration law prospectively falsified**.

## Central result

For any finite support interval `[L,U]`, exact constraint generation starting
from `{L,U}`, repeatedly adding the smallest maximally violated omitted state,
terminates after at most `U-L-1` additions and returns the exact full minimax
policy. At termination, the restricted dual value lower-bounds the full
problem while the returned policy is full-feasible, so the matching objectives
certify optimality. This gives an executable exact planner: solve the retained
LP, call the exact violation oracle, and stop only on a global no-violation
certificate.

The sharper frozen prediction did not survive unseen testing. For
`n=P-1, L=1, U=P-1, eta=1/(2P-1)`, all six unseen cases retained the predicted
active set `{k,k+1,U}`, where `k=floor((P-4)/3)`, but `P=16` required three
additions rather than two. State `3` was the unique maximally violated state at
the second iteration and was absent from the final active set. Thus final
active-set size is not an iteration bound for this deterministic exchange
rule.

## Prospective evidence

| P | Predicted k | Selected sequence | Final active support | Two-addition prediction |
|---:|---:|---|---|---|
| 13 | 3 | `4, 3` | `{3,4,12}` | pass |
| 14 | 3 | `4, 3` | `{3,4,13}` | pass |
| 15 | 3 | `4, 3` | `{3,4,14}` | pass |
| 16 | 4 | `5, 3, 4` | `{4,5,15}` | **fail** |
| 17 | 4 | `5, 3, 4` | `{4,5,16}` | **fail** |
| 18 | 4 | `5, 3, 4` | `{4,5,17}` | **fail** |

At `P=16`, the three exact positive maxima were

```text
r=5: 1976/3391927
r=3: 4934934/38123146985
r=4: 135437/3676056043
```

Each maximizer was unique. The independent checker reconstructs the stochastic
walk, oracle, regret coefficients, LP constraints, primal feasibility, active
basis, nonnegative dual, dual stationarity, every omitted-state violation,
deterministic selection, terminal full feasibility, and final active support
without importing the primary implementation. It verified 12 cases, including
all six prospective cases. Sealed holdouts were not opened.

Evidence files:

- `results/three_query_constraint_generation/primary.json` — SHA-256
  `d335cbfdc5a7ea54fd4e296d4ede1dd35f5d03cf502501945c24c572381da50b`;
- `results/three_query_constraint_generation/audit.json` — SHA-256
  `0c6da26c9cebd505229fb9343a44345704475c8544ff2998d905dc71ab1e9577`.

## Significance and product consequence

The result replaces the falsified fixed-support planner with a sound exact
reasoning capability whose stopping condition is itself a proof certificate.
It also identifies a concrete failure mode for complexity claims: an exchange
method can visit constraints that do not support the final optimum. Any
implementation must retain and report transient additions, must not infer
iteration count from final support, and may claim only the finite
`U-L-1` worst-case bound until a stronger theorem is proved.

The active-support staircase remains a useful unseen prediction, but it is not
an exchange-complexity theorem. The exact new information is the combination
of a certified algorithm and a prospective counterexample separating final
support sparsity from exchange-path sparsity.

## Limitations

- The correctness theorem is finite-dimensional; its current worst-case bound
  is the trivial number of omitted states.
- The staircase and transient pattern were evaluated only on this algebraic
  family through `P=18`; no prevalence claim is made.
- No theorem yet bounds the number of transient constraints or proves that a
  safe deletion rule improves the worst case.
- Novelty against the strongest exact robust-optimization and exchange-method
  literature remains unknown. Classical finite constraint generation is not
  claimed as novel.
- No sealed holdout, deployment, or practical latency claim is involved.

## Next decisive test

Do not repair the falsified two-addition law. Derive either (a) a certified
pruning rule that can delete transient constraints without invalidating the
lower-bound certificate, or (b) a nontrivial bound on transient additions from
the algebraic violation envelope. Freeze a new unseen family before evaluating
that claim. The safe executable baseline remains monotone constraint retention
with the global exact no-violation stopping test.

