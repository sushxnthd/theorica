# Exact adaptive support-discovery stopping policy

Date: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Corrected frozen protocol:
`5b6042b37cd242a90675744351fc7158c08ec0a7`

Preserved falsification:
`524992d25c0f4410b9febc5c59de31b37ce10b4b`

## Theorem

In the proved height-two Polya support process, let state `(n,r)` have next
new-type probability

`p(n,r)=(m-r)/(m+n)`.

A new type earns value `v>0`, a draw costs `c>=0`, and
`eta=c/v`.  For every **positive** price, the globally optimal adaptive
stopping policy is

- continue exactly when `p(n,r)>eta`;
- stop exactly when `p(n,r)<eta`;
- at equality, both stopping now and taking exactly one final draw then
  stopping are optimal; every rule taking a second draw with positive
  probability is strictly worse.

For `eta=0`, continue until full support.  At full support all stopping and
continuation rules tie because both future reward and cost are zero.

The policy is executable by the integer comparison

`eta=a/b:  b*(m-r) ? a*(m+n)`.

## Proof

After a stay, the discovery probability is `(m-r)/(m+n+1)`; after a
discovery it is `(m-r-1)/(m+n+1)`.  Both are strictly below the current
probability unless support is already full.  Thus, for any continuation policy
making `T` future draws, each attempted draw has conditional success
probability at most the current `p`.  Expected future discoveries are at
most `p E[T]`, and expected incremental utility is at most
`(v p-c)E[T]`.

If `p<eta`, every nonempty continuation is worse than stopping.  If
`p=eta>0`, one draw has zero expected increment and every possible second
draw has strictly negative conditional increment.  If `p>eta`, taking one
draw and then stopping has positive expected increment.  These three cases
give the threshold globally, without a finite-horizon approximation.

## Preserved protocol correction

The first frozen protocol incorrectly applied the positive-price tie
uniqueness statement at `eta=0`.  At full support, `p=eta=0`, so arbitrary
extra draws tie.  The counterexample was found before opening any sealed
output, committed unchanged, and the corrected theorem was refrozen.  No
sealed family had zero price.

## Prospectively sealed unseen families

All frozen state actions matched both exact implementations.

| case | `q` | price | frozen state | result |
|---|---:|---:|---:|---|
| A | 98 | `1/4` | `(0,0)`; `(40,30)` | continue; stop |
| B | 102 | `3/2` | `(0,0)` | stop |
| C | 106 | `2/5` | `(20,10)`; `(40,20)` | continue; stop |
| D | 110 | `12/17` | `(13,7)` | exact stop/one-draw tie |

The independently computed start-policy consequences were:

| case | adaptive value | best fixed value | adaptive gain | expected draws | max draws |
|---|---:|---:|---:|---:|---:|
| A | 12.5642247523 | 12.5025773196 | 0.0616474327 | 48.9989301950 | 143 |
| B | 0 | 0 | 0 | 0 | 0 |
| C | 7.4279502937 | 7.3951807229 | 0.0327695708 | 31.0304674252 | 77 |
| D | 1.5482852182 | 1.5429864253 | 0.0052987929 | 11.0500935512 | 22 |

These decimals are display-only.  The result JSON stores every value as an
exact numerator/denominator pair.

## Independent verification

- Primary forward rational propagation checked 1,016,441 reachable
  positive-price states, 660 exact start values, 3,207 exact tie states, and
  111,687 zero-price boundary states through `q=120`.
- An independently written, zero-production-import backward rational Bellman
  recursion checked 1,001,339 states and reproduced every sealed action and
  value.
- Adaptive value was never below the exact best fixed-budget value in 660
  tested settings and was strictly larger in 478.
- Four targeted regression functions passed when executed directly under
  Python.  Exact-head hosted repository CI is pending.

## Executable consequence

THEORICA can now choose after every observed support transition rather than
precommitting a budget.  The planner emits a proof certificate containing the
state, exact discovery probability, integer threshold comparison, and all
optimal actions.  It preserves ties instead of imposing an arbitrary action.

## Fixed-q scope correction (2026-12-02 UTC)

The conditional height-two catalogue has central mass `T=m-n`, so the
proved coupling represents one fixed `q=2m` quotient only for
`0<=n<=m`. This report optimized the same transition law beyond `m`.
Those calculations remain exact for an abstract unbounded Polya extension,
but paths after `n=m` are not fixed-q height-two policies. The preserved
correction protocol is
`1c116016cd0b87f558e7931f9e47c70a1a349d3f`; the corrected theorem imposes
mandatory stopping at `n=m` and has sharp horizon
`min(m,H_infinity)`.

## Claim boundary

Optimal stopping and monotone one-step reward arguments are classical.  The
bounded contribution is the exact height-two algebraic specialization inside
the proved query-policy quotient, its constant-space integer action rule, the
preserved zero-price counterexample, prospective unseen-state validation, and
independent Bellman audit.  The result assumes risk-neutral linear reward and
cost with exact support observation; it does not cover noisy observations,
risk-sensitive objectives, finite exogenous horizons, or higher height.
