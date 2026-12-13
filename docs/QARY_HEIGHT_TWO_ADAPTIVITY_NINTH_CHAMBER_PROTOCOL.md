# Frozen protocol: exact ninth adaptivity chamber

Date frozen: 2026-12-10 UTC

Parent durable result:
`5ce1b31f3b7200fff647c189d5474824416f7783`.

This protocol is committed before executing the ninth-chamber sweep or opening
any sealed case.

## Prospective theorem

For `q=2m`, `m>=10`, define

```text
Q_m = 4/(2m-3),       R_m = 4/(2m-4),
S_m = 5/(2m-1),       F_m = m/(2(2m-1)),
D_m = binom(2m-2,m-1).
```

The frozen endpoint prediction is

```text
4/(2m-2) < Q_m < R_m < S_m <= F_m.
```

The last inequality is an equality only at `m=10` and is strict for `m>10`.

### Pre-outcome protocol correction

The first durable protocol commit `786952326626fb15639e069b21c84b7a374f150e`
incorrectly reversed `S_m` and `F_m`. The error was found by symbolic endpoint
comparison before any exhaustive-grid or sealed-case execution. It does not
change the frozen chamber `Q_m<=eta<=R_m`, hinge coefficient, state signatures,
or fixed-budget prediction because `R_m<F_m` still holds for every `m>=10`.
The original prediction remains preserved in Git history rather than being
silently rewritten after outcomes.

Throughout `Q_m<=eta<=R_m`, the unique best fixed budget is predicted to
remain `m`, and the adaptive advantage is predicted to equal the proved
eight-hinge law plus

```text
[m(m-1)(m-3)(m-4)(2m-3)/(12D_m)](eta-Q_m).
```

The new coefficient must be checked both by exact enumeration and by the
closed occupancy mass

```text
P(R_(m-3)=m-4)
 = binom(m,m-4) binom(m-4,m-5) / binom(2m-4,m-3)
 = m(m-1)(m-3)(m-4)(2m-3)/(12D_m).
```

At `Q_m`, state `(m-3,m-4)` must tie. Above `Q_m`, it must be the only newly
negative state. At `R_m`, state `(m-4,m-4)` must tie and provide the sharp
upper boundary.

The lower scope is intentionally `m>=10`. At `m=9`, the fixed-policy marginal
`F_m=9/34` lies below `Q_m=4/15`; budget 8 is predicted to be uniquely optimal
at both ninth-chamber endpoints. This must be preserved as the sharp
excluded-scope comparator-change control.

## Frozen exhaustive grid

For every integer `m=10,...,160`, evaluate five exact rational prices

```text
Q_m + k(R_m-Q_m)/4,  k=0,1,2,3,4.
```

For every setting require:

1. the exact endpoint order;
2. unique best fixed budget `m`;
3. exact equality of the forward Bellman value and the nine-hinge formula;
4. the predicted negative-state and endpoint-tie signatures; and
5. the exact ninth occupancy mass.

## Sealed cases

These cases are not to be executed until the protocol commit is durable:

| Case | `m` | Frozen price |
|---|---:|---|
| A | 167 | `Q_m+(R_m-Q_m)/3` |
| B | 173 | `Q_m+2(R_m-Q_m)/3` |
| C | 181 | `Q_m` |
| D | 191 | `R_m` |
| E | 10 | `R_m` |

The required excluded-scope control is `m=9, eta=Q_m=4/15`. It must satisfy
`F_m<Q_m<R_m`, return unique best fixed budget `[8]`, and remain outside the
theorem scope.

## Independent check

The audit must import no production or primary checker code. It must
reconstruct transition rows recursively, solve the stopped process by backward
Bellman recursion, regenerate every grid and sealed entry, verify the exact
occupancy coefficient independently, and reproduce the `m=9` comparator
change. Normal and `python -O` audit artifacts must be byte-identical.

## Falsification rules

The theorem is rejected or narrowed if any endpoint order, fixed-budget
identity, gap equality, mass identity, state signature, sealed case, or
independent reconstruction fails. Failed settings and counterexamples are
preserved. No tenth chamber, noisy-support, higher-height, empirical
materiality, or standalone novelty claim is authorized by this protocol.
