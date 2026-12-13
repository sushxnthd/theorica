# Frozen protocol: exact sixth adaptivity chamber

Date frozen: 2026-12-04 UTC

Parent evidence head: `f0621de80a862946057c612953adacf93fda723d`

## Question

For the proved height-two Polya support process with even arity `q=2m`,
does the adaptive-versus-fixed gap acquire a sixth exact linear hinge when
the all-distinct state `(m-3,m-3)` becomes unprofitable, and is the next
final-time support threshold the sharp boundary?

## Prospectively frozen theorem

For `m>=9`, define

```text
L = 1/(2m-1),       T = 2/(2m-1),
C = 1/(m-1),        U = 3/(2m-1),
V = 3/(2m-2),       W = 3/(2m-3),
A = 4/(2m-1),       F = m/(2(2m-1)),
D = binom(2m-2,m-1).
```

The endpoint order is predicted to be `V<W<A<F`. For every `W<=eta<=A`,
budget `m` is predicted to remain the unique best fixed budget, and the
adaptive advantage is predicted to equal

```text
(m/D)(eta-L)
+ (m(m-1)(m-2)/(2D))(eta-T)
+ (m(m-1)/D)(eta-C)
+ (m(m-1)(m-2)^2(m-3)/(12D))(eta-U)
+ (m(m-1)(m-2)(m-3)/(3D))(eta-V)
+ (m(m-1)(2m-3)/(3D))(eta-W).
```

The new coefficient is frozen as the exact mass

```text
P(R_(m-3)=m-3)
 = binom(m,m-3) / binom(2m-4,m-3)
 = m(m-1)(2m-3)/(3D).
```

At `eta=W`, state `(m-3,m-3)` must tie; strictly above `W` it must be the
only newly negative state. At `eta=A`, state `(m-1,m-4)` must tie, proving
the sharp upper boundary. No earlier-level support-`m-4` state or fixed-policy
marginal may bind in this chamber.

The case `m=8` is prospectively excluded from the unique-fixed-budget theorem:
its upper state threshold `A=4/15` equals its fixed `m` versus `m-1`
breakpoint `F=4/15`, so the upper endpoint cannot retain a unique fixed
budget. It remains a frozen scope sentinel rather than being discarded.

## Frozen primary sweep

- every integer `9<=m<=167`;
- five equally spaced rational prices from `W` through `A` for each `m`;
- exact rational forward propagation for the adaptive policy;
- exact enumeration of every fixed budget `0,...,m`; and
- exact state-signature and hinge-mass checks.

## Sealed unseen cases

The following cases are fixed before execution:

| case | m | price |
|---|---:|---|
| A | 173 | `W+(A-W)/3` |
| B | 179 | `W+2(A-W)/3` |
| C | 181 | `W` |
| D | 191 | `A` |
| E | 9 | `A` |
| F | 8 | `A` (excluded-scope collision sentinel) |

## Independent audit and falsification

A zero-primary-import checker must recompute adaptive value by finite Bellman
recursion and fixed values from independently generated transition rows. It
must run identically under normal and optimized Python and contain no
optimizable assertions.

The theorem is falsified by any failed endpoint ordering, changed unique
optimal fixed budget in scope, mismatch in the sixth coefficient or exact gap,
unexpected negative/tied state, primary/audit disagreement, non-deterministic
artifact, or sealed-case failure. The `m=8` sentinel must exhibit the frozen
fixed-budget tie at `A`; treating it as an in-scope pass is itself failure.
Negative results will be retained without retuning.

## Claim boundary

The experiment concerns exact support observation, unit discovery reward,
positive linear price, rational expectation, and the already proved
height-two fixed-`q` quotient. It does not test noisy support, higher height,
practical materiality, or novelty beyond this executable policy boundary.
