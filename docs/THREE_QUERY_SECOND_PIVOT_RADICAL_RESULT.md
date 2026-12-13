# Residue-dependent radical law for the second pivot: result

Date: 2026-12-13 UTC

Protocol commit: `a1945af66b72e3da34006f62f1b06e5e95080415`

## Exact result

The prospectively frozen `P=232,...,240` block passed all nine predictions.
For the exact family

```text
n=P-1, L=1, U=P-1, eta=1/(2P-1), horizon=3,
```

write `P=3m+c` and let `s` be the already certified first exchange pivot.  In
the opened post-first-pivot chamber, the sign of the forward violation
difference is exactly the opposite of

```text
g_c(m,r) = A_c(m)r^2 + B_c(m)r + C_c(m),
```

where the three coefficient triples are recorded in the frozen protocol.
For the nondegenerate range beginning at `P=10`, `A_c>0`, `B_c>0`, and
`C_c<0`.  Therefore `g_c` has one positive root

```text
rho_c(m) = (-B_c + sqrt(B_c^2-4A_cC_c))/(2A_c).
```

If this root is nonintegral, the unique second pivot is `ceil(rho_c(m))`.  If
it is an integer `r`, the envelope has equal adjacent maxima at `r` and `r+1`;
the executable rule returns that tie and abstains rather than silently calling
a lexicographic choice unique.

The coefficient signs follow directly for residues one and two.  For residue
zero, substituting `u=m-1` rewrites `A_0`, `B_0`, and `-C_0/u` with strictly
positive coefficients.  The endpoint factorizations

```text
g_0(m,1) = -(m-3)(3m+1)
             (648m^4-756m^3+414m^2-47m+2),
g_0(m,s-1) = 2(m-3)(2m-1)
               (540m^4-378m^3+72m^2-28m+1)
```

and the corresponding positive-factor forms for residues one and two place
the root strictly inside the support interval for `P>=10`.  This is a
conditional algebraic theorem for the certified LP chamber, not an empirical
curve fit.

## Prospective residue split

| P | residue | first pivot | midpoint | exact radical second pivot |
|---:|---:|---:|---:|---:|
| 232 | 1 | 77 | 39 | 40 |
| 233 | 2 | 77 | 39 | 40 |
| 234 | 0 | 77 | 39 | 40 |
| 235 | 1 | 78 | 40 | 41 |
| 236 | 2 | 78 | 40 | 41 |
| 237 | 0 | 78 | 40 | 40 |
| 238 | 1 | 79 | 40 | 41 |
| 239 | 2 | 79 | 40 | 41 |
| 240 | 0 | 79 | 40 | 41 |

The discriminating triple `P=235,236,237` proves that the first pivot alone
does not determine the second: all three have `s=78`, while their unique second
pivots are `41,41,40`.  The residue class retains decision-relevant algebraic
information.

## Evidence and independent check

The primary verifier preserved both endpoint and post-first-pivot exact
primal/dual certificates, every omitted-state violation, every envelope value,
the coefficient triples, discriminants, integer-square/divisibility tests, and
the global maximizer sets.  All nine discriminants were nonsquares and all
second pivots were unique.

The independent checker imported no primary verifier or production planner.
It reconstructed all 18 rational LP certificates, 4,185 omitted-state
violations, the coefficient polynomials, discriminants, tie checks, local
signs, envelope values, and global maxima.

- primary evidence SHA-256:
  `88c1127814c7d2d9bbf8a08aba45699016477780305e56ca50019c3baadb3b9a`;
- independent audit SHA-256:
  `aafec5ea4c8958815d4ac16ae6ac4de2012328fb4dc907109cbd46d4a1aab834`.

## Executable consequence and limits

The second exchange pivot now has a constant-time exact implementation using
integer arithmetic, one integer square root, and an explicit tie/refusal
branch.  It requires neither a support scan nor floating-point root rounding.

This result remains conditional on the stated horizon-three family and opened
LP chamber.  It does not supply later pivots, an iteration bound, practical
prevalence, or field-level novelty.  The killed transient-staircase mechanism
remains closed.  No release, merge, deployment, or submission is authorized.
