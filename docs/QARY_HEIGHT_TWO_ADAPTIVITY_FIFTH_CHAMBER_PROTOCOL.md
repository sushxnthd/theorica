# Frozen protocol: exact fifth adaptivity chamber

Date frozen: 2026-12-03 UTC

Parent evidence head: `87896b5b02454d40155715ea2b5edee422168367`

## Question

For the proved height-two Polya support process with even arity `q=2m`,
does the adaptive-versus-fixed gap acquire a fifth exact linear hinge after
state `(m-2,m-3)` becomes unprofitable, and is the next all-distinct state the
sharp boundary?

## Prospectively frozen theorem

For `m>=8`, define

```text
L = 1/(2m-1),       T = 2/(2m-1),
C = 1/(m-1),        U = 3/(2m-1),
V = 3/(2m-2),       W = 3/(2m-3),
A = 4/(2m-1),       F = m/(2(2m-1)),
D = binom(2m-2,m-1).
```

The endpoint order is predicted to be `U<V<W<A<F`.  For every
`V<=eta<=W`, budget `m` is predicted to remain the unique best fixed budget,
and the adaptive advantage is predicted to equal

```text
(m/D)(eta-L)
+ (m(m-1)(m-2)/(2D))(eta-T)
+ (m(m-1)/D)(eta-C)
+ (m(m-1)(m-2)^2(m-3)/(12D))(eta-U)
+ (m(m-1)(m-2)(m-3)/(3D))(eta-V).
```

The new coefficient is frozen as the exact mass
`P(R_(m-2)=m-3)`.  At `eta=V`, state `(m-2,m-3)` must tie; strictly above
`V` it must be the only newly negative state.  At `eta=W`, state
`(m-3,m-3)` must tie, proving the sharp upper boundary.  No fixed-policy
marginal or final-time support-`m-4` state may bind in this chamber.

The case `m=7` is prospectively excluded: its fixed `m` versus `m-1`
marginal `F=7/26` precedes `W=3/11`, so it cannot obey the same sharp-boundary
statement.

## Frozen primary sweep

- every integer `8<=m<=167`;
- five equally spaced rational prices from `V` through `W` for each `m`;
- exact rational forward propagation for the adaptive policy;
- exact enumeration of every fixed budget `0,...,m`; and
- exact state-signature and hinge-mass checks.

## Sealed unseen cases

The following cases are fixed before execution:

| case | m | price |
|---|---:|---|
| A | 173 | `V+(W-V)/3` |
| B | 179 | `V+2(W-V)/3` |
| C | 181 | `V` |
| D | 191 | `W` |
| E | 8 | `W` |
| F | 9 | `V+(W-V)/2` |

## Independent audit and falsification

A zero-primary-import checker must recompute adaptive value by finite Bellman
recursion and fixed values from independently generated transition rows.  It
must run identically under normal and optimized Python and contain no
optimizable assertions.

The theorem is falsified by any failed endpoint ordering, changed optimal
fixed budget, mismatch in the fifth coefficient or exact gap, unexpected
negative/tied state, primary/audit disagreement, non-deterministic artifact,
or sealed-case failure.  Negative results will be retained without retuning.

## Claim boundary

The experiment concerns exact support observation, unit discovery reward,
positive linear price, rational expectation, and the already proved
height-two fixed-`q` quotient.  It does not test noisy support, higher height,
practical materiality, or novelty beyond this executable policy boundary.
