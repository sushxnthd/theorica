# Global best-fixed hinge decomposition

Date: 2026-12-10 UTC

Status: **passed within the frozen scope**.

Frozen protocol commit:
`c4b897a406ce39cbb0f411603764fa632a401754`.

## Theorem

Let `q=2m`, `m>=2`, and let `R_n` be support after `n` queries. Put

```text
pi(m,n,r) = P(R_n=r),
p(m,n,r)  = (m-r)/(m+n),
d(m,j)    = m(m-1)/[(m+j-1)(m+j-2)].
```

For every nonnegative query price `eta`, the exact optimal adaptive policy is

```text
continue at (n,r) iff p(m,n,r)>eta;
```

ties stop. The best fixed budget is obtained without search: count the
indices `j=1,...,m` for which `d(m,j)>eta`. If `eta=d(m,k+1)`, the adjacent
budgets `k,k+1` tie; otherwise the count `k` is uniquely optimal.

For either optimal fixed budget `k`, the exact adaptive advantage is

```text
sum_(n<k,r)  pi(m,n,r) [eta-p(m,n,r)]_+
+ sum_(n>=k,r) pi(m,n,r) [p(m,n,r)-eta]_+.
```

At a fixed-budget tie, the two adjacent-cutoff decompositions are exactly
equal. This closes the complete nonnegative price axis. The preceding global
one-sided hinge sum is recovered when the maximal budget is optimal.

## Proof mechanism

Both successors of `(n,r)` have smaller discovery probability:

```text
(m-r)/(m+n+1)   < (m-r)/(m+n),
(m-r-1)/(m+n+1) < (m-r)/(m+n).
```

Therefore an immediate nonpositive marginal certifies that every pathwise
future marginal is also nonpositive; an immediate positive marginal plus a
nonnegative continuation option certifies continuation. This proves the
myopic threshold policy globally.

The fixed-budget increment from `j-1` to `j` queries is `d(m,j)-eta`, and
`d(m,j)` strictly decreases with `j`. This gives the exact fixed budget and
all adjacent ties. Splitting the full reference trajectory at an optimal
fixed cutoff gives negative hinges before the cutoff and positive hinges
after it. At a tied cutoff the two expressions differ by
`E[p(m,k,R_k)-eta]=d(m,k+1)-eta=0`.

## Prospective evidence

- 36,150 settings covered every adaptive and fixed-comparator chamber for
  `2<=m<=48`.
- 640 additional settings covered eight frozen prices for every
  `49<=m<=128`.
- All six sealed cases passed, including an interior tie, an interior unique
  comparator, an adaptive state tie, the root tie at `eta=1`, the
  stop-immediately region, and the sharp `m=2` endpoint.
- All 4,903 settings from the preceding global hinge theorem were replayed
  and recovered exactly.
- The primary run checked 36,796 grid-plus-sealed entries, 14,333,731 forward
  states, 27,468,895 backward Bellman states, 27,056,194 adaptive
  transitions, and 683,006 pathwise inequalities.
- The zero-primary-import audit independently reconstructed all 36,796
  entries, 27,468,895 Bellman states, 419,902 recursive transition states,
  1,498 fixed-budget ties, and 804,204 pathwise inequalities over 132
  distinct arities.
- Normal and optimized audit artifacts were byte-identical.
- The negative-price control was refused rather than extrapolated.

Artifact commitments:

- grid SHA-256:
  `172a300c0ffe70b95aebe329f65fe5fb9ad7c2ccfe12e1976c06e7fdf4a91483`;
- full uncompressed result SHA-256:
  `7f0a996730a8bcc02d00bf883745d83c846a81d10f64dff8af71d90b89813749`;
- deterministic gzip SHA-256:
  `15c1f61d47bc6fd01efadbf47e40c5fbd3b129389cd95faf0ff16d83297d099c`;
- summary SHA-256:
  `f091eab9bea52c59cef15fe6b55241e3152860022429b70dbe1d80cf740fe5c4`;
- independent audit SHA-256:
  `7e9cc26d29c78b7de41981739f0a140edf3f4e5b657561c0d20f2d0e401f851c`.

The deterministic gzip is stored as the six closed parts listed in
`results/qary_height_two_global_best_fixed_hinge_decomposition/chunk_manifest.json`
because the repository write-through connector rejected the 3,994,289-byte
single-blob payload. Concatenating the ordered parts reproduces the gzip hash
above exactly; this is a persistence constraint, not a scientific omission.

## Preserved audit defect

The first independent-audit execution failed on a state-signature mismatch.
The recursive audit generated the correct state set in a different dictionary
insertion order, while its JSON signature did not sort coordinates. The audit
was corrected to canonicalize all three coordinate lists. The protocol,
primary artifact, theorem, sealed outcomes, and primary hashes did not change.
The corrected normal and optimized audits then matched byte-for-byte.

## Executable consequence

For any exact price, a planner can compute the optimal fixed query budget from
the decreasing marginal ladder, execute the optimal adaptive threshold rule,
and decompose the exact value of feedback into saved losses before the fixed
cutoff plus captured gains after it. No chamber search or dynamic-program
policy table is required after the theorem is established.

## Limitations

The theorem is confined to the exact fixed-`q`, height-two quotient, exact
support observation, unit discovery reward, finite horizon `m`, and
nonnegative linear query price. It does not establish noisy-support
robustness, a higher-height transfer, external-loss optimality, empirical
materiality, or standalone novelty for classical occupancy and optimal
stopping ingredients. External mathematical review and focused prior-art
audit remain open.
