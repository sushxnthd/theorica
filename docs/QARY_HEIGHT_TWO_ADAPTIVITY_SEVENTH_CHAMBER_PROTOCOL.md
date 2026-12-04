# Frozen protocol: exact seventh adaptivity chamber

Date frozen: 2026-12-04 UTC

Parent durable result:
`3fa9eef24eb2a29dd12144577e0f899e9fe21584`.

This protocol is committed before executing the seventh-chamber sweep or
opening any sealed cases.

## Prospective theorem

For `q=2m`, `m>=9`, define

```text
L_m = 1/(2m-1),       T_m = 2/(2m-1),
C_m = 1/(m-1),        U_m = 3/(2m-1),
V_m = 3/(2m-2),       W_m = 3/(2m-3),
A_m = 4/(2m-1),       B_m = 4/(2m-2),
F_m = m/(2(2m-1)),    D_m = binom(2m-2,m-1).
```

The frozen endpoint prediction is

```text
W_m < A_m < B_m < F_m.
```

Throughout `A_m<=eta<=B_m`, the unique best fixed budget is predicted to
remain `m`, and the adaptive advantage is predicted to equal

```text
G_m(eta)
 = (m/D_m)(eta-L_m)
 + (m(m-1)(m-2)/(2D_m))(eta-T_m)
 + (m(m-1)/D_m)(eta-C_m)
 + (m(m-1)(m-2)^2(m-3)/(12D_m))(eta-U_m)
 + (m(m-1)(m-2)(m-3)/(3D_m))(eta-V_m)
 + (m(m-1)(2m-3)/(3D_m))(eta-W_m)
 + (m(m-1)(m-2)^2(m-3)^2(m-4)/(144D_m))(eta-A_m).
```

The new coefficient must be checked both by exact enumeration and by the
closed occupancy mass

```text
P(R_(m-1)=m-4)
 = binom(m,m-4) binom(m-2,m-5) / binom(2m-2,m-1)
 = m(m-1)(m-2)^2(m-3)^2(m-4)/(144D_m).
```

At `A_m`, state `(m-1,m-4)` must tie.  Above `A_m`, it must be the
only newly negative state.  At `B_m`, state `(m-2,m-4)` must tie and
provide the sharp upper boundary.  Since `B_m<F_m` for every `m>=9`,
the state boundary, not the fixed-policy marginal, must bind first.

## Frozen exhaustive grid

For every integer `m=9,...,167`, evaluate five exact rational prices

```text
A_m + k(B_m-A_m)/4,  k=0,1,2,3,4.
```

For every setting require:

1. the exact endpoint order;
2. unique best fixed budget `m`;
3. exact equality of the forward Bellman value and the seven-hinge formula;
4. the predicted negative-state and endpoint-tie signatures; and
5. the exact seventh occupancy mass.

## Sealed cases

These cases are not to be executed until the protocol commit is durable:

| Case | `m` | Frozen price |
|---|---:|---|
| A | 173 | `A_m+(B_m-A_m)/3` |
| B | 179 | `A_m+2(B_m-A_m)/3` |
| C | 181 | `A_m` |
| D | 191 | `B_m` |
| E | 9 | `B_m` |

The required excluded-scope control is `m=8, eta=A_m=F_m=4/15`.
It must expose the fixed-budget tie `[7,8]`; any extension of the unique
budget statement to that endpoint is rejected.

## Independent check

The audit must import no production or primary checker code.  It must
reconstruct transition rows recursively, solve the stopped process by
backward Bellman recursion, regenerate every grid and sealed entry, verify
the exact occupancy coefficient independently, and reproduce the `m=8`
collision.  Normal and `python -O` audit artifacts must be byte-identical.

## Falsification rules

The theorem is rejected or narrowed if any endpoint order, fixed-budget
identity, gap equality, mass identity, state signature, sealed case, or
independent reconstruction fails.  Failed settings and counterexamples are
preserved.  No eighth chamber, noisy-support, higher-height, empirical
materiality, or standalone novelty claim is authorized by this protocol.
