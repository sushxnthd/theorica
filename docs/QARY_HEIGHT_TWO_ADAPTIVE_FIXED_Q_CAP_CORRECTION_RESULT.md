# Fixed-q cap correction for adaptive support stopping

Date: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen correction protocol:
`1c116016cd0b87f558e7931f9e47c70a1a349d3f`

## Preserved falsification

The conditional height-two catalogue has central mass `T=m-n`, so its proved
Pólya coupling represents a fixed `q=2m` class only for `0<=n<=m`. The prior
adaptive reports allowed all `n>=0`; their calculations remain exact for an
abstract unbounded Pólya extension, but any reported path after `n=m` is not a
policy inside the original fixed-q quotient.

This is a claim-boundary correction, not a deletion. The unbounded artifacts
are retained and are now explicitly labelled as extension evidence.

## Corrected theorem

For positive price `eta=a/b`, at a state `(n,r)` with `n<m`, continue iff

`b*(m-r) > a*(m+n)`

and stop on equality. At `n=m`, stopping is mandatory. The local threshold
proof is unchanged because discovery probability decreases after either
transition. The sharp fixed-q maximum is

`H_q=min(m,H_infinity)`,

where `H_infinity=0` for `eta>=1` and otherwise

`H_infinity=max(1,ceil((b*(m-1)-a*m)/a))`.

The repeated-first-type path has positive probability and proves sharpness
when the cap or endogenous boundary is positive.

For every `0<=n<H_q`, survival is the unconditional hypergeometric row mass
in the continuation region. Consequently the capped expected draws, expected
terminal support, and value are the same finite row sums as before, truncated
at `H_q`. The admissible fixed baseline is exactly `n in {0,...,m}`.

## Prospectively sealed unseen families

All four frozen horizon predictions passed.

| case | `q` | price | `H_infinity` | corrected `H_q` | `E[T]` | fixed-q value |
|---|---:|---:|---:|---:|---:|---:|
| A | 128 | `1/4` | 188 | 64 | 61.8086306330 | 16.2818453892 |
| B | 130 | `3/5` | 42 | 42 | 19.2838107125 | 3.4917179078 |
| C | 134 | `2/5` | 98 | 67 | 39.1646200492 | 9.3187719255 |
| D | 138 | `6/5` | 0 | 0 | 0 | 0 |

Displayed decimals are summaries only; the JSON retains exact fractions.
In case A, the invalid unbounded continuation inflated value by about
`0.0319731881`. In case C the inflation is positive but only about
`6.56e-16`; the exact nonzero fraction is preserved in the artifact. Cases B
and D never reach the cap, so capped and extension values coincide.

The corrected adaptive policy weakly beat the best admissible fixed budget in
all four cases. Its exact gains were approximately `0.0298768853`,
`0.0121998355`, `0.0330576398`, and `0`.

## Independent verification

- The primary hypergeometric implementation checked 941 price/arity settings
  through `m=70`, 230,158 active row terms, and 941 exact adaptive-versus-fixed
  dominance comparisons. The cap bound in 269 settings; adaptive gain was
  strict in 695.
- An independent forward rational state-mass implementation checked 198,099
  positive-mass active states.
- A finite-cap backward Bellman recursion evaluated 693,299 states and made
  664,947 exact action-set checks. It matched every sealed value, moment,
  survival probability, horizon, and local threshold.
- Four focused regression functions passed when run directly. The local
  runner did not provide the `pytest` executable, so full repository pytest is
  deferred to hosted CI and is not claimed here.
- Primary artifact SHA-256:
  `979cbed3e738f4d13789caeb2437bc1cbdf886602b84e296c247640173a8ea47`.
- Independent audit SHA-256:
  `63a8d327bb927448486989bcd3794dc457f6366a1d4fbce88ecb0f7e9a322165`.

## Executable consequence and boundary

THEORICA now returns a fixed-q-safe adaptive certificate: state, exact
discovery probability, integer threshold comparison, mandatory cap, exact
resource moments, and exact dominance against every admissible fixed budget.
It refuses to treat `n>m` as a height-two policy state.

The result assumes the fixed-q height-two quotient, exact support observation,
positive linear price, constant discovery value, and risk-neutral expectation.
The earlier unbounded process remains mathematically valid as an abstract
Pólya extension only. Neither result covers noisy support, risk-sensitive
objectives, higher height, or external empirical performance.
