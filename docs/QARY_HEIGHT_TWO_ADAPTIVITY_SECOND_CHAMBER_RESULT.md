# Exact second adaptivity chamber

Date: 2026-12-03 UTC

Parent theorem head:
`afef53c8d702e34490e6b290247c0e35c86623d8`

Frozen protocol commit:
`37f5e1c599a5671813fd7df46d60f0bc881385c0`

## Result

The prospectively frozen second-chamber theorem passed without retuning.

For `q=2m`, `m>=5`, define

```
L_m = 1/(2m-1),
T_m = 2/(2m-1),
C_m = 1/(m-1),
D_m = binom(2m-2,m-1).
```

For every `T_m <= eta <= C_m`, the best fixed budget is exactly `m`, and the
adaptive advantage is

```
G_m(eta)
  = (m/D_m)(eta-L_m)
    + (m(m-1)(m-2)/(2D_m))(eta-T_m).
```

The two coefficients are the exact probabilities of support `m-1` and
support `m-2` after `m-1` draws.  Thus the first breakpoint adds a second
linear contribution rather than changing the best fixed budget.

The upper endpoint is sharp for this formula's stopping signature.  At
`eta=C_m`, state `(n,r)=(m-2,m-2)` becomes a tie.  Above it, that earlier
state becomes strictly negative and a third contribution is required.

## Why this boundary is ordered

For every `m>=5`,

```
2/(2m-1) < 1/(m-1) < 3/(2m-1)
1/(m-1) < m/(2(2m-1)).
```

Therefore the earlier-level all-distinct state binds before either the next
same-level support state or the fixed-budget `m` versus `m-1` marginal.  This
is an executable next-breakpoint law, not an extrapolation from the first
chamber.

## Frozen unseen cases

All six sealed cases passed exactly:

| case | q | eta | exact gap | approximation |
|---|---:|---:|---:|---:|
| A | 254 | `505/63756` | `127/2850396124527843131761993306237835873942222252740668298465345127354232794508` | `4.46e-74` |
| B | 262 | `1043/135720` | `347/1282258261579273043271352081994106313028061429591675533761255789032162788201520` | `2.71e-76` |
| C | 274 | `2/273` | `1/730898958666142908341093285761637064942512775448782064262562889343276791655245956` | `1.37e-81` |
| D | 278 | `1/138` | `109/18206745643032516691590183467263800988226262481952574802223913700367596338894166350` | `5.99e-81` |
| E | 10 | `17/72` | `5/336` | `1.49e-2` |
| F | 12 | `31/165` | `13/3465` | `3.75e-3` |

Case C is the exact lower-bound continuity sentinel. Case D is the exact
upper-bound tie sentinel. Cases E and F protect the smallest in-scope arities.

## Verification

Primary exact sweep:

- 680 grid settings over every `5<=m<=140`, plus six sealed cases;
- 2,322,497 positive-mass forward states;
- 2,322,497 strict action comparisons;
- 50,531 fixed-budget values;
- 686 exact support rows; and
- deterministic grid SHA-256
  `860f10faf669822be354bb856a4b4d8d13489e1ff4e9acf3ce6ce84bae210eab`.

Independent zero-primary-import audit:

- all 686 entries reconstructed;
- 2,422,324 finite Bellman states;
- 2,371,793 independent action comparisons;
- 2,372,479 transition-row states; and
- normal and `python -O` executions produced byte-identical audit JSON.

Five focused regressions passed directly.  Primary result SHA-256:
`a2d68581d5128eafc79ca427a8197956a8e1160a8dbe64e12bbccd5c72446bf4`.
Independent audit SHA-256:
`1e92cafacbb131ae95d2ae177ae042dddc652715d8046246fe0a0f804ea3c128`.

## Product consequence

Given `(m,eta)` inside the second chamber, a reasoning system can compute the
optimal adaptive advantage in constant time from two binomial coefficients
and can certify that full budget `m` remains the strongest nonadaptive policy.
The endpoint `C_m` tells it exactly when that two-state certificate expires.

## Limitations

The result is confined to the proved height-two fixed-`q` quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=5`.  It does not provide the third chamber, practical
materiality at large arity, noisy-support robustness, a higher-height theorem,
or external empirical performance.  Hypergeometric state-mass identities are
classical and are not claimed as standalone novelty.  External mathematical
and novelty review remain open.
