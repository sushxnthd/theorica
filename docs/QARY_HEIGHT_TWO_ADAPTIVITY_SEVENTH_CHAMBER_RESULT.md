# Exact seventh adaptivity chamber

Date: 2026-12-04 UTC

Frozen protocol: `9c75e4b3f822906bb08d559d38e17b8aba6fadbe`

## Theorem

For `q=2m`, `m>=9`, let

```text
L_m = 1/(2m-1),       T_m = 2/(2m-1),
C_m = 1/(m-1),        U_m = 3/(2m-1),
V_m = 3/(2m-2),       W_m = 3/(2m-3),
A_m = 4/(2m-1),       B_m = 4/(2m-2),
F_m = m/(2(2m-1)),    D_m = binom(2m-2,m-1).
```

The exact endpoint order is `W_m<A_m<B_m<F_m`. For every
`A_m<=eta<=B_m`, the unique best fixed budget remains `m`, while the
adaptive advantage is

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

The seventh coefficient is exactly

```text
P(R_(m-1)=m-4)
 = binom(m,m-4) binom(m-2,m-5) / D_m
 = m(m-1)(m-2)^2(m-3)^2(m-4)/(144D_m).
```

Thus the four-collision terminal state contributes the seventh linear hinge.
At `A_m` it ties; above `A_m` it is the only newly negative state. At `B_m`,
state `(m-2,m-4)` ties and invalidates the formula above the sharp endpoint.

## Proof certificate

The closed support-row law independently gives all seven stopped-state masses
at `(m-1,m-1)`, `(m-1,m-2)`, `(m-2,m-2)`, `(m-1,m-3)`, `(m-2,m-3)`,
`(m-3,m-3)`, and `(m-1,m-4)`. Summing
`mass*(eta-threshold)` gives the displayed gap. A backward Bellman recursion
and recursively generated transition rows reproduce it without importing the
forward implementation.

The next reachable threshold is `B_m=4/(2m-2)`, supplied by
`(m-2,m-4)`. The fixed `m` versus `m-1` breakpoint is `F_m`, and
`B_m<F_m` for every `m>=9`. Hence the state threshold binds first and the
fixed optimum remains unique for the full claimed scope.

## Sharp scope boundary

At `m=8`, `A_m=F_m=4/15`. The frozen excluded-scope sentinel returned
co-optimal fixed budgets `[7,8]`, so the unique-budget statement cannot be
extended to the preceding endpoint at that arity. This negative boundary is
preserved unchanged.

## Frozen unseen cases

All five in-scope sealed cases passed: two interior points at `m=173,179`,
the lower endpoint at `m=181`, the upper endpoint at `m=191`, and the first
in-scope upper endpoint at `m=9`. The excluded `m=8` sentinel also matched
exactly.

## Verification

Primary exact sweep:

- 795 grid settings over every `9<=m<=167`, plus five in-scope sealed cases;
- 3,944,179 exact forward states and action comparisons;
- 71,493 fixed-budget values;
- grid SHA-256
  `ae91f85c6f5435653d8bcc2ac7731e348601b806cbc7b165eb7a8be11b9dff8b`.

Independent zero-primary-import audit:

- all 800 in-scope entries reconstructed;
- 4,088,126 backward Bellman states;
- 4,017,433 recursive transition-row states;
- all five sealed cases and the excluded-scope collision reproduced;
- normal and `python -O` outputs byte-identical; and
- no optimizable assertions in either checker.

Five focused tests and the complete local suite passed **429/429**. Targeted
Ruff, Python compilation, and `git diff --check` passed.

- Full result SHA-256:
  `cf53bd6d90526c921217158189a085ac4945481b2865947ffe8f6b47f2412936`.
- Primary summary SHA-256:
  `920757fa60cd8efbad7f0078798a92eeee6b7cf8d7bccba3623d8a22af87f92d`.
- Independent audit SHA-256:
  `601cda0659b0844de08aba60826130f9787e74c0affefe47b8564894dafe1a48`.

## Executable consequence

For `(m,eta)` in the seventh chamber, a reasoning system can compute the exact
optimal adaptive advantage in constant time from one central binomial
coefficient, retain the unique fixed-budget comparator, and emit two sharp
certificates: `(m-2,m-4)` blocks extrapolation above `B_m`, while the `m=8`
collision blocks extrapolation of fixed-budget uniqueness below the stated
arity scope.

## Limitations

The theorem is confined to the proved height-two fixed-`q` quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=9`. It does not provide an eighth chamber, practical
large-arity materiality, noisy-support robustness, a higher-height result,
external mathematical review, or standalone novelty for the classical
occupancy mass identity.
