# Corrected frozen protocol: exact adaptive support-discovery stopping policy

Date frozen: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Supersedes the falsified protocol at
`904c3eea5235de85674bd141ff945e9a7077df04`.

Preserved counterexample:
`docs/QARY_HEIGHT_TWO_ADAPTIVE_SUPPORT_STOPPING_PROTOCOL_FALSIFICATION.md`
(commit `524992d25c0f4410b9febc5c59de31b37ce10b4b`).

## Decision problem

In the proved height-two Polya support process, state `(n,r)` records
`n>=0` noncentral draws and `r` instantiated noncentral child types.  The
next draw discovers a new type with probability

`p(n,r) = (m-r)/(m+n)`

and otherwise preserves support.  A discovery earns value `v>0`; every
additional draw costs `c>=0`.  Past rewards and costs are sunk.  The planner
may stop after every observed transition and maximizes exact expected future
reward minus future cost over all history-dependent stopping rules.  Write
`eta=c/v`.

## Corrected prospectively frozen theorem

For every reachable state with `m>=2` and **positive** price `eta>0`:

- continue if `p(n,r) > eta`;
- stop if `p(n,r) < eta`;
- if `p(n,r) = eta`, both immediate stopping and exactly one final draw
  followed by stopping are optimal; every policy that takes a second draw with
  positive probability is strictly worse.

For zero price:

- if `r<m`, continuing until full support is optimal;
- if `r=m`, every stopping or continuation rule has the same value.

The positive-price state threshold is globally optimal over all adaptive
stopping policies, not merely a one-step heuristic.  It uses only the integer
comparison `q*(m-r) ? p*(m+n)` for `eta=p/q`.

## Proof route fixed before unseen evaluation

1. Under either transition, the next discovery probability strictly decreases
   unless support is already full: a stay maps `p` to
   `(m-r)/(m+n+1)`; a discovery maps it to
   `(m-r-1)/(m+n+1)`.
2. Every future attempted draw on every continuation path therefore has
   conditional discovery probability at most the current `p`.
3. For any policy making a random number `T` of future draws, expected
   future discoveries are at most `p E[T]`, so incremental utility is at
   most `(v p-c)E[T]`.
4. If `p<eta`, every nonempty continuation is worse.  If `p=eta>0`, one
   draw then stop ties, and any second draw made with positive probability is
   strictly worse because the probability has fallen.
5. If `p>eta`, one draw then stop has positive expected incremental utility.
6. At `eta=0`, discoveries have positive value and no cost until full
   support; after full support, every action has zero incremental value.
7. A zero-production-import finite-state Bellman recursion beyond the
   deterministic positive-price boundary must reproduce every action and exact
   value.

## Prospectively sealed unseen positive-price families

No start value, stopping distribution, fixed-budget comparison, or exhaustive
action table for these arities has been opened.

| case | `q` | price `eta` | prospectively frozen state/action |
|---|---:|---:|---|
| A | 98 | `1/4` | start `(0,0)`: continue; state `(40,30)`: stop |
| B | 102 | `3/2` | start `(0,0)`: stop |
| C | 106 | `2/5` | state `(20,10)`: continue; state `(40,20)`: stop |
| D | 110 | `12/17` | state `(13,7)`: exact tie |

Case D is constructed from `(55-7)/(55+13)=12/17`.  Immediate stop and one
final draw are predicted to tie there; every policy making a second draw with
positive probability is predicted worse.

## Independent verification

- Primary checker: exact integer threshold plus forward rational propagation
  under a canonical conservative tie-stop policy.
- Independent audit: backward Bellman recursion without importing the primary
  checker, using a horizon beyond the deterministic stopping boundary.
- Exhaustively compare threshold and Bellman action sets on every reachable
  state for `2<=m<=60` over strict and exact-tie positive prices.
- Check the zero-price boundary separately by proof identities.
- Compare adaptive value with exact direct maximization over every fixed
  budget; adaptive value must never be smaller.
- Preserve any additional equality or disagreement.

## Falsification and scope

Any positive-price Bellman disagreement, any path on which discovery
probability increases, any adaptive value below the best fixed-budget value,
or any sealed mismatch falsifies the corrected theorem.

The claim assumes the proved height-two Polya coupling, constant value per new
type, constant per-draw cost, exact support observation, and risk-neutral
expectation.  It is not variance-sensitive, finite-horizon,
noisy-observation, higher-height, or external-performance evidence.  Optimal
stopping and monotone one-step reward arguments are classical; the bounded
contribution is the exact algebraic specialization, integer policy, preserved
boundary counterexample, and prospective cross-arity validation inside this
query-policy quotient.
