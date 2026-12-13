# Exact three-query second-pivot envelope: result

Date: 2026-12-13 UTC

Protocol commit: `cfcb335a991d2a8f384f79c4450bc425370d2101`

## Result

The prospectively frozen `P=122,...,129` block passed.  In the family

```text
n=P-1, L=1, U=P-1, eta=1/(2P-1), horizon=3,
```

endpoint-initialized constraint generation first selected
`s=floor((P-4)/3)+1`.  After retaining `{1,s,P-1}`, every exact interior
violation for `1<r<s` agreed with the frozen rational envelope

```text
V(P,s,r) = 6(r-1)(r-s) Q(P,s,r) / D(P,s),
```

with `Q` and `D` as frozen in the protocol.  Its forward differences were
strictly decreasing throughout every tested interval, and the first index
with negative forward difference was the unique global omitted-state
maximizer.

| P | first pivot | midpoint heuristic | exact second pivot |
|---:|---:|---:|---:|
| 122 | 40 | 21 | 21 |
| 123 | 40 | 21 | 21 |
| 124 | 41 | 21 | 22 |
| 125 | 41 | 21 | 22 |
| 126 | 41 | 21 | 22 |
| 127 | 42 | 22 | 22 |
| 128 | 42 | 22 | 22 |
| 129 | 42 | 22 | 22 |

Thus the frozen block captures a real phase transition: the simple midpoint
rule succeeds at `P=122,123`, fails at `P=124,125,126`, and agrees again at
`P=127,128,129`.  At `P=124`, for example,

```text
Delta(21) = 1784652475/5237889460663740179 > 0,
Delta(22) = -79480221433/5237889460663740179 < 0.
```

The unique second pivot is therefore `22`, not the midpoint `21`.

## Independent check

The separate checker imported no primary verifier or production planner.  It
reconstructed the horizon-three oracle and regret coefficients, verified all
16 reported rational primal/dual certificates (endpoint and post-first-pivot
certificates for eight cases), recomputed every omitted-state violation,
reconstructed every envelope value and forward difference, and recovered the
same unique pivots.

- primary evidence SHA-256:
  `1b0a41be42448a5dd2e9df34ea0232cd4b75384e3740929424b6390de7bdf0fa`;
- independent audit SHA-256:
  `962b88f92e716c5d8b1be3b50d77fb8070a0cdb047454cf0b921edb6ef36ffe9`.

## Executable consequence

Inside this exact family and opened algebraic chamber, the second exchange
pivot no longer requires scanning all omitted supports.  Evaluate the
quadratic forward difference of `V` and select the first integer where it
becomes negative.  Strict discrete concavity certifies uniqueness.  This is
an exact `O(1)` pivot computation with respect to the support interval width.

The prior transient-staircase trace remains falsified.  This result compiles
only the second pivot; it does not repair that killed later-pivot mechanism.

## Limitations

This evidence is bounded to the stated family, horizon three, retained set
`{1,s,P-1}`, and the tested chamber.  It does not prove a formula for later
pivots, an iteration bound, practical prevalence, or novelty over the
strongest exchange/cutting-plane literature.  No separately sealed holdout
was opened, and no release or submission is authorized.
