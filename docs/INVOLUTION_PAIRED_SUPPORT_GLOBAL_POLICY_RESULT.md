# Arbitrary-height involution paired-support policy: result

Date: 2026-12-11 UTC

Status: **frozen prediction falsified; sharper theorem independently passed**.

## Exact result

Let the child-type complement involution have `P>=1` non-fixed pairs and
`F>=1` fixed singleton types.  A complement-fixed parent multiset of size
`2m` assigns a common multiplicity `x_i` to the two members of each non-fixed
pair.  Write `n=sum_i x_i` and `R_n=|{i:x_i>0}|`.

Conditioned on paired mass `n`, the vector `x` is uniform over the weak
compositions of `n` into `P` parts and is independent of the fixed-type
multiset.  Hence

```text
Pr(R_n=r) = C(P,r) C(n-1,r-1) / C(P+n-1,n),
Pr(new pair | n,r) = (P-r)/(P+n).
```

The count of the complete paired-mass/support cell is

```text
C(P,r) C(n-1,r-1) C(F+2(m-n)-1,2(m-n)),
```

with the usual `(n,r)=(0,0)` convention.  The discovery probability decreases
strictly along both successors until support saturates at `r=P`, after which
zero is absorbing.

For unit discovery reward, nonnegative linear price `eta`, and paired-mass
horizon `H`, the globally optimal adaptive policy continues exactly when

```text
(P-r)/(P+n) > eta.
```

For `P>=2`, the fixed-budget marginal ladder is strictly decreasing:

```text
d(P,1)=1,
d(P,j)=P(P-1)/[(P+j-1)(P+j-2)]  for j>=2.
```

The best fixed budget thresholds this ladder.  At a marginal equality exactly
two adjacent budgets tie.  Relative to either optimal cutoff, the adaptive
advantage is the sum of negative hinges before the cutoff and positive hinges
after it, exactly as in the height-two theorem.

## Preserved falsification and exact boundary

The frozen statement included `P=1` in the adjacent-tie claim.  This is false:
at `P=1`, `H=2`, and `eta=0`, budgets 1 and 2 both return one, and for general
`H` every budget `1,...,H` ties.  This is the lexicographically first frozen
counterexample and is preserved in raw evidence.

The exact `P=1` policy is nevertheless closed: at zero price all positive
budgets tie; for `0<eta<1` budget one is unique; at `eta=1` budgets zero and
one tie; above one, zero is unique.  The adaptive threshold and hinge identity
remain exact.  Thus the strict-ladder theorem is reformulated to `P>=2`, with
`P=1` stated separately rather than excluded silently.

A second sharp feasibility boundary is `F=0`: only the terminal stratum
`n=m` exists.  No sequential process begins at `n=0`, so all nonterminal
strata are explicit refusals.  Complete even-arity tree families at the tested
heights have `F>=1` and are unaffected.

## Why height is no longer special

The proof uses only the orbit decomposition of the child complement
involution.  The previously proved recurrence supplies its `(P,F)` at every
height.  The fixed singleton choices multiply every support cell by a factor
independent of `r`, so conditioning removes them; the remaining pair
multiplicities are exactly a uniform weak composition.  Consequently the
height-two Polya state, threshold policy, fixed ladder, and hinge decomposition
transfer unchanged to every complete-tree height with a nonempty sequential
family.

This changes the mathematical kernel: height two is not an exceptional policy
phenomenon.  The reusable planning state depends on `(P,n,r)`, not the full
child catalogue, even when that catalogue is enormous.

## Exact evidence

- Frozen protocol history: commits `b9ccfd2e06e8f09662b6dc20b9d4600e2919ca91`,
  `83aabdaf1f648e2fe6deaa01b348ffeae8ec111b`, and
  `87c52820f2b4a5669cca45de7805abb6ebdb6e5b`.
- Explicit `q=4,h=3` ambient catalogue: all 1,088,430 parents scanned; all
  1,326 complement-fixed parents matched every predicted `(n,r)` cell.
- Complete-tree cases: height-two recovery plus `q=4,6,8` height three and
  sealed `q=6` height four.
- Sealed arity: `P=6,400,F=70`.
- Sealed depth: `P=439,243,762,050,048,F=41,172,144`.
- Synthetic matrix: all 756 `(P,F,m)` combinations with `1<=P<=12`,
  `0<=F<=8`, `1<=m<=7`; 84 `F=0` terminal-only controls.
- Policy grid: 88 unique `(P,H)` cases and 1,810 exact boundary/chamber
  prices, including ties, zero, one, `3/2`, and negative-price refusal.
- Independent audit: constructive height-three enumeration, independent
  recurrence, Bellman recursion, fixed optimization, hinge checks, and no
  import of the primary verifier.
- Targeted regressions: 6/6 passed, including unseen `q=4,h=4` transfer.

Deterministic evidence commitments:

```text
protocol: 7737a6019c8bfffc21ed1993e4c7f6739dd3ea0f2118418a7d1d7d61089e0016
raw gzip: bc3b14eb7fbfde5e2f726554a5556d20ecd7a1c43469c56f60b71a9bc7cfc3f8
summary:  2c24e731daa7532030ce198e726224dfc80b18f0d37b5b376df616a5abb5e3f3
audit:    0c6634e8f85c5c6ac9ea828182bfb1da8a4b45ae41a98ac5a59c846ee7e85223
```

## Claim boundary

The theorem is exact only for uniform conditional complement-fixed parent
classes, exact support observation, unit reward per new pair, a finite
paired-mass horizon, and nonnegative linear price.  It does not establish
empirical impact, noisy-observation robustness, external-loss optimality, or
novelty of weak-composition, Polya-urn, or classical optimal-stopping
ingredients.  The significance is the arbitrary-height quotient and
executable policy transfer; focused external prior-art review remains open.
