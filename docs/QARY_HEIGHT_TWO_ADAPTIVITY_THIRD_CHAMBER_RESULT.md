# Exact third adaptivity chamber

Date: 2026-12-03 UTC

Parent evidence head: `bd5696210d8cdbb862cf6afb65188db4ea6b978e`

Frozen protocol commit: `5a8080a8f8cd676bf6b810c53fda085c3facfe37`

## Result

The prospectively frozen third-chamber theorem passed without retuning.

For `q=2m`, `m>=5`, define

```text
L_m = 1/(2m-1),          T_m = 2/(2m-1),
C_m = 1/(m-1),           U_m = 3/(2m-1),
F_m = m/(2(2m-1)),       H_m = min(U_m,F_m),
D_m = binom(2m-2,m-1).
```

For every `C_m <= eta <= H_m`, the best fixed value is attained by budget
`m` (with a tie with `m-1` at `eta=F_m`), and the adaptive advantage is

```text
G_m(eta)
 = (m/D_m)(eta-L_m)
 + (m(m-1)(m-2)/(2D_m))(eta-T_m)
 + (m(m-1)/D_m)(eta-C_m).
```

The new coefficient is exactly

```text
P(R_{m-2}=m-2)
 = binom(m,m-2)/binom(2m-3,m-2)
 = m(m-1)/D_m.
```

It is the probability of reaching the all-distinct state two draws before
the horizon.  Above `C_m`, stopping there adds the third linear hinge.

## Sharp three-mechanism ceiling

- `m=5`: `F_m<U_m`; the fixed `m` versus `m-1` marginal binds first.
- `m=6`: `F_m=U_m`; the fixed marginal and state `(m-1,m-3)` bind together.
- `m>=7`: `U_m<F_m`; state `(m-1,m-3)` binds first.

Thus the same algebraic law has three distinct sharp endpoint mechanisms.

## Frozen unseen cases

All six sealed cases passed exactly.  The two smallest cases protect the
exceptional endpoint ordering:

| case | m | eta | exact gap | endpoint fact |
|---|---:|---:|---:|---|
| A | 149 | `173/21978` | `11027/34807113738407515919881293453966934520384029373608798796563314886756668469646136040202736` | interior |
| B | 151 | `1201/135450` | `5663/139708166383352164758070163899267676144551970414028514947723704373638498376913298854760400` | interior |
| C | 157 | `1/156` | `12247/117123139005191661831828646387038566207337569600153120287704382234644711327329806320925656805824` | lower tie `(155,155)` |
| D | 163 | `3/325` | `3301/754547897872224675757503627727515110551752259936697873528143026991456619931808959355396486183650` | upper tie `(162,160)` |
| E | 5 | `5/18` | `11/252` | fixed budgets `{4,5}` tie before state ceiling |
| F | 6 | `3/11` | `8/231` | fixed budgets `{5,6}` and state ceiling tie |

The large-arity gaps are again positive but extremely small.  This is an
exact theorem-level boundary, not evidence of practical materiality.

## Verification

Primary exact sweep:

- 780 grid settings over every `5<=m<=160`, plus six sealed cases;
- 3,460,975 positive-mass forward states;
- 3,460,975 strict action comparisons;
- 65,767 fixed-budget values;
- deterministic grid SHA-256
  `ca30be44acbb553b96e5db7cf018d0c344b01eca0ab33ae7e0039c4e71530a75`.

Independent zero-primary-import audit:

- all 786 entries reconstructed;
- 3,591,723 finite Bellman states;
- 3,525,956 independent action comparisons;
- 3,526,742 transition-row states;
- normal and `python -O` outputs were byte-identical; and
- the audit source contains no optimizable `assert`.

Six focused regressions passed directly, including an unseen `m=167` mass
identity.  Primary summary SHA-256:
`044099a2a35265fbcb2ebd9c972f8cf65ea8935d1f8d43f190cbb50773306bf0`.
Independent audit SHA-256:
`964d31eacac86a1ecde70cfb2495be61156f269e1dd1d4a862aaffa114180854`.

## Product consequence

Given `(m,eta)` in the third chamber, a reasoning system can compute the
optimal adaptive advantage in constant time from one central binomial
coefficient, select the strongest fixed-policy set, and explain which of
three mechanisms invalidates the certificate at the endpoint.

## Limitations

The theorem is confined to the proved height-two fixed-`q` quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=5`.  It does not provide a fourth chamber, practical
large-arity materiality, noisy-support robustness, a higher-height result,
external mathematical review, or standalone novelty for the classical
hypergeometric mass identity.
