# Frozen protocol: residue-dependent radical law for the second pivot

Date frozen: 2026-12-13 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Question

For the exact horizon-three family

```text
n=P-1, L=1, U=P-1, eta=1/(2P-1),
```

the preceding experiment certified a rational violation envelope after the
first constraint-generation pivot.  Can its unique second pivot be compiled
into a closed radical expression, including an exact tie/refusal condition,
rather than found by evaluating even a sequence of forward differences?

## Candidate law

Write `P=3m+c`, where `c` is `0`, `1`, or `2`, and put

```text
s = m-1  if c=0,
s = m    if c=1 or c=2.
```

This is the already certified first pivot
`s=floor((P-4)/3)+1`.  Let `V(P,s,r)` be the frozen post-first-pivot violation
envelope and let

```text
Delta(P,s,r) = V(P,s,r+1)-V(P,s,r).
```

After removing the common strictly negative denominator, the sign reversal is
predicted to be governed by

```text
g_c(m,r) = A_c(m) r^2 + B_c(m) r + C_c(m),
Delta(P,s,r) < 0  iff  g_c(m,r) > 0,
```

with the following exact coefficients.

For `c=0`:

```text
A_0 = 648m^4 - 324m^3 + 378m^2 - 75m + 3,
B_0 = 3456m^5 - 3240m^4 + 828m^3 + 470m^2 - 59m + 3,
C_0 = -1944m^6 + 3996m^5 - 2754m^4 + 681m^3 + 12m^2 + 9m.
```

For `c=1`:

```text
A_1 = 648m^4 + 972m^3 + 702m^2 + 201m + 18,
B_1 = 3456m^5 + 1944m^4 + 396m^3 + 538m^2 + 289m + 42,
C_1 = -1944m^6 - 1188m^5 - 270m^4 - 219m^3 - 117m^2 - 18m.
```

For `c=2`:

```text
A_2 = 648m^4 + 1620m^3 + 1782m^2 + 927m + 180,
B_2 = 3456m^5 + 7992m^4 + 7236m^3 + 3690m^2 + 1299m + 248,
C_2 = -1944m^6 - 4428m^5 - 3942m^4 - 1857m^3 - 555m^2 - 94m.
```

For the tested range, `A_c>0`, `B_c>0`, and `C_c<0`, so `g_c` has exactly one
positive real root

```text
rho_c(m) = (-B_c + sqrt(B_c^2-4A_cC_c))/(2A_c).
```

The compiled rule is:

```text
if B_c^2-4A_cC_c is a square and (-B_c+sqrt(discriminant))/(2A_c)
is an integer r in [1,s-1]: return TIE(r,r+1) and abstain;
otherwise: return ceil(rho_c(m)).
```

The theorem passes only if the reported exact LP pivot is unique and equals
the non-tie rule, or if an exactly detected integral root corresponds to the
reported adjacent tie.  No lexicographic tie-breaking may be called unique.

## Prospectively frozen residue-split block

No exact LP trace for `P=232,...,240` may be generated before this protocol is
committed.  Symbolic evaluation freezes the following predictions:

| P | c | m | first pivot s | midpoint | radical second pivot |
|---:|---:|---:|---:|---:|---:|
| 232 | 1 | 77 | 77 | 39 | 40 |
| 233 | 2 | 77 | 77 | 39 | 40 |
| 234 | 0 | 78 | 77 | 39 | 40 |
| 235 | 1 | 78 | 78 | 40 | 41 |
| 236 | 2 | 78 | 78 | 40 | 41 |
| 237 | 0 | 79 | 78 | 40 | 40 |
| 238 | 1 | 79 | 79 | 40 | 41 |
| 239 | 2 | 79 | 79 | 40 | 41 |
| 240 | 0 | 80 | 79 | 40 | 41 |

The strongest discriminating triple is `P=235,236,237`: all three have the
same first pivot `s=78`, but the radical law predicts second pivot `41,41,40`.
This tests whether `s` alone controls the next exchange step or the residue
class retains decisive information.

## Evidence requirements

The primary verifier must preserve for every case:

1. the exact post-first-pivot primal/dual certificate;
2. every exact omitted-state violation;
3. `A_c`, `B_c`, `C_c`, and the exact discriminant;
4. the integer-square and divisibility tie checks;
5. exact values and signs of `g_c` immediately around the compiled pivot;
6. the full global maximizer set; and
7. equality between the radical prediction and the exact LP result.

A separate checker may import no primary verifier or production planner.  It
must reconstruct the oracle, LP certificate, omitted violations, coefficient
polynomials, discriminant, integer-square test, local signs, and maximizer set
using exact integer/rational arithmetic.

Any coefficient mismatch, invalid certificate, missed tie, non-unique pivot,
outside-envelope rival, different second pivot, or independent-audit
disagreement falsifies the corresponding claim and must be preserved.

## Scope and product consequence

A pass gives an executable constant-time radical formula for the second pivot
and a sound exact refusal condition for adjacent ties.  It also proves that
the first pivot `s` alone is insufficient if the frozen `235,236,237` split is
observed.

This protocol does not claim a formula for later pivots, an iteration bound,
practical prevalence, or field-level novelty.  It opens no separately sealed
holdout and authorizes no release, merge, deployment, or submission.
