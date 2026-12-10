# Frozen protocol: global height-two adaptivity hinge sum

Date frozen: 2026-12-10 UTC

Parent durable result:
`7ba4e78d753ecbbf0378a8beb323ed7cd49f0b54`.

This protocol is committed before executing the global sweep or opening any
sealed case. It replaces chamber-by-chamber extrapolation with one prospective
claim over the complete regime in which the maximal fixed budget remains an
optimal comparator.

## Prospective theorem

Let `q=2m`, `m>=2`, and let `R_n` be the occupied-support state after `n`
queries. Define

```text
pi(m,n,r) = binom(m,r) binom(n-1,r-1) / binom(m+n-1,n),  n>0,
pi(m,0,0) = 1,
p(m,n,r)  = (m-r)/(m+n),
F_m       = m/[2(2m-1)].
```

For every exact rational price `0<=eta<=F_m`, the adaptive advantage over the
best fixed policy is predicted to be the single global hinge sum

```text
G_m(eta) = sum_{n=0}^{m-1} sum_r pi(m,n,r) [eta-p(m,n,r)]_+.
```

Equivalently, the exact optimal adaptive value is the fixed-`m` value plus
`G_m(eta)`. The executable policy is: continue exactly while the current
discovery probability is strictly greater than `eta`; ties stop. For
`eta<F_m`, fixed budget `m` must be uniquely optimal. At `eta=F_m`, fixed
budgets `m-1` and `m` must tie and no other fixed budget may be optimal.

The proof obligation has three independent parts:

1. Along every transition, `p(m,n,r)` strictly decreases, so the first
   nonpositive net marginal is an absorbing stopping certificate.
2. The fixed-policy marginal
   `V_n-V_(n-1)=m(m-1)/[(m+n-1)(m+n-2)]-eta` decreases in `n`, yielding the
   sharp comparator boundary `F_m`.
3. Under the full `m`-query reference process, pathwise monotonicity converts
   the saved negative suffix into the stated positive-part expectation.

No formula is authorized for the adaptive advantage over the *best* fixed
policy above `F_m`; crossing the boundary must return a comparator-change
refusal, not an extrapolation.

## Frozen exhaustive grid

For each integer `m=2,...,40`, enumerate every distinct reachable threshold
`p(m,n,r)` in `[0,F_m]`. Evaluate every threshold, every midpoint between
consecutive thresholds after adjoining `0` and `F_m`, and both endpoints.
This must cover every linearity chamber in the tested small/medium arities.

For every integer `m=41,...,128`, evaluate the six prices

```text
0, F_m/7, 2F_m/5, F_m/2, 3F_m/4, F_m.
```

For every setting require exact equality among:

1. forward stopped-state propagation;
2. the global hinge sum;
3. the best fixed comparator plus the predicted gap; and
4. a separately evaluated threshold/signature description.

The first nine previously proved chamber formulas must be recovered exactly
where their domains overlap this global theorem.

## Sealed cases

These cases are not to be executed until this protocol commit is durable:

| Case | `m` | Frozen price |
|---|---:|---|
| A | 131 | `13F_m/29` |
| B | 137 | `17F_m/31` |
| C | 149 | `F_m` |
| D | 163 | `5F_m/11` |
| E | 197 | `23F_m/47` |
| F | 2 | `F_m` |

The required out-of-scope control is `m=23, eta=F_m+1/[100(2m-1)]`. It must
show that budget `m` is no longer optimal and classify the global best-fixed
comparison as refused above the sharp boundary.

## Independent check

The audit must import no primary or earlier chamber checker. It must construct
transition probabilities recursively, solve the finite stopping problem by
backward Bellman recursion, enumerate every fixed budget, reconstruct the
hinge sum from the closed support law, and reproduce every grid, sealed case,
endpoint tie, and out-of-scope refusal. Normal and optimized Python audit
artifacts must be byte-identical.

## Falsification rules

The theorem is rejected or narrowed if any pathwise monotonicity check,
support normalization, Bellman equality, hinge equality, fixed-budget
identity, prior-chamber recovery, sealed case, endpoint tie, refusal, or
independent reconstruction fails. Counterexamples and failed settings are
preserved. No noisy-support, higher-height, empirical-materiality, or
standalone novelty claim is authorized by this protocol.
