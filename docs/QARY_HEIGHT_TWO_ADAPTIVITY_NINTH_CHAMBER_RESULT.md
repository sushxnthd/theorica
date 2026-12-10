# Exact ninth adaptivity chamber

Date: 2026-12-10 UTC

Status: **passed within the frozen scope**.

## Theorem and executable consequence

Let `q=2m`, `m>=10`, `Q_m=4/(2m-3)`, `R_m=4/(2m-4)`, and
`D_m=binom(2m-2,m-1)`. For every `Q_m<=eta<=R_m`, the unique best fixed
query budget is `m`. The exact adaptive advantage is the preceding
eight-hinge law plus

```text
[m(m-1)(m-3)(m-4)(2m-3)/(12D_m)](eta-Q_m).
```

The coefficient is exactly `P(R_(m-3)=m-4)`. Thus the result is an
executable optimal-stopping policy and exact value formula, not only an
enumerative identity. State `(m-3,m-4)` ties at `Q_m` and is the sole new
negative-continuation state above it; `(m-4,m-4)` ties at `R_m`, proving the
upper boundary is sharp.

The scope `m>=10` is sharp for the fixed comparator. At `m=9` and
`eta=Q_m=4/15`, the fixed marginal is `9/34<Q_m` and budget 8 is uniquely
optimal.

## Prospective evidence

- All 755 frozen grid settings (`m=10,...,160`, five exact rational prices
  each) passed.
- All five sealed cases at `m=167,173,181,191,10` passed.
- The excluded `m=9` comparator-change control passed.
- The primary run visited 3,472,626 forward states.
- A zero-primary-import implementation reconstructed all 760 in-scope
  entries using 3,606,373 backward Bellman states and 3,541,476 recursive
  transition-row states.
- Normal and optimized Python audit outputs were byte-identical.
- Canonical grid SHA-256:
  `57587437d45558794275ce79327ae3e50907683379e23c5b6b503c6c439b5026`.
- Uncompressed full result SHA-256:
  `0f1d3e65240cc13843716d7a02a688f6a58ecb128b506543424cb807090b9250`.
- Deterministic gzip SHA-256:
  `59117cc77a0019d47f642c89db7158f0d4ad79601de943e5a782e93d0df3e8be`.
- Summary SHA-256:
  `a3768ed83a5793070dfcc457863d7ded50dcaf0fe06524614d8c1db99fb389fe`.
- Independent audit SHA-256:
  `f29e9d07c63ba10a228181f04e0f1f1927c5adc97114d9041fac16be89c72b45`.

## Preserved correction and limitations

Before any grid or sealed outcome was opened, the first durable protocol's
ordering of `S_m=5/(2m-1)` and the fixed ceiling
`F_m=m/[2(2m-1)]` was found to be reversed. The corrected order is
`R_m<S_m<=F_m`, with equality only at `m=10`. This correction did not alter
the frozen chamber, hinge coefficient, state signatures, or fixed-budget
prediction; both protocol commits remain in history.

No formula is claimed above `R_m`. The result is restricted to the exact
fixed-`q`, height-two quotient and does not establish noisy-query robustness,
higher-height transfer, empirical materiality, or novelty of the classical
occupancy mass. External mathematical review and novelty audit remain open.
