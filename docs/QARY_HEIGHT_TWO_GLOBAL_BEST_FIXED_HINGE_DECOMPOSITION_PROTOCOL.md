# Frozen protocol: global best-fixed hinge decomposition

Date frozen: 2026-12-10 UTC

Parent durable result:
`28bec5caf29d76c184163f7304eddfa8ca8261da`.

This protocol is committed before executing the global price sweep or opening
any sealed case. It tests whether the preceding hinge-sum theorem can be
extended past its sharp `F_m` comparator boundary without retaining the
maximal fixed budget as the reference policy.

## Prospective theorem

Let `q=2m`, `m>=2`, and let `R_n` be the occupied-support state after `n`
queries. Define

```text
pi(m,n,r) = binom(m,r) binom(n-1,r-1) / binom(m+n-1,n),  n>0,
pi(m,0,0) = 1,
p(m,n,r)  = (m-r)/(m+n),
d(m,j)    = m(m-1)/[(m+j-1)(m+j-2)],  1<=j<=m.
```

For every exact rational price `eta>=0`, let

```text
k = number of j in {1,...,m} for which d(m,j)>eta.
```

The best fixed budget is predicted to be uniquely `k`, except when
`eta=d(m,k+1)`, when budgets `k` and `k+1` tie. This convention includes the
endpoint tie `{0,1}` at `eta=1` and the maximal-budget tie `{m-1,m}` at
`eta=d(m,m)=m/[2(2m-1)]`.

For either optimal tied budget, the exact adaptive advantage over the best
fixed policy is predicted to be the two-sided hinge decomposition

```text
G_m(eta;k)
  = sum_{n<k}   sum_r pi(m,n,r) [eta-p(m,n,r)]_+
  + sum_{n>=k}  sum_r pi(m,n,r) [p(m,n,r)-eta]_+.
```

The two expressions obtained from adjacent tied budgets must be identical.
The optimal executable adaptive policy is globally myopic: continue exactly
when the current discovery probability is strictly greater than `eta`; ties
stop. Its value is

```text
A_m(eta) = sum_{n=0}^{m-1} sum_r pi(m,n,r) [p(m,n,r)-eta]_+.
```

The proof obligation has four independent parts:

1. Both successors of every state have strictly smaller discovery
   probability, so the first nonpositive marginal is an absorbing stopping
   certificate.
2. The fixed-policy increments are `d(m,j)-eta` and strictly decrease with
   `j`, giving the exact budget and tie rule over the full nonnegative price
   axis.
3. Splitting the full reference path at an optimal fixed cutoff `k` converts
   the adaptive-minus-fixed difference into the stated two-sided hinge sum.
4. At a fixed-budget tie, the two decompositions differ only by
   `E[p(m,k,R_k)-eta]=0`, so they agree exactly.

This theorem must recover the preceding one-sided hinge sum for
`0<=eta<=m/[2(2m-1)]` and must remove its above-boundary refusal rather than
silently changing the comparator.

## Frozen exhaustive grid

For each integer `m=2,...,48`, form the union of:

- every distinct reachable state threshold `p(m,n,r)` in `[0,1]`;
- every fixed-budget threshold `d(m,j)`;
- endpoints `0` and `1`; and
- every midpoint between consecutive ordered thresholds.

Evaluate every resulting price, plus `3/2`. This covers every adaptive-policy
and fixed-comparator chamber in the tested small and medium arities, together
with the stop-immediately region.

For every integer `m=49,...,128`, evaluate

```text
0,
d(m,m),
[d(m,m-1)+d(m,m)]/2,
d(m,ceil(m/2)),
[d(m,ceil(m/2))+d(m,ceil(m/2)+1)]/2,
d(m,2),
1,
3/2.
```

Duplicates are removed. For every setting require exact equality among:

1. forward stopped-state propagation;
2. backward Bellman recursion;
3. direct enumeration of every fixed budget;
4. the closed adaptive positive-part value;
5. the two-sided hinge decomposition for every optimal fixed budget; and
6. the predicted comparator budget/tie rule.

The complete preceding global hinge grid must be explicitly recovered.

## Sealed cases

These cases are not to be executed until this protocol commit is durable:

| Case | `m` | Frozen price | Required comparator |
|---|---:|---|---|
| A | 131 | `d(m,7)` | tie `{6,7}` |
| B | 137 | `[d(m,23)+d(m,24)]/2` | unique `23` |
| C | 149 | `p(m,80,75)` | prediction derived only after opening |
| D | 163 | `1` | tie `{0,1}` |
| E | 197 | `201/200` | unique `0` |
| F | 2 | `d(m,2)` | tie `{1,2}` |

The required falsification control is `m=23, eta=-1/100`. It must be refused
as outside the nonnegative-price theorem rather than extrapolated.

## Independent check

The audit must import no primary or earlier checker. It must recursively build
the state distribution, solve the finite Bellman problem, enumerate all fixed
budgets, derive the comparator from the decrementing fixed marginals,
reconstruct both hinge sides, and reproduce every grid entry, sealed case,
tie identity, prior-theorem recovery, and negative-price refusal. Normal and
optimized Python audit artifacts must be byte-identical.

## Falsification rules

The theorem is rejected or narrowed if any support normalization, pathwise
monotonicity, Bellman equality, fixed-budget identity, comparator prediction,
hinge equality, tied-cutoff identity, prior-grid recovery, sealed case, or
independent reconstruction fails. Counterexamples and failed settings are
preserved. No noisy-support, higher-height, empirical-materiality, external
loss, or standalone novelty claim is authorized by this protocol.
