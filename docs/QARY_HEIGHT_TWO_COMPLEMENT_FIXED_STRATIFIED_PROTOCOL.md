# Frozen protocol: stratified height-two complement-fixed indexing

Date frozen: 2026-11-29 UTC

## Question

For even arity `q=2m`, the existing constructive theorem identifies every
complement-fixed height-two class with a weak composition

`y_0 + ... + y_m = m`.

Can the classes be counted, ranked, and sampled exactly after conditioning on
the central child multiplicity, and does that multiplicity have a sharp
asymptotic law?

## Prospective theorem

Let `T=y_m`, so the central child type `m` occurs `C=2T` times.  Under the
uniform distribution on complement-fixed classes, freeze the predictions

`count(T=t) = C(2m-t-1,m-1)` for `0 <= t <= m`,

`P(T>=t) = C(2m-t,m) / C(2m,m)`,

`E[C] = 2m/(m+1)`, and

`Var(C) = 4m^2(2m+1) / ((m+1)^2(m+2))`.

For each fixed `t`, the stratum is bijective with weak compositions of
`m-t` into `m` parts.  Lexicographic stars-and-bars rank/unrank must therefore
give a gap-free index of length `C(2m-t-1,m-1)`.

For every fixed nonnegative integer `t`, freeze the limiting prediction

`P(T=t) -> 2^(-t-1)` as `m -> infinity`.

## Sealed exact checks

- `q=16`: the unopened stratum counts must be
  `[6435,3432,1716,792,330,120,36,8,1]`.
- `q=18`: the unopened stratum counts must be
  `[24310,12870,6435,3003,1287,495,165,45,9,1]`.
- `q=20`: all `184756` global ranks must map into exactly one stratum; every
  local stratum rank must round-trip and the concatenated strata must equal
  the global constructive image.
- A zero-production-import checker must independently regenerate the three
  histograms, all stratum stream commitments, the exact first two moments,
  and the `q=20` image commitment.

## Falsifiers

The theorem fails if any predicted stratum count differs, a local index has a
gap or collision, a shape occurs in two strata, the union differs from the
global constructive image, either exact moment differs, or the independent
checker disagrees with any stream commitment.

## Claim boundary

This protocol concerns complement-fixed complete-tree height-two classes under
the existing explicit-sentinel quotient.  It does not predict minimax values,
general height, arbitrary observation encodings, or empirical performance.
The composition and limiting geometric identities are classical and are not
claimed as standalone novelty.
