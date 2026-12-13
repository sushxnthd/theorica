# Frozen protocol: integer-offset price chambers

Date frozen: 2026-12-13 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Question

The adjacent-price result found three qualitatively different first-two-pivot
policies at denominator offsets `k=-2,-1,0` for

```text
n=P-1, L=1, U=P-1, horizon=3, eta_k(P)=1/(2P+k).
```

Is the middle radical policy an isolated one-integer chamber, surrounded by
two wider plateaus, or were the adjacent offsets accidental?

## Frozen chamber law

Write `P=3m+c`, and define

```text
s=m-1 if c=0,
s=m   if c=1 or c=2.
```

Before opening any exact LP trace for the holdout block, freeze the following
piecewise prediction for every integer `k` from `-12` through `12`:

1. **Upper-price plateau (`-12<=k<=-2`).** The first pivot is `s`. The
   second pivot is `s-1` when `c=1`, and `s+1` when `c=0,2`.
2. **Radical singleton (`k=-1`).** The first pivot is `s`; the second is the
   previously compiled residue-dependent positive-root ceiling.
3. **Lower-price plateau (`0<=k<=12`).** The first two pivots are exactly
   `(2,3)`.

The predicted holdout summaries are:

| P | residue | upper-price pivots | radical pivots | lower-price pivots |
|---:|---:|---:|---:|---:|
| 247 | 1 | `(82,81)` | `(82,43)` | `(2,3)` |
| 248 | 2 | `(82,83)` | `(82,43)` | `(2,3)` |
| 249 | 0 | `(82,83)` | `(82,43)` | `(2,3)` |
| 250 | 1 | `(83,82)` | `(83,43)` | `(2,3)` |
| 251 | 2 | `(83,84)` | `(83,43)` | `(2,3)` |
| 252 | 0 | `(83,84)` | `(83,43)` | `(2,3)` |

## Prospectively sealed holdouts

The complete Cartesian block

```text
P in {247,248,249,250,251,252},
k in {-12,-11,...,11,12}
```

contains 150 unopened price/family pairs. No endpoint or post-first-pivot LP
trace in this block may be generated before this protocol is committed.

## Evidence requirements

For every pair, the primary verifier must retain:

1. exact primal and dual certificates at the endpoint and post-first stages;
2. every omitted-support violation and the complete global maximizer set;
3. equality with the frozen chamber-specific first and second pivots;
4. uniqueness of both pivots;
5. identical pivots across every integer inside each proposed plateau; and
6. explicit discontinuity records at `k=-2/-1` and `k=-1/0`.

A zero-production-import checker must independently rebuild the oracle,
constraints, certificate equations, omitted violations, maximizers, radical
formula, chamber table, and deterministic commitments using exact rational
arithmetic.

## Falsification and stopping rule

Any tie, invalid certificate, outside-support rival, interior plateau change,
formula mismatch, commitment mismatch, or checker disagreement falsifies the
corresponding chamber claim and must be preserved. Do not tune the offset
window or holdout block after opening it.

## Interpretation boundary

A pass proves an exact 25-offset integer chamber law on the sealed six-family
block and supplies a constant-time regime-aware first-two-pivot policy there.
It does not prove the law for all `P`, real-valued offsets, offsets outside the
frozen window, later pivots, or practical price-noise prevalence. The result
must not be presented as a general parametric-LP theorem without a separate
symbolic proof. No merge, release, deployment, submission, or external claim
is authorized.
