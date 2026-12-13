# Pathwise Polya coupling of every conditional-support row

Date: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol: `714772d6c74e0845b38c0b9526859abb30dd4886`

## Theorem

Let `q=2m`.  Initialize a Polya urn with one ball of each of `m` colours,
draw with replacement and same-colour reinforcement, and let `Y_i(n)` be the
number of draws of colour `i` after `n` steps.  Then `Y(n)` is uniform over
the weak compositions of `n` into `m` coordinates.  Hence, for `0<=n<=m`,

`R_n = |{i:Y_i(n)>0}|`

has exactly the positive noncentral-support law of a uniformly sampled
reusable height-two class conditioned on central mass `T=m-n`.

The whole family is therefore coupled by one nondecreasing path.  Conditional
on `R_n=r`, its only transitions are

`P(R_(n+1)=r+1 | R_n=r) = (m-r)/(m+n)`

and

`P(R_(n+1)=r | R_n=r) = (n+r)/(m+n)`.

To prove uniformity, every ordered draw sequence ending at composition `y`
has reinforced numerator `product_i y_i!`; there are
`n!/product_i y_i!` such sequences.  Their product is `n!`, independent of
`y`, and the common denominator is the rising factorial `(m)_n`.  Given
support `r`, the `m-r` unseen colours have unit urn weight while the occupied
colours have total weight `n+r`, proving the two transitions.

## Executable consequence

Support is nondecreasing pathwise as noncentral mass `n` grows, so it is
first-order stochastically nonincreasing in central mass `t`.  For any hard
budget `B`, the exact violation probability

`sum_(r>B) C(m,r) C(n-1,r-1) / C(m+n-1,n)`

is monotone in `n`.  THEORICA can therefore:

1. sample every conditional support frontier with one urn trajectory;
2. update its support prior using only the current `(n,r)` state; and
3. locate a chance-constrained central-mass boundary by monotone search,
   rather than independently enumerating or sampling every condition.

## Prospectively sealed unseen families

All frozen predictions passed exactly.

| `q` | `t` | state | grow / stay | budget | exact violation risk | conditional total |
|---:|---:|---:|---:|---:|---:|---:|
| 52 | 0 | 13 | `1/4` / `3/4` | 13 | `66301364461/148835093922` | 247,959,266,474,052 |
| 54 | 10 | 11 | `4/11` / `7/11` | 11 | `35080635/117285338` | 421,171,648,758 |
| 58 | 22 | 5 | `2/3` / `1/3` | 5 | `7605/11594` | 6,724,520 |
| 60 | 15 | 10 | `4/9` / `5/9` | 10 | `1127893665/2612632012` | 229,911,617,056 |

## Independent verification

- The primary checker propagated the Markov law and matched all 495 closed
  rows through `q=60`.
- It checked 4,525 feasible local transitions and 10,415 budget-monotonicity
  comparisons.
- Direct reinforced-sequence enumeration matched 27 `(m,n)` rows through
  `m=6`; direct weak-composition enumeration matched 44 rows through `q=16`.
- A zero-production-import audit used integer path weights rather than the
  closed hypergeometric formula.  It independently matched all 495 rows,
  10,415 monotonicity checks, every sealed fraction, and every row digest.
- Four targeted tests, targeted Ruff, and the complete 367-test repository
  regression passed.

Primary artifact SHA-256:
`6e584774cca10024b0f6b24db54e972521c01117c58bd1baad707d704829f83b`.

Independent audit SHA-256:
`c186fc177e68cf036141c8b9378a4153a3f46d16a1809f3b4f6f12d1e1f4b18a`.

## Claim boundary

Polya urns, the unit-parameter Dirichlet-multinomial law, uniform weak
compositions, and occupancy chains are classical.  The bounded contribution
is their exact pathwise identification inside the proved height-two
complement-fixed query-policy quotient and the resulting executable
whole-frontier sampler and chance-constrained resource boundary.  The theorem
does not apply at higher height, establish empirical speedups, optimize an
unspecified external loss, or constitute external mathematical review.
