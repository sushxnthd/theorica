# A two-scalar recurrence counts complement-fixed query-policy classes

## Exact theorem

Let `N(q,h)` be the number of unordered rooted shapes of subsets of the leaves
of the complete rooted `q`-ary tree of height `h`. Let `F(q,h)` count the
shapes fixed by leaf complement and put `P(q,h)=(N(q,h)-F(q,h))/2`. Then

```text
N(q,0) = 2,       F(q,0) = 0,
N(q,h+1) = binom(N(q,h)+q-1, q),
F(q,h+1) = sum_{r=0}^{floor(q/2)}
             binom(P(q,h)+r-1, r)
             binom(F(q,h)+q-2r-1, q-2r).
```

Here `binom(a+m-1,m)` is the number of size-`m` multisets drawn from `a`
types, with value one for `a=m=0` and zero for `a=0,m>0`.

Complement partitions the height-`h` shapes into `F` fixed singleton types and
`P` non-fixed pairs. A complement-fixed size-`q` child multiset must give the
two members of each non-fixed pair equal multiplicity, consuming `2r` child
positions in total, while the remaining `q-2r` positions may contain any
multiset of fixed types. Choosing both multisets and summing over `r` proves
the formula. For odd `q`, the base `F(q,0)=0` forces `F(q,h)=0` at every
positive height.

For binary trees the recurrence collapses to

```text
F(2,h+1) = (F(2,h)^2 + N(2,h)) / 2.
```

It needs only two exact integers per level, replacing the full group-cycle
distribution or explicit shape population.

## Prospectively frozen holdouts

Protocol commit: `41f8d75a6781a22f48e573ae1831e4964d8cb289`.

| Family | All shapes `N` | Fixed shapes `F` | Status |
|---|---:|---:|---|
| binary, height 6 | 359,026,206 | **85,598** | sealed depth holdout passed |
| senary, height 2 | 924 | **20** | sealed arity holdout passed |
| ternary, height 4 | 609,896,980 | **0** | sealed structural-zero holdout passed |

The predeclared regressions also remained exact: binary height 4 gives 23,
binary height 5 gives 380, and quaternary height 2 gives 6.

## Independent falsification path

The audit imports no production recurrence code. It rebuilds the rooted-tree
wreath cycle distribution and applies the even-cycle twisted weight. It also
enumerates all 924 unordered senary height-two shapes directly.

| Family | Wreath cycle types | Group order | Twisted weight | Quotient |
|---|---:|---:|---:|---:|
| binary, height 6 | 1,828 | 9,223,372,036,854,775,808 | 789,502,199,610,695,099,613,184 | **85,598** |
| senary, height 2 | 5,717 | 100,306,130,042,880,000,000 | 2,006,122,600,857,600,000,000 | **20** |
| ternary, height 4 | 201,763 | 13,367,494,538,843,734,067,838,845,976,576 | 0 | **0** |

All quotients match the two-scalar recurrence. Direct enumeration independently
finds exactly 20 fixed shapes among the 924 senary shapes.

## Executable consequence

Under the proved explicit-sentinel suffix-trie quotient, `F(q,h)` is exactly
the number of query-policy classes admitting an internal complement
transporter. The recurrence therefore sizes the complement-reusable policy
cache and provides an impossibility boundary before any policy synthesis. For
odd branching arity the reusable class count is identically zero.

## Claim boundary

Counting fixed multisets under an involution is elementary and likely
classical; no novelty is claimed for that lemma, Burnside averaging, cycle
indices, or wreath products. The bounded contribution is its complete-tree
query-policy specialization, the two-scalar executable recurrence, and the
prospectively frozen cross-depth/cross-arity checks with an independent wreath
and explicit-shape audit. External mathematical review and a broader novelty
audit remain open gates.
