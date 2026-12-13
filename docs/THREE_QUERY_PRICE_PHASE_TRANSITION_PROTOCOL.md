# Frozen protocol: one-denominator price phase transition

Date frozen: 2026-12-13 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Question

The certified horizon-three family currently uses price

```text
eta_-1(P) = 1/(2P-1).
```

Is its first-two-pivot policy locally stable under the adjacent rational prices

```text
eta_-2(P) = 1/(2P-2),
eta_0(P)  = 1/(2P)?
```

These perturbations have exact magnitudes

```text
eta_-2-eta_-1 = 1/((2P-2)(2P-1)),
eta_-1-eta_0  = 1/((2P-1)(2P)),
```

so both are order `P^-2`.  A macroscopic pivot change would falsify any
residue-blind local-robustness interpretation of the radical law.

## Frozen candidate laws

Keep `n=P-1`, `L=1`, `U=P-1`, and horizon three.  Write `P=3m+c` and define

```text
s = m-1  if c=0,
s = m    if c=1 or c=2.
```

The predictions are:

1. At `eta_-2`, the first pivot is `s`; the second is `s-1` for `c=1`
   and `s+1` for `c=0,2`.
2. At `eta_-1`, the first pivot is `s`; the second is the already compiled
   residue-dependent radical pivot.
3. At `eta_0`, the first pivot is `2` and the second pivot is `3`.

Thus the first one-denominator change is predicted to preserve the first
pivot exactly while moving only the second pivot macroscopically.  The next
one-denominator change is predicted to collapse both pivots to the lower
boundary.

## Prospectively frozen unseen block

No exact LP trace at any of the three frozen prices for `P=241,...,246` may be
generated before this protocol is committed.

| P | residue | s | eta_-2 second | eta_-1 second | eta_0 first | eta_0 second |
|---:|---:|---:|---:|---:|---:|---:|
| 241 | 1 | 80 | 79 | 42 | 2 | 3 |
| 242 | 2 | 80 | 81 | 42 | 2 | 3 |
| 243 | 0 | 80 | 81 | 42 | 2 | 3 |
| 244 | 1 | 81 | 80 | 42 | 2 | 3 |
| 245 | 2 | 81 | 82 | 42 | 2 | 3 |
| 246 | 0 | 81 | 82 | 42 | 2 | 3 |

The exact lower-bound consequences are also frozen:

- between `eta_-2` and `eta_-1`, the first-pivot gap is zero and the
  second-pivot gap is at least 37;
- between `eta_-1` and `eta_0`, the first-pivot gap is at least 78 and the
  second-pivot gap is exactly 39;
- therefore the finite-block second-pivot Lipschitz ratio for the first price
  step is at least
  `37*(2*241-2)*(2*241-1) = 8,542,560`;
- and the first-pivot ratio for the second price step is at least
  `78*(2*241-1)*(2*241) = 18,083,676`.

## Evidence requirements

For all 18 price/case pairs, the primary verifier must preserve:

1. exact endpoint and post-first-pivot primal/dual certificates;
2. every omitted-support violation at both stages;
3. the complete first- and second-stage global maximizer sets;
4. equality with the frozen pivot predictions;
5. exact price differences and pivot-to-price sensitivity ratios; and
6. the same-first-pivot/different-second-pivot comparison.

A separate checker may import no primary verifier.  It must reconstruct the
oracle, all 36 LP certificates, all omitted violations, every maximizer set,
the frozen tables, and the exact sensitivity bounds using rational arithmetic.

Any tie, changed active optimum, mismatched pivot, invalid certificate,
outside-support rival, or independent-checker disagreement falsifies the
corresponding claim and must be preserved.

## Interpretation boundary

A pass is an exact prospective counterexample to local pivot robustness on the
frozen large-`P` block and yields executable regime-specific pivot rules there.
It does not prove the three laws for every `P`, establish practical price-noise
prevalence, or complete a novelty audit.  The original `eta_-1` radical law
remains valid only in its certified price chamber.  No release, merge,
deployment, or submission is authorized.
