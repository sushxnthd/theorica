# Constructive indexing of every height-two complement-fixed class

Date: 2026-11-29 UTC  
Frozen protocol: `043c9f23de9252679255742f87c968b3300fc3e3`

## Result

The prospective claim passed.  For `q=2m`, complement-fixed height-two
classes are in bijection with weak compositions

`y_0 + ... + y_m = m`.

The corresponding child-type multiplicities are

- `a_i = a_(q-i) = y_i` for `0 <= i < m`; and
- `a_m = 2*y_m`.

Conversely, complement invariance forces exactly these equalities and the
even central multiplicity, so the map is bijective.  Representing a weak
composition by its `m` bar positions among `2m=q` slots gives an explicit
zero-based rank/unrank map over all `C(q,q/2)` fixed classes.  This turns the
previous counting theorem into an executable catalogue and exact uniform
sampler without rejection from the much larger ambient class set.

## Prospectively sealed evidence

| case | ambient classes | fixed/indexed classes | result |
| --- | ---: | ---: | --- |
| `q=11` | 705,432 | 0 | every ambient class exhaustively checked |
| `q=12` | 2,704,156 | 924 | every ambient class checked; exact set equality |
| `q=14` | 40,116,600 | 3,432 | every rank round-tripped; independent digest matched |

The zero-production-import audit visited 3,409,588 ambient shapes for
`q=11,12`.  At `q=12`, its fixed set was exactly the primary constructive
image.  At `q=14`, an independent combinations-based enumeration reproduced
all 3,432 images and the primary stream digest.

Deterministic commitments:

- primary result JSON SHA-256:
  `b8a6ff82795063c17c4d1ffbd9ad66df502e1fcb1a5b6e3862b7aa5bb4f2c588`;
- independent audit JSON SHA-256:
  `e614fce09f52f55ebd1fffc63938433264f08bed7fef2ac98ad38bc19ffc85aa`;
- `q=12` rank/shape stream SHA-256:
  `c252f12493862cb4cc995ad88376d7bef869ea9419b3482f33e03620424b7662`;
- `q=14` rank/shape stream SHA-256:
  `51adec86488629c42f9277302e35ae6498f77093539f730d6bc9f7450d3f25b7`.

Regressions at `q=8` and `q=10` also passed with 70 and 252 indexed classes.

## Executable consequence

Given an even arity and an integer rank in
`[0, C(q,q/2))`, the algorithm returns exactly one complement-fixed suffix
shape.  Ranking recovers the integer.  A uniform integer therefore samples a
uniform complement-fixed policy class, and a sequential scan enumerates every
candidate class exactly once before policy synthesis.

## Boundaries and novelty

Stars-and-bars, combination ranking, and the involution argument are
classical and are not claimed as standalone novelties.  The bounded result is
their constructive integration with the exact complete-tree suffix-shape and
query-policy quotient, plus prospectively frozen exhaustive falsification.
The indexing theorem is specific to height two.  It does not establish an
analogous product ranking at greater height, and it inherits every query-model
assumption stated in the manuscript.

No external submission, merge, or release was performed.
