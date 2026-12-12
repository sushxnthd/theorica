# Frozen protocol: exact eighth adaptivity chamber

Date frozen: 2026-12-04 UTC

Parent durable result:
`0b5342466f4241ebcdf4d4eace8372baf092b560`.

This protocol is committed before executing the eighth-chamber sweep or
opening any sealed cases.

## Prospective theorem

For `q=2m`, `m>=10`, define

```text
L_m = 1/(2m-1),       T_m = 2/(2m-1),
C_m = 1/(m-1),        U_m = 3/(2m-1),
V_m = 3/(2m-2),       W_m = 3/(2m-3),
A_m = 4/(2m-1),       B_m = 4/(2m-2),
Q_m = 4/(2m-3),       F_m = m/(2(2m-1)),
D_m = binom(2m-2,m-1).
```

The frozen endpoint prediction is

```text
A_m < B_m < Q_m < F_m.
```

Throughout `B_m<=eta<=Q_m`, the unique best fixed budget is predicted to
remain `m`, and the adaptive advantage is predicted to equal the prior
seven-hinge law plus

```text
[m(m-1)(m-2)(m-3)^2(m-4)/(24D_m)](eta-B_m).
```

The new coefficient must be checked both by exact enumeration and by the
closed occupancy mass

```text
P(R_(m-2)=m-4)
 = binom(m,m-4) binom(m-3,m-5) / binom(2m-3,m-2)
 = m(m-1)(m-2)(m-3)^2(m-4)/(24D_m).
```

At `B_m`, state `(m-2,m-4)` must tie. Above `B_m`, it must be the only
newly negative state. At `Q_m`, state `(m-3,m-4)` must tie and provide the
sharp upper boundary.

The lower scope is intentionally `m>=10`. At `m=9`, the fixed-policy
marginal `F_m=9/34` lies strictly between `B_m=1/4` and `Q_m=4/15`.
Therefore the state-defined eighth chamber is cut by a fixed-budget tie and
the unique-budget theorem cannot extend across the whole interval.

## Frozen exhaustive grid

For every integer `m=10,...,168`, evaluate five exact rational prices

```text
B_m + k(Q_m-B_m)/4,  k=0,1,2,3,4.
```

For every setting require:

1. the exact endpoint order;
2. unique best fixed budget `m`;
3. exact equality of the forward Bellman value and the eight-hinge formula;
4. the predicted negative-state and endpoint-tie signatures; and
5. the exact eighth occupancy mass.

## Sealed cases

These cases are not to be executed until the protocol commit is durable:

| Case | `m` | Frozen price |
|---|---:|---|
| A | 173 | `B_m+(Q_m-B_m)/3` |
| B | 179 | `B_m+2(Q_m-B_m)/3` |
| C | 181 | `B_m` |
| D | 191 | `Q_m` |
| E | 10 | `Q_m` |

The required excluded-scope control is `m=9, eta=F_m=9/34`. It must expose
the fixed-budget tie `[8,9]`, satisfy `B_m<F_m<Q_m`, and remain outside the
theorem scope.

## Independent check

The audit must import no production or primary checker code. It must
reconstruct transition rows recursively, solve the stopped process by
backward Bellman recursion, regenerate every grid and sealed entry, verify
the exact occupancy coefficient independently, and reproduce the `m=9`
fixed-budget collision. Normal and `python -O` audit artifacts must be
byte-identical.

## Falsification rules

The theorem is rejected or narrowed if any endpoint order, fixed-budget
identity, gap equality, mass identity, state signature, sealed case, or
independent reconstruction fails. Failed settings and counterexamples are
preserved. No ninth chamber, noisy-support, higher-height, empirical
materiality, or standalone novelty claim is authorized by this protocol.
