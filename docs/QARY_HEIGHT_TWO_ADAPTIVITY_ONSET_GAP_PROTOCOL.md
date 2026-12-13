# Frozen protocol: exact adaptivity-onset gap

Date frozen: 2026-12-03 UTC

Persistent branch:
`breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent durable head:
`52791e3ecd7f9ed6bc830ac565fd925a12a504bb`

## Question

The corrected fixed-q phase theorem proves a strict adaptive advantage for
`L_m < eta < U_m`, but its first sealed gain can be exponentially small.  Can
the first nonzero chamber be solved exactly, including the best fixed-budget
baseline, without Bellman or path enumeration?

## Frozen theorem candidate

Let `q=2m`, `m>=3`, and

`L_m = 1/(2m-1)`.

Define the first-chamber ceiling

`B_m = min(2/(2m-1), m/(2(2m-1)))`.

The two terms have distinct meanings.  The first is the next reachable
statewise discovery threshold after `L_m`; the second is the fixed-policy
marginal boundary between budgets `m-1` and `m`.

For every rational price `eta` with `L_m <= eta <= B_m`, freeze the prediction

`G_m(eta) = V_adaptive(eta) - max_{0<=n<=m} V_fixed,n(eta)`

`= m / C(2m-2,m-1) * (eta-L_m)`.

At `eta=L_m` this is zero.  Above `L_m`, the only strict policy improvement
over full budget is predicted to occur on the all-distinct state
`(m-1,m-1)`.  Its probability is predicted to be

`m / C(2m-2,m-1)`.

The prediction is intentionally bounded to the first chamber.  No formula is
asserted above `B_m`.

## Proof obligations

1. Prove that every reachable pre-cap state other than `(m-1,m-1)` has
   discovery probability at least `2/(2m-1)`.
2. Prove that budget `m` remains a best fixed budget exactly through the
   fixed marginal boundary `m/(2(2m-1))`.
3. Compute the all-distinct row probability independently from the closed
   support law.
4. Show that stopping on the all-distinct state changes conditional utility by
   exactly `eta-L_m` and that all other paths match full budget throughout the
   chamber.
5. Preserve the `m=3` ceiling switch and the `m=4` equality of the two ceiling
   mechanisms; do not silently replace `B_m` by `2/(2m-1)` for all `m`.

## Prospectively sealed unseen cases

The following exact cases are sealed before running either implementation.

| case | q | m | price | frozen prediction |
|---|---:|---:|---:|---|
| A | 166 | 83 | `1/110` | strict gap `83 / (330*C(164,82))` |
| B | 178 | 89 | `2/177` | upper state-threshold boundary; gap `89 / (177*C(176,88))` |
| C | 194 | 97 | `1/193` | exact lower boundary; zero gap |
| D | 202 | 101 | `1/200` | strict gap `101 / (40200*C(200,100))` |
| E | 6 | 3 | `3/10` | small-m fixed-marginal ceiling; gap `3/(10*C(4,2))` |
| F | 8 | 4 | `2/7` | coincident ceiling mechanisms; gap `4/(7*C(6,3))` |

Cases E and F are scope sentinels.  Any mismatch kills or reformulates the
candidate theorem; the larger cases may not be retuned.

## Primary experiment

- Implement exact rational forward propagation of the capped support chain.
- Compute the adaptive value under the corrected strict-continuation rule.
- Compute every fixed-budget value directly.
- Exhaustively test rational prices at the lower boundary, strict interior,
  and ceiling for every `3<=m<=120`.
- Check the closed formula and the identity of the best fixed budget.
- Emit raw exact fractions, counts, sealed outcomes, and deterministic SHA-256
  commitments.

## Independent audit

Use a zero-primary-import implementation based on finite backward Bellman
recursion plus an independently generated hypergeometric row.  It must compare
adaptive and all fixed values directly and reconstruct every sealed result.

## Decision rule

- **Pass:** all exact grid and sealed identities hold in both implementations.
- **Falsify:** preserve the first mismatch and narrow or kill the theorem.
- **No claim:** infrastructure or persistence failure without a mathematical
  result.

## Claim boundary

The experiment is limited to the proved height-two fixed-q quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=3`.  It does not establish a global gap formula above the
first chamber, practical materiality, noisy-support behavior, higher-height
behavior, or external empirical performance.
