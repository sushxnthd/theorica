# Frozen protocol: exact second adaptivity chamber

Date: 2026-12-03 UTC

Persistent branch:
`breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent theorem head:
`afef53c8d702e34490e6b290247c0e35c86623d8`

## Candidate theorem

In the proved fixed-`q` height-two support-stopping quotient, let `q=2m`,
`m>=5`, and define

```
L_m = 1/(2m-1)
T_m = 2/(2m-1)
C_m = 1/(m-1).
```

For every `T_m <= eta <= C_m`, the best fixed budget remains `m`.  The only
strictly stopped states relative to that full budget are

```
(n,r) = (m-1,m-1) and (m-1,m-2),
```

with discovery probabilities `L_m` and `T_m`.  Therefore the exact adaptive
advantage over the best fixed budget is predicted to be

```
G_m(eta)
  = P1_m (eta-L_m) + P2_m (eta-T_m),

P1_m = m / binom(2m-2,m-1),
P2_m = m(m-1)(m-2) / (2 binom(2m-2,m-1)).
```

The proposed upper boundary `C_m` is the next reachable-state threshold,
coming from `(n,r)=(m-2,m-2)`.  It precedes both
`3/(2m-1)` and the fixed-budget `m` versus `m-1` marginal boundary
`m/(2(2m-1))` for every `m>=5`.

This claim must join continuously to the already proved first-chamber formula
at `eta=T_m`.  At `eta=C_m`, stopping at `(m-2,m-2)` is a tie and contributes
zero, so the displayed formula is predicted to remain exact at the boundary.

## Prospectively sealed cases

The following cases are fixed before any result is computed:

| case | m | eta | purpose |
|---|---:|---:|---|
| A | 127 | `505/63756` | unseen large-arity midpoint |
| B | 131 | `1043/135720` | unseen large-arity upper interior |
| C | 137 | `2/273` | exact lower-bound continuity |
| D | 139 | `1/138` | exact upper boundary |
| E | 5 | `17/72` | smallest in-scope arity |
| F | 6 | `31/165` | adjacent small-arity interior |

No sealed value or formula may be changed after outcomes are observed.  A
mismatch is a falsification, not a tuning opportunity.

## Primary experiment

- Implement exact rational forward propagation under the corrected fixed-`q`
  cap and strict continuation rule.
- Compute the adaptive value and every fixed-budget value directly.
- Exhaustively check lower boundary, three strict interior prices, and upper
  boundary for every `5<=m<=140`.
- Verify the two-state stopping set, both hypergeometric state masses, the
  exact gap formula, the best-fixed-budget identity, and all boundary orderings.
- Emit exact raw fractions, state/action counts, sealed outcomes, and
  deterministic SHA-256 commitments.

## Independent audit

Use a zero-primary-import implementation based on finite backward Bellman
recursion and independently generated transition rows.  Reconstruct the
adaptive value, all fixed values, the two state masses, the stopped-state set,
and every sealed outcome.  Optimized execution must retain all checks; Python
`assert` is forbidden in the independent checker.

## Decision rule

- **Pass:** every exact grid and sealed identity holds independently.
- **Falsify:** preserve the first mismatch and narrow or kill the theorem.
- **No claim:** infrastructure/persistence failure without a mathematical
  outcome.

## Claim boundary

This experiment is limited to the height-two fixed-`q` quotient, exact support
observation, unit discovery reward, positive linear price, rational
expectation, and `m>=5`.  It does not establish a global formula beyond
`C_m`, practical materiality, noisy observation, higher-height behavior, or
external empirical performance.  The hypergeometric identities used to
evaluate state masses are classical; novelty is not claimed for them alone.
