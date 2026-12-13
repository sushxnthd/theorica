# Exact sixth adaptivity chamber

Date: 2026-12-04 UTC

Frozen protocol: `35249084a48812d9a98e5bb95168d6978d033785`

## Theorem

For `q=2m`, `m>=9`, let

```text
L_m = 1/(2m-1),       T_m = 2/(2m-1),
C_m = 1/(m-1),        U_m = 3/(2m-1),
V_m = 3/(2m-2),       W_m = 3/(2m-3),
A_m = 4/(2m-1),       F_m = m/(2(2m-1)),
D_m = binom(2m-2,m-1).
```

The exact endpoint order is `V_m<W_m<A_m<F_m`. For every
`W_m<=eta<=A_m`, the unique best fixed budget remains `m`, while the
adaptive advantage is

```text
G_m(eta)
 = (m/D_m)(eta-L_m)
 + (m(m-1)(m-2)/(2D_m))(eta-T_m)
 + (m(m-1)/D_m)(eta-C_m)
 + (m(m-1)(m-2)^2(m-3)/(12D_m))(eta-U_m)
 + (m(m-1)(m-2)(m-3)/(3D_m))(eta-V_m)
 + (m(m-1)(2m-3)/(3D_m))(eta-W_m).
```

The sixth coefficient is exactly

```text
P(R_(m-3)=m-3)
 = binom(m,m-3)/binom(2m-4,m-3)
 = m(m-1)(2m-3)/(3D_m).
```

Thus the all-distinct state three draws before the horizon contributes the
sixth linear hinge. At `W_m` it ties; above `W_m` it is the only newly
negative state. At `A_m`, state `(m-1,m-4)` ties and invalidates the formula
above the sharp endpoint.

## Proof certificate

The recursive transition rows independently give the six stopped-state
masses at `(m-1,m-1)`, `(m-1,m-2)`, `(m-2,m-2)`, `(m-1,m-3)`,
`(m-2,m-3)`, and `(m-3,m-3)`. Summing
`mass*(eta-threshold)` gives the displayed gap. A backward Bellman recursion
reproduces it without importing the forward implementation.

The only next reachable threshold below the other support-`m-4` thresholds is
`A_m=4/(2m-1)`. The fixed `m` versus `m-1` breakpoint is `F_m`, and
`A_m<F_m` exactly when `m>8`. Hence the state threshold binds first and the
fixed optimum remains unique for the full claimed scope.

## Sharp scope boundary

At `m=8`, `A_m=F_m=4/15`. The frozen excluded-scope sentinel returned
co-optimal fixed budgets `[7,8]`, exactly falsifying any extension of the
unique-budget statement to that endpoint. The collision is preserved rather
than absorbed into the theorem.

## Frozen unseen cases

All five in-scope sealed cases passed: two interior points at `m=173,179`,
the lower endpoint at `m=181`, the upper endpoint at `m=191`, and the first
in-scope upper endpoint at `m=9`. The sixth sealed case was the required
`m=8` excluded-scope collision and also matched exactly.

## Verification

Primary exact sweep:

- 795 grid settings over every `9<=m<=167`, plus five in-scope sealed cases;
- 3,944,340 exact forward states and action comparisons;
- 71,493 fixed-budget values;
- grid SHA-256
  `5a0cb5c2dbba0d4890a48cc41d64d5a76e9f1e31ea7dc895558760fee8487e02`.

Independent zero-primary-import audit:

- all 800 in-scope entries reconstructed;
- 4,088,126 backward Bellman states;
- 4,017,433 recursive transition-row states;
- all five sealed cases and the excluded-scope collision reproduced;
- normal and `python -O` outputs byte-identical; and
- no optimizable assertions in either checker.

Four focused tests and the complete local suite passed **424/424**. Targeted
Ruff, Python compilation, and `git diff --check` passed.

- Full result SHA-256:
  `da72f37ebe0ef2f4da9a3971450291ea91ea0ed54ee4180203b13f8f9672d528`.
- Primary summary SHA-256:
  `7b8c5fab41a062b6484a99746a6f42a787e172d656b7a725b9a9d6657c6300ba`.
- Independent audit SHA-256:
  `e94a008d0462420037bcfa5ddd0c324fb4132dd1fe0a1bac8250aee38adb6712`.

## Executable consequence

For `(m,eta)` in the sixth chamber, a reasoning system can compute the exact
optimal adaptive advantage in constant time from one central binomial
coefficient, retain the unique fixed-budget comparator, and emit two sharp
certificates: `(m-1,m-4)` blocks extrapolation above `A_m`, while the `m=8`
collision blocks extrapolation of fixed-budget uniqueness below the stated
arity scope.

## Limitations

The theorem is confined to the proved height-two fixed-`q` quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=9`. It does not provide a seventh chamber, practical
large-arity materiality, noisy-support robustness, a higher-height result,
external mathematical review, or standalone novelty for the classical
occupancy mass identity.
