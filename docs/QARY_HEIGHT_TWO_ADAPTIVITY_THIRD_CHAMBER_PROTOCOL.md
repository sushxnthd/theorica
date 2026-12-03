# Exact third adaptivity chamber — frozen protocol

Date frozen: 2026-12-03 UTC  
Parent evidence head: `bd5696210d8cdbb862cf6afb65188db4ea6b978e`  
Branch: `breakthrough-engine/additive-product-minimax-law-20261021`  
Draft PR: #13

## Prospective theorem

For `q=2m`, `m>=5`, define

```
L_m = 1/(2m-1)
T_m = 2/(2m-1)
C_m = 1/(m-1)
U_m = 3/(2m-1)
F_m = m/(2(2m-1))
H_m = min(U_m,F_m)
D_m = binom(2m-2,m-1).
```

The frozen prediction is that for every `C_m <= eta <= H_m` the best fixed value is still attained by budget `m` (with a permitted tie with `m-1` at `eta=F_m`) and

```
G_m(eta)
 = (m/D_m)(eta-L_m)
 + (m(m-1)(m-2)/(2D_m))(eta-T_m)
 + (m(m-1)/D_m)(eta-C_m).
```

The new coefficient is predicted to equal the exact probability of support `m-2` after `m-2` draws:

```
P(R_{m-2}=m-2)
 = binom(m,m-2)/binom(2m-3,m-2)
 = m(m-1)/D_m.
```

## Sharp ceiling prediction

The upper endpoint must be mechanism-specific:

- `m=5`: `F_m<U_m`; the fixed `m` versus `m-1` marginal binds first.
- `m=6`: `F_m=U_m`; the fixed marginal and final support-`m-3` state bind simultaneously.
- `m>=7`: `U_m<F_m`; final state `(m-1,m-3)` binds first.

No formula is asserted above `H_m`.

## Frozen unseen cases

The following inputs are sealed before execution and may not be retuned:

| case | m | eta | role |
|---|---:|---:|---|
| A | 149 | `C_m+(H_m-C_m)/3` | unseen large arity, interior |
| B | 151 | `C_m+2(H_m-C_m)/3` | unseen large arity, interior |
| C | 157 | `C_m` | exact lower continuity/tie |
| D | 163 | `H_m` | exact state-threshold ceiling |
| E | 5 | `F_m` | smallest scope; fixed marginal first |
| F | 6 | `F_m=U_m` | simultaneous ceiling mechanisms |

## Required checks

1. Exact rational primary enumeration over every `5<=m<=160` at five fixed chamber fractions plus the six sealed cases.
2. Exact agreement between dynamic optimum and the three-hinge formula.
3. Exact support-mass identities for all three coefficients.
4. Complete negative/tied-state signatures at both boundaries.
5. Exact strongest fixed-budget set, including the declared endpoint ties.
6. Independent Bellman and transition-row reconstruction with no primary import.
7. Normal and optimized-Python audit outputs must be byte-identical; the independent checker may contain no optimizable `assert`.
8. Focused regressions must include `m=5`, `m=6`, and an unseen `m>=7` family.

## Decision rule

- **Pass:** every frozen check and sealed case holds exactly.
- **Falsify:** preserve the first counterexample and do not weaken the interval, formula, coefficient, endpoint, or scope after observing it.
- **Implementation defect:** preserve the defect separately and rerun only after a non-mathematical correction.

A pass establishes only the fixed-`q`, height-two, exact-support third chamber. It does not establish practical materiality, a fourth chamber, noisy-support robustness, higher-height transfer, external review, or standalone novelty for classical hypergeometric masses.
