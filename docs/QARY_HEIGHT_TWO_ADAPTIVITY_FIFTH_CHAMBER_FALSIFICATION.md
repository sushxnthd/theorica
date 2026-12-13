# Fifth-chamber protocol falsification

Date: 2026-12-03 UTC

Frozen protocol: `1e16e41148d22d99a30b14778fd735ee76f94bb2`

## Counterexample

The frozen theorem required the strict endpoint ordering

```text
U < V < W < A < F
```

for every `m>=8`, where

```text
A = 4/(2m-1),       F = m/(2(2m-1)).
```

At the first allowed arity, `m=8`, these thresholds collide exactly:

```text
A = 4/15 = F.
```

Therefore the prospectively frozen theorem is false as written.  The primary
sweep was stopped before outcome enumeration, and the failure is retained
without changing the frozen protocol or discarding the boundary case.

## Scientific consequence

The collision does not enter the proposed fifth interval because
`W=3/13<4/15`.  It instead reveals a codimension-one equality at `m=8`
between the next adaptive state threshold and the first fixed-policy
marginal.  A corrected theorem must state `A<=F`, with equality exactly at
`m=8`, and must independently re-test the fifth-chamber formula rather than
retroactively treating this run as a pass.
