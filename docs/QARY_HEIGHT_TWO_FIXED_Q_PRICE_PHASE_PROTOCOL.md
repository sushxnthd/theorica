# Frozen protocol: fixed-q adaptive price phase law

Date frozen: 2026-12-03 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent fixed-q correction:
`b90eaf27ab06d378d9772d7499085bd3493283c1`

## Decision problem

Let `q=2m` with `m>=2`.  In the proved height-two conditional
catalogue, state `(n,r)` has `0<=n<=m`, and one more draw discovers a new
child type with probability

`p(n,r)=(m-r)/(m+n)`.

A discovery earns unit value and every draw costs a reduced positive price
`eta=a/b`.  The planner observes support exactly, may stop after every draw,
and must stop at `n=m`.

The corrected parent theorem continues exactly when `p(n,r)>eta`, stops on
strict reversal, permits either action on equality, and has fixed-q horizon
`min(m,H_infinity)`.

## Prospectively frozen two-boundary theorem

Define

`L_m=1/(2m-1)` and `U_m=(m-1)/(2m)`.

The following phase law is frozen before opening any new-family output.

1. **Full-budget phase:** if `0<eta<=L_m`, an optimal policy draws to
   `n=m` on every path (choosing the draw action at the single boundary tie
   when `eta=L_m`).  Its value equals the fixed-budget value at `n=m`, so
   adaptive gain over the best fixed budget is zero.
2. **Strict adaptive cap phase:** if `L_m<eta<U_m`, the hard cap binds on a
   positive-probability repeated-first-type path, while a positive-probability
   all-distinct path stops strictly before the cap.  The optimal adaptive
   value is strictly greater than the value of every fixed budget
   `n in {0,...,m}`.
3. **Extension-exact phase:** if `eta>=U_m`, the abstract unbounded Pólya
   optimum stops by `n=m`, so the capped and unbounded-extension values are
   equal.  If `eta<U_m`, the extension value is strictly larger because a
   reachable capped terminal state has strictly positive continuation value
   in the extension.
4. The immediate-stop boundary `eta>=1` remains unchanged.

Thus `L_m` is the exact onset of useful state dependence within the
cap-binding regime, and `U_m` is the exact scope-sensitivity boundary for
the previously corrected unbounded extension.

## Proof obligations

- Prove that the minimum discovery probability over all reachable states with
  `n<m` is `p(m-1,m-1)=L_m`.
- Prove `H_infinity>m iff eta<U_m`, using
  `ceil(x)>m iff x>m`.
- Exhibit the positive-probability repeated-first and all-distinct paths.
- For every fixed budget `k<m`, show strict regret on the repeated-first
  path in the middle phase; for `k=m`, show strict regret on the
  all-distinct path.
- Check exact values with independent hypergeometric-row, forward-mass, and
  finite Bellman implementations.

## Prospectively sealed unseen families

No value, gain, correction magnitude, state count, or digest for these cases
is opened before this protocol is durable.

| case | q | m | price | frozen regime | frozen horizon relation |
|---|---:|---:|---:|---|---|
| A | 142 | 71 | `1/141` | lower-boundary full budget | capped `m`; extension longer |
| B | 146 | 73 | `1/144` | strict adaptive cap | capped `m`; extension longer |
| C | 152 | 76 | `37/76` | strict adaptive cap near upper boundary | capped `m`; extension longer |
| D | 148 | 74 | `73/148` | exact upper boundary | capped equals extension at `m` |
| E | 150 | 75 | `1/2` | extension exact above upper boundary | extension stops before `m` |

## Exhaustive falsification grid

For every `2<=m<=80`, evaluate the two exact boundaries, rational points on
both sides, and the standing price grid.  Falsification includes:

- any mismatch between the predicted phase and exact horizon/value behavior;
- any positive adaptive gain at or below `L_m`;
- any non-strict gain over a fixed budget in the open middle phase;
- any capped/extension mismatch at or above `U_m`;
- any missing strict capped/extension gap below `U_m`; or
- any disagreement among row sums, forward propagation, and Bellman recursion.

## Claim boundary

This theorem is bounded to the fixed-`q` height-two quotient, exact support
observation, positive linear price, constant discovery value, and risk-neutral
expectation.  It does not cover noisy support, nonlinear or risk-sensitive
utility, higher height, unknown `q`, or external empirical performance.
The unbounded process remains an abstract Pólya extension, not a fixed-`q`
policy after `n=m`.
