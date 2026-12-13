# Corrected exact fifth adaptivity chamber

Date: 2026-12-03 UTC

Original frozen protocol: `1e16e41148d22d99a30b14778fd735ee76f94bb2`

Preserved falsification: `0c598c64a6d578d50fde79ce1376c46755908250`

Corrected frozen protocol: `fefd29756a15eb6f4863c01a6d36059f60830943`

## Result

The original prospective theorem was false: at its first allowed arity,
`m=8`, the claimed strict endpoint order fails because
`4/(2m-1)=m/(2(2m-1))=4/15`.  The sweep was stopped before outcome
enumeration, the counterexample was committed, and a corrected protocol was
frozen.  The corrected theorem then passed without further retuning.

For `q=2m`, `m>=8`, define

```text
L_m = 1/(2m-1),       T_m = 2/(2m-1),
C_m = 1/(m-1),        U_m = 3/(2m-1),
V_m = 3/(2m-2),       W_m = 3/(2m-3),
A_m = 4/(2m-1),       F_m = m/(2(2m-1)),
D_m = binom(2m-2,m-1).
```

The exact endpoint order is `U_m<V_m<W_m<A_m<=F_m`, with equality
`A_m=F_m` exactly when `m=8`.  For every `V_m<=eta<=W_m`, the unique best
fixed budget remains `m`, while the adaptive advantage is

```text
G_m(eta)
 = (m/D_m)(eta-L_m)
 + (m(m-1)(m-2)/(2D_m))(eta-T_m)
 + (m(m-1)/D_m)(eta-C_m)
 + (m(m-1)(m-2)^2(m-3)/(12D_m))(eta-U_m)
 + (m(m-1)(m-2)(m-3)/(3D_m))(eta-V_m).
```

The new coefficient is exactly

```text
P(R_(m-2)=m-3)
 = binom(m,m-3) binom(m-3,m-4) / binom(2m-3,m-2)
 = m(m-1)(m-2)(m-3)/(3D_m).
```

It is the probability of reaching support `m-3` two draws before the
horizon.  Above `V_m`, stopping there adds the fifth linear hinge.

## Proof certificate

The support row after `n` draws is

```text
P(R_n=r) = binom(m,r) binom(n-1,r-1) / binom(m+n-1,n).
```

Substitution of `(n,r)=(m-2,m-3)` gives the fifth mass above.  On the
frozen interval, the complete reachable-state comparison has exactly the
four previously negative states plus `(m-2,m-3)` above `V_m`; no other
state can change action before `(m-3,m-3)` reaches equality at `W_m`.
Summing `mass*(eta-threshold)` over those five stopped states gives the
displayed gap.  The fixed-budget curve is discretely concave, and its next
`m` versus `m-1` breakpoint is `F_m`; because `W_m<F_m`, budget `m`
remains uniquely optimal throughout the chamber.

The endpoint comparisons reduce to positive linear factors:

```text
V_m < W_m                       for m>=3,
W_m < A_m  iff 2m>9,
A_m <= F_m iff m>=8,
A_m = F_m  iff m=8.
```

Thus the corrected order holds for the entire claimed scope and identifies
the exact exception that falsified the original protocol.  The independent
Bellman audit verifies the same proof certificate without importing any
primary implementation.

## Sharp boundary

At `V_m`, state `(m-2,m-3)` ties and becomes the only new negative state
above the boundary.  At `W_m`, the earlier all-distinct state
`(m-3,m-3)` ties.  Because `W_m<A_m<=F_m`, this state threshold binds before
both the next final-time threshold and the fixed `m` versus `m-1` marginal.
The equality `A_m=F_m` at `m=8` is real but lies strictly beyond the proved
fifth interval.

## Frozen unseen cases

All six sealed cases passed exactly.  Four arities were outside the primary
sweep and two protect the first allowed arities and endpoint mechanisms.

| case | m | location | boundary fact |
|---|---:|---|---|
| A | 173 | lower interior third | five negative states, no ties |
| B | 179 | upper interior third | five negative states, no ties |
| C | 181 | `V_m` | tie `(m-2,m-3)` |
| D | 191 | `W_m` | tie `(m-3,m-3)` |
| E | 8 | `W_m` | first allowed upper endpoint |
| F | 9 | midpoint | first strict `A_m<F_m` sentinel |

The large-arity gains remain positive but extremely small.  This is an exact
policy boundary, not a practical-materiality claim.

## Verification

Primary exact sweep:

- 800 grid settings over every `8<=m<=167`, plus six sealed cases;
- 3,945,140 exact forward states and action comparisons;
- 71,547 exact fixed-budget values;
- deterministic grid SHA-256
  `9120f6a8dc8c867cabec2deaf1683646d17d4a408c72cba400314a5c38deaf63`;
- a byte-identical complete primary rerun; and
- seven focused regressions, including an unseen `m=197` mass identity.

Independent zero-primary-import audit:

- all 806 entries reconstructed;
- 4,088,396 finite Bellman states;
- 4,016,849 independent action comparisons;
- 4,017,655 transition-row states;
- normal and `python -O` outputs were byte-identical; and
- the audit source contains no optimizable `assert`.

The complete local repository suite passed **420/420**.  Targeted Ruff and
`git diff --check` passed.  Full result SHA-256:
`09f963250d1dbbb65f4937610b143f994fb7321b59ed4feb43be308832c16a2a`.
Primary summary SHA-256:
`876cc34b6a4fbab5e12a2037ca0da75122749b7f015fe0b888d9219531ae6056`.
Independent audit SHA-256:
`d3dfe2ebea23185047a6a3f094cfdb2b0867e2aba328e6c4ac89836ba51a131b`.

## Product consequence

For `(m,eta)` in the fifth chamber, a reasoning system can compute the
optimal adaptive advantage in constant time from one central binomial
coefficient, retain the unique optimal fixed-budget baseline, and issue an
exact certificate that state `(m-3,m-3)` invalidates the formula above the
sharp endpoint.  The endpoint checker also exposes the exceptional `m=8`
collision instead of silently assuming all later ceilings are strict.

## Limitations

The theorem is confined to the proved height-two fixed-`q` quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=8`.  It does not provide a sixth chamber, practical
large-arity materiality, noisy-support robustness, a higher-height result,
external mathematical review, or standalone novelty for the classical
hypergeometric mass identity.
