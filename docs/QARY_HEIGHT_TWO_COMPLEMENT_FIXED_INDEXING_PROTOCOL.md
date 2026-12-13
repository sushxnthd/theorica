# Prospective protocol: constructive indexing of height-two complement-fixed classes

Date frozen: 2026-11-29 UTC

## Claim under test

For even arity `q = 2m`, every complement-fixed height-two shape is in
bijection with a weak composition

`y_0 + ... + y_m = m`, `y_i >= 0`.

The image has multiplicity `y_i` on both height-one child types `i` and
`q-i` for `0 <= i < m`, and multiplicity `2*y_m` on the self-complementary
type `m`.  Consequently there are `binom(2m,m) = binom(q,q/2)` such shapes.
Encoding a weak composition by its `m` bar positions among `2m` star/bar
slots should give a zero-based, gap-free rank/unrank map.  This is stronger
than the existing count: it should enumerate or sample policy-reusable
classes directly, with no rejection from the `binom(2q,q)` ambient classes.

Odd `q` should still admit no complement-fixed height-two shape.

## Frozen prospective cases

The following values are predictions fixed before the new enumerators are
run:

| case | ambient height-two classes | fixed classes | required check |
| --- | ---: | ---: | --- |
| `q=11` | `binom(22,11) = 705432` | `0` | exhaustive independent ambient enumeration |
| `q=12` | `binom(24,12) = 2704156` | `binom(12,6) = 924` | exhaustive independent ambient enumeration and exact set equality |
| `q=14` | `binom(28,14) = 40116600` | `binom(14,7) = 3432` | all-rank round trip and independent composition enumeration |

Regressions are `q=8` with 70 fixed classes and `q=10` with 252.

## Primary implementation

1. Generate the weak compositions from combination/bar ranks.
2. Convert each composition into its complement-symmetric multiplicity
   vector and canonical height-two shape.
3. Verify every rank is recovered after unranking, every generated shape is
   fixed, all ranks are unique and contiguous, and the generated cardinality
   is the central binomial coefficient.
4. Persist deterministic SHA-256 digests of rank/shape streams.

## Independent audit

The audit must not import the primary implementation.  It will:

1. enumerate every size-`q` multiset from child types `0,...,q` for `q=11`
   and `q=12`;
2. apply complement directly as `k -> q-k` and collect fixed shapes;
3. independently enumerate nonnegative tuples summing to `m`, reconstruct
   the claimed images, and require exact set equality at `q=12`;
4. independently check the full 3432-element `q=14` composition image and
   primary rank/shape digest.

## Falsification conditions

The claim fails if any frozen count differs, any rank is missing or repeated,
rank/unrank is not an inverse, a generated class is not complement-fixed, an
exhaustively discovered fixed class is absent from the constructive image, or
the two implementations disagree on a deterministic digest.

## Scope

This protocol concerns height-two complete `q`-ary trees only.  It does not
claim the same composition indexing at larger height, and it does not change
the manuscript's query-policy assumptions.
