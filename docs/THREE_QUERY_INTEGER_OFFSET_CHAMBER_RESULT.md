# Exact integer-offset price chambers: result

Date: 2026-12-13 UTC

Protocol commit: `66bac93f646c8588cae2ac006791e51f6054ecd7`

Status: **all 150 prospectively sealed price/family pairs passed**.

## Exact chamber law on the sealed block

For

```text
n=P-1, L=1, U=P-1, horizon=3, eta_k(P)=1/(2P+k),
P=247,...,252, k=-12,...,12,
```

write `P=3m+c` and put `s=m-1` for `c=0`, otherwise `s=m`. The
first-two-pivot policy is exactly:

| integer price chamber | first pivot | second pivot |
|---|---:|---:|
| `-12<=k<=-2` | `s` | `s-1` if `c=1`; otherwise `s+1` |
| `k=-1` | `s` | the certified residue-dependent radical pivot |
| `0<=k<=12` | `2` | `3` |

Thus the radical policy occupies a singleton integer-denominator chamber
between two substantially wider plateaus. Every first and second maximizer was
unique. The complete observed table is:

| P | upper-price plateau | radical singleton | lower-price plateau |
|---:|---:|---:|---:|
| 247 | `(82,81)` | `(82,43)` | `(2,3)` |
| 248 | `(82,83)` | `(82,43)` | `(2,3)` |
| 249 | `(82,83)` | `(82,43)` | `(2,3)` |
| 250 | `(83,82)` | `(83,43)` | `(2,3)` |
| 251 | `(83,84)` | `(83,43)` | `(2,3)` |
| 252 | `(83,84)` | `(83,43)` | `(2,3)` |

Across the `k=-2/-1` boundary, the first pivot stays fixed while the second
jumps by 38 to 41 supports. Across `k=-1/0`, the first pivot jumps by 80 or
81 and the second jumps by exactly 40.

## Executable consequence

On this certified block, the planner does not need an `O(P)` support scan. It
can dispatch on the integer denominator offset:

1. use the residue-neighbour rule on the upper-price plateau;
2. use one integer square root for the radical singleton; or
3. return `(2,3)` on the lower-price plateau.

An implementation outside the certified block must recompute or refuse. In
particular, treating the radical formula as locally smooth across price is
unsound even though the surrounding price changes are only order `P^-2`.

## Evidence and independent check

The primary verifier preserved 300 exact primal/dual certificates and all
73,800 omitted-support violations. It checked complete global maximizer sets,
every frozen chamber prediction, plateau equality, and both boundaries.

The independent checker imports no primary verifier or LP implementation. It
rebuilds the horizon-three oracle, policy coefficients, constraint rows,
primal/dual equations, omitted violations, radical formula, and all chamber
comparisons using exact rational arithmetic. It reported zero disagreements.

- uncompressed primary SHA-256:
  `c1259e365c5b254cb56debfe243914fc3f139553334d1952eca1cc384f0ce9f1`;
- deterministic gzip SHA-256:
  `296ac0187889b40d0b98791821eaaa10e0ed03b52163117361ccb1e40898df20`;
- independent audit SHA-256:
  `a9aede52973c66c12186bbc63f6aa68710784fdc0ac1cb329494f1a24f51d4a2`;
- independent audit stream SHA-256:
  `9e37f4439c6bae7a7cf8cab411d5e3b49921259852b224afce0d791ff8edead7`.

## Significance and limits

This strengthens the prior three-point counterexample into a prospectively
validated 25-offset chamber mechanism with a constant-time executable policy.
It establishes that the `k=-1` radical rule is not merely adjacent to two
different points: on the sealed block it is an isolated integer chamber
between 11- and 13-offset plateaus.

The claim remains finite and exact. It does not prove the law for every `P`,
noninteger offsets, offsets beyond `[-12,12]`, or later pivots; it does not
establish practical price-noise prevalence or field-level novelty. A symbolic
all-`P` chamber proof or smallest counterexample remains the decisive next
test. No release, merge, deployment, submission, or external publication is
authorized.
