# Frozen protocol: exact fourth adaptivity chamber

Date frozen: 2026-12-03 UTC

Parent evidence head: `9c75c6585c45c927edc14852099a53865bcc2c61`

## Question

For the proved height-two Polya support process with even arity `q=2m`,
does the adaptive-versus-fixed gap acquire a fourth exact linear hinge after
the final-time state `(m-1,m-3)` becomes unprofitable?

## Prospectively frozen theorem

For `m>=7`, define

```text
L = 1/(2m-1),       T = 2/(2m-1),
C = 1/(m-1),        U = 3/(2m-1),
V = 3/(2m-2),       F = m/(2(2m-1)),
D = binom(2m-2,m-1).
```

The endpoint order is predicted to be `C<U<V<F`.  For every
`U<=eta<=V`, budget `m` is predicted to remain the unique best fixed
budget, and the adaptive advantage is predicted to equal

```text
(m/D)(eta-L)
+ (m(m-1)(m-2)/(2D))(eta-T)
+ (m(m-1)/D)(eta-C)
+ (m(m-1)(m-2)^2(m-3)/(12D))(eta-U).
```

The new coefficient is frozen as the exact mass
`P(R_(m-1)=m-3)`.  At `eta=U`, state `(m-1,m-3)` must tie; strictly above
`U` it must be the only newly negative state.  At `eta=V`, the next state
`(m-2,m-3)` must tie, proving the sharp upper boundary.  No fixed-policy
marginal may bind in this chamber.

## Frozen primary sweep

- every integer `7<=m<=166`;
- five equally spaced rational prices from `U` through `V` for each `m`;
- exact rational forward propagation for the adaptive policy;
- exact enumeration of every fixed budget `0,...,m`; and
- exact state-signature and hinge-mass checks.

## Sealed unseen cases

The following cases are fixed before execution:

| case | m | price |
|---|---:|---|
| A | 167 | `U+(V-U)/3` |
| B | 173 | `U+2(V-U)/3` |
| C | 179 | `U` |
| D | 181 | `V` |
| E | 7 | `V` |
| F | 8 | `U+(V-U)/2` |

## Independent audit and falsification

A zero-primary-import checker must recompute adaptive value by finite Bellman
recursion and fixed values from independently generated transition rows.  It
must run identically under normal and optimized Python and contain no
optimizable assertions.

The theorem is falsified by any failed endpoint ordering, changed optimal
fixed budget, mismatch in the fourth coefficient or exact gap, unexpected
negative/tied state, primary/audit disagreement, non-deterministic artifact,
or sealed-case failure.  Negative results will be retained without retuning.

## Claim boundary

The experiment concerns exact support observation, unit discovery reward,
positive linear price, rational expectation, and the already proved
height-two fixed-`q` quotient.  It does not test noisy support, higher height,
practical materiality, or novelty beyond this executable policy boundary.
