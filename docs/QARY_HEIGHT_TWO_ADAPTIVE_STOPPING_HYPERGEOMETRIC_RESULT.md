# Hypergeometric collapse of adaptive support stopping

Date: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol: `f33a3f8ea52fa0ebffc1b88c3747cf1b516a86b7`

## Theorem

For positive reduced price `eta=a/b`, the canonical globally optimal
adaptive policy continues at state `(n,r)` iff

`b*(m-r) > a*(m+n)`

and stops on equality. Let `T` be its number of draws.

If `eta>=1`, then `T=0`. If `0<eta<1`, the exact sharp deterministic
maximum is

`H=max(1, ceil((b*(m-1)-a*m)/a))`.

The bound is attained with positive probability by the path whose first draw
discovers one type and whose later draws repeat that type.

For `n>=1`,

`P(R_n=r)=C(m,r) C(n-1,r-1)/C(m+n-1,n)`.

Because discovery probability decreases on every path, current membership in
the continuation region is equivalent to never having stopped earlier.
Therefore

`P(T>n)=sum_{r:b(m-r)>a(m+n)} P(R_n=r)`.

Consequently:

`E[T]=sum_n sum_active P(R_n=r)`;

`E[R_T]=sum_n sum_active P(R_n=r)*(m-r)/(m+n)`;

`V*=sum_n sum_active P(R_n=r)*((m-r)/(m+n)-eta)`.

All sums terminate at `H-1`. The last identity also equals
`E[R_T]-eta E[T]` and the independent Bellman value.

## Proof

The parent theorem proves that `p(n,r)=(m-r)/(m+n)` strictly decreases after
both a stay and a discovery. Hence if a path is active at time `n`, it was
active at every earlier time; if it has crossed the boundary, it can never
return. The active probability at time `n` is therefore the unconditional
hypergeometric row mass below the integer boundary, establishing the survival
formula. Tail-sum expectation gives `E[T]); summing the conditional discovery
probability over attempted draws gives `E[R_T]); subtracting per-draw cost
gives `V*`.

For the horizon, every path has `r>=1` after its first draw. The longest
continuation keeps `r=1`, so the last possible attempted state satisfies
`b(m-1)>a(m+n)`. Exact integer solution of this strict inequality yields
`H`. The repeated-first-type path has positive probability, proving
sharpness.

## Prospectively sealed unseen families

All four horizon predictions passed exactly.

| case | `q` | price | sharp `H` | `E[T]` | `E[R_T]` | `V*` |
|---|---:|---:|---:|---:|---:|---:|
| A | 114 | `1/3` | 111 | 41.7931231996 | 24.4034128853 | 10.4723718187 |
| B | 118 | `3/5` | 38 | 17.4684719507 | 13.6681144375 | 3.1870312671 |
| C | 122 | `6/5` | 0 | 0 | 0 | 0 |
| D | 126 | `31/40` | 17 | 8.8740799240 | 7.8902564691 | 1.0128445280 |

Case D hit the preregistered equality
`p(17,1)=(63-1)/(63+17)=31/40`; the stop-on-tie policy took at most 17
draws. Displayed decimals are non-authoritative; the result JSON preserves all
fractions exactly.

## Independent verification

- The closed row-sum checker covered 580 price/arity settings through
  `q=120`, 113,954 active hypergeometric row terms, 13,077 survival tails,
  1,160 exact moments, and 580 exact values.
- A zero-production-import forward state-mass audit traversed 113,954 active
  states.
- An independent backward Bellman recursion evaluated 325,528 states.
- All three methods matched every value, moment, maximum horizon, and sealed
  family exactly.
- Four focused regression functions passed.
- Result SHA-256:
  `ef2b974fcc60944f1a3e763197f13f651f8bf2d4ec7a9fc7447fda007b9bafa3`.
- Audit SHA-256:
  `5192fa4f2bb92e6b135bc68ecf4a4465485d284113816a0bc71deb3ddfb84541`.

## Executable consequence

THEORICA can now return the exact adaptive stopping value, expected resource
use, expected terminal support, and a sharp worst-case draw cap using
independent hypergeometric rows. It no longer needs to propagate a branching
path distribution to certify those quantities.

## Fixed-q scope correction (2026-12-02 UTC)

The conditional height-two catalogue has central mass `T=m-n`, so the
proved coupling represents one fixed `q=2m` quotient only for
`0<=n<=m`. This report optimized the same transition law beyond `m`.
Those calculations remain exact for an abstract unbounded Polya extension,
but paths after `n=m` are not fixed-q height-two policies. The preserved
correction protocol is
`1c116016cd0b87f558e7931f9e47c70a1a349d3f`; the corrected theorem imposes
mandatory stopping at `n=m` and has sharp horizon
`min(m,H_infinity)`.

## Claim boundary

Hypergeometric tails and tail-sum expectations are classical. The bounded
contribution is their exact collapse of the proved adaptive height-two
query-policy process, the sharp algebraic horizon certificate, prospective
unseen-family validation, and three-way exact verification. The theorem
excludes zero price, risk-sensitive objectives, exogenous horizons, noisy
support observations, and higher height.
