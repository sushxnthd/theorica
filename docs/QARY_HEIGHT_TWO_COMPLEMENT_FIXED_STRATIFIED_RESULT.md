# Exact central-multiplicity strata for reusable height-two classes

Date: 2026-11-29 UTC

Protocol: `b9e4447eaae7a7484604199f3ec129b35d7896ec`

## Result

Every prospectively frozen prediction passed. Let `q=2m` and choose a
complement-fixed height-two class uniformly. If `C` is the multiplicity of
the central height-one child type and `T=C/2`, then

`count(T=t) = C(2m-t-1,m-1)` for `0 <= t <= m`,

`P(T>=t) = C(2m-t,m) / C(2m,m)`,

`E[C] = 2m/(m+1)`, and

`Var(C) = 4m^2(2m+1) / ((m+1)^2(m+2))`.

For each fixed `t`, the remaining coordinates form a weak composition of
`m-t` into `m` parts. This gives a separate gap-free rank/unrank interval of
length `C(2m-t-1,m-1)`. Concatenating the intervals recovers the global
constructive image exactly, without rejection or overlap.

For every fixed `t`, the exact mass converges to `2^(-t-1)`. Thus `T`
converges to a geometric distribution with success probability `1/2`; the
central multiplicity `C=2T` has limiting mean 2 and variance 8.

## Sealed unseen families

| arity | fixed classes | central-half-multiplicity strata |
|---:|---:|---|
| 16 | 12,870 | `6435,3432,1716,792,330,120,36,8,1` |
| 18 | 48,620 | `24310,12870,6435,3003,1287,495,165,45,9,1` |
| 20 | 184,756 | `92378,48620,24310,11440,5005,2002,715,220,55,10,1` |

All 246,246 fixed classes were reconstructed twice. The primary
implementation used explicit local combinatorial unranking. The independent
checker imported no production code, enumerated combinations directly,
regenerated every local stream commitment, and matched the canonical global
shape-set commitment for each arity. Exact first and second moments also
matched independently.

## Proof

The existing bijection represents a fixed class by a weak composition
`y_0+...+y_m=m`, with central multiplicity `C=2y_m`. Conditioning on
`T=y_m=t` leaves a weak composition of `m-t` into `m` parts, counted by
stars and bars as `C(2m-t-1,m-1)`. Requiring `T>=t` and subtracting `t`
from the last part leaves a weak composition of `m-t` into `m+1` parts,
giving the tail count `C(2m-t,m)`. The exact moments follow by symmetry of a
uniform weak composition (equivalently the beta-binomial marginal).

For fixed `t`, dividing consecutive factorial products by `C(2m,m)` gives
`P(T=t) -> 2^(-t-1)`. The tail formula gives the equivalent convergence
`P(T>=t) -> 2^(-t)`.

## Executable consequence

Policy synthesis can now enumerate or sample a chosen central-multiplicity
stratum directly. This supports exact stratified experiments, balanced
coverage of rare high-central-multiplicity classes, and independent recovery
of a global rank from `(t, local_rank)`, without materializing ambient classes
or using rejection sampling.

## Claim boundary

The composition marginal, stars-and-bars counts, beta-binomial moments, and
geometric limit are classical and are not claimed as standalone novelty. The
bounded contribution is their exact executable integration with the
complete-tree query-policy quotient, frozen unseen-arity predictions, and a
zero-production-import audit. The theorem is height-two only and does not
establish minimax values or empirical performance.
