# One-denominator price phase transition: result

Date: 2026-12-13 UTC

Protocol commit: `4f4decd2ade822be5f4c39afff37a01bf8e9465c`

## Exact result

All 18 prospectively frozen price/case pairs passed.  For

```text
n=P-1, L=1, U=P-1, horizon=3, eta_k(P)=1/(2P+k),
P=241,...,246, k in {-2,-1,0},
```

the exact first and second exchange pivots are:

| P | `eta_-2` pivots | `eta_-1` pivots | `eta_0` pivots |
|---:|---:|---:|---:|
| 241 | `(80,79)` | `(80,42)` | `(2,3)` |
| 242 | `(80,81)` | `(80,42)` | `(2,3)` |
| 243 | `(80,81)` | `(80,42)` | `(2,3)` |
| 244 | `(81,80)` | `(81,42)` | `(2,3)` |
| 245 | `(81,82)` | `(81,42)` | `(2,3)` |
| 246 | `(81,82)` | `(81,42)` | `(2,3)` |

Every maximizer is unique.  The `eta_-1` column agrees with the previously
certified residue-dependent radical law; the other two columns were unopened
when the protocol was committed.

## Exact instability certificate

At `P=241`, the first adjacent price step has magnitude

```text
eta_-2-eta_-1 = 1/(480*481) = 1/230880.
```

It preserves the first pivot at `80` but moves the second pivot from `79` to
`42`, a gap of `37`.  Therefore any Lipschitz constant for the second-pivot map
on these two exact inputs is at least

```text
37 * 230880 = 8,542,560.
```

The next price step is

```text
eta_-1-eta_0 = 1/(481*482) = 1/231842.
```

It moves the first pivot from `80` to `2`, a gap of `78`, forcing a first-pivot
ratio of at least

```text
78 * 231842 = 18,083,676.
```

The second pivot simultaneously moves from `42` to `3`, a gap of `39`.
Thus the first price perturbation changes hidden next-step planning state while
leaving the observable first pivot unchanged; the next equally scaled
perturbation changes the first pivot itself.

This is an exact finite-family counterexample to locally smooth or
residue-blind extrapolation of the compiled radical policy across adjacent
price denominators.

## Evidence and independent check

The primary verifier stored 36 exact primal/dual certificates and all 8,640
omitted-support violations.  It checked complete global maximizer sets, the
frozen regime-specific rules, exact price gaps, and all pivot-to-price ratios.

The independent checker imported no primary verifier.  It revalidated every
primal constraint, active basis, dual equation, zero duality gap, omitted
violation, global maximizer, radical prediction, and sensitivity bound using
exact rational arithmetic.  It reported zero disagreements.

- primary evidence SHA-256:
  `13a3a207247025ed761ece561aeea849bd4a878347369199b08580f36625c71b`;
- deterministic persisted gzip SHA-256:
  `97c6f065a644294455a9701eb5aec5b5ad5cb13d34755364575ff30817a88cc4`;
- independent audit SHA-256:
  `ec52136c13bb7c4664bf721a6eebf3a06681bd7603f587367f713660d67f638c`.

## Consequence and limits

The executable planner must treat price regime as decision-critical state.  A
first pivot alone cannot certify the next pivot even under an adjacent
denominator perturbation of order `P^-2`; the correct policy must either use
the exact regime-specific rule or recompute/refuse outside its certified
chamber.

The result proves the stated exact finite-block separation.  It does not prove
the three pivot laws for every `P`, establish practical price-noise prevalence,
or complete a field-level novelty audit.  Later pivots remain uncharacterized.
No release, merge, deployment, or submission is authorized.
