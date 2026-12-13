# Frozen protocol: exact adaptive support-discovery stopping policy

Date frozen: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Decision problem

In the proved height-two Polya support process, state `(n,r)` records
`n>=0` noncentral draws and `r` instantiated noncentral child types.  The
next draw discovers a new type with probability

`p(n,r) = (m-r)/(m+n)`

and otherwise preserves the support.  A discovery earns value `v>0`; every
additional draw costs `c>=0`.  Past rewards and costs are sunk.  The planner
may stop after every observed transition and seeks to maximize exact expected
future reward minus future cost over all history-dependent stopping rules.

Write the dimensionless price as `eta=c/v`.

## Prospectively frozen theorem

For every reachable state with `m>=2`:

- continue if `p(n,r) > eta`;
- stop if `p(n,r) < eta`;
- if `p(n,r) = eta`, both immediate stopping and exactly one final draw
  followed by stopping are optimal; no policy taking two or more further draws
  can improve the value.

This state threshold is globally optimal over all adaptive stopping policies,
not merely a one-step heuristic.

The certificate uses only the integer comparison

`q*(m-r) ? p*(m+n)`

when `eta=p/q`, and therefore requires neither floating point nor
enumeration of conditional classes.

## Proof route fixed before unseen evaluation

1. Under either transition, the next discovery probability strictly decreases:
   a stay maps `p` to `(m-r)/(m+n+1)`, while a discovery maps it to
   `(m-r-1)/(m+n+1)`.
2. Therefore every future attempted draw on every continuation path has
   conditional discovery probability at most the current `p`.
3. For any policy making a random number `T` of future draws, optional
   sampling of the transition indicators gives expected future discoveries at
   most `p E[T]`.  Its incremental utility is at most
   `(v p-c)E[T]`.
4. If `p<eta`, every nonempty continuation is strictly worse than stopping.
   If `p=eta`, one draw then stop ties, and any policy that can make a second
   draw is strictly worse because the probability has already fallen.
5. If `p>eta`, one draw then stop has positive expected incremental utility,
   so stopping cannot be optimal.
6. A zero-production-import finite-state Bellman recursion with a horizon
   beyond the deterministic stopping boundary must reproduce every action and
   exact value.

## Prospectively sealed unseen families

No start value, stopping distribution, fixed-budget comparison, or exhaustive
action table for these arities is opened before this protocol is durable.

| case | `q` | price `eta` | prospectively frozen state/action |
|---|---:|---:|---|
| A | 98 | `1/4` | start `(0,0)`: continue; state `(40,30)`: stop |
| B | 102 | `3/2` | start `(0,0)`: stop |
| C | 106 | `2/5` | state `(20,10)`: continue; state `(40,20)`: stop |
| D | 110 | `12/17` | state `(13,7)`: exact tie |

Case D is constructed from the frozen state probability
`(55-7)/(55+13)=12/17`.  The prediction is that immediate stop and one final
draw are co-optimal there, while any policy allowing a second draw is worse.

## Independent verification

- Primary checker: exact integer threshold plus a forward rational
  distribution under the canonical conservative tie-stop policy.
- Independent audit: backward Bellman recursion written without importing the
  primary checker, with a horizon beyond the threshold's deterministic bound.
- Exhaustively compare threshold actions and Bellman-optimal action sets on
  every reachable state for `2<=m<=60` and a grid containing strict,
  zero-cost, over-unit-cost, and exact-tie prices.
- Compare the adaptive value with direct exact maximization over every fixed
  budget; adaptive value must never be smaller.
- Preserve all equalities and any state where the proposed threshold disagrees
  with Bellman recursion.

## Falsification and scope

Any reachable Bellman disagreement, any path on which the discovery
probability increases, any adaptive value below the best fixed-budget value,
or any sealed-state mismatch falsifies the theorem.

The claim assumes the proved height-two Polya coupling, a constant value for
each newly instantiated type, a constant per-draw cost, exact observation of
support, and risk-neutral expectation.  It is not a variance-sensitive,
finite-horizon, noisy-observation, higher-height, or external-performance
claim.  Optimal stopping and monotone one-step reward arguments are classical;
the bounded contribution sought here is the exact algebraic specialization,
integer executable policy, and prospective cross-arity falsification inside
this query-policy quotient.
