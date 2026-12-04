# Frozen protocol: pathwise conditional-support coupling

Date frozen: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent result: `eeb5da10f4ff9ad40c62d816af01d6a775a75bce`

## Question

The preceding theorem identifies each conditional support row separately as a
hypergeometric law.  Can all central-mass conditions be coupled on one
probability space so that support evolves monotonically, with an exact local
transition rule and an executable chance-constrained resource policy?

## Prospectively frozen theorem

Let `q=2m`.  Start a Polya urn with one ball of each of `m` colours.  After
`n` draws with replacement and same-colour reinforcement, let `Y_i(n)` be the
number of times colour `i` has been drawn and let

`R_n = |{i:Y_i(n)>0}|`.

For every `n>=0`, `Y(n)` is uniform over the weak compositions of `n` into
`m` coordinates.  Therefore `R_n` is exactly the positive noncentral support
of a uniformly sampled reusable height-two class conditioned on central mass
`T=m-n` whenever `0<=n<=m`.

Moreover `R_n` is a time-inhomogeneous Markov chain with only two transitions:

`P(R_(n+1)=r+1 | R_n=r) = (m-r)/(m+n)`,

`P(R_(n+1)=r | R_n=r) = (n+r)/(m+n)`.

Consequently `R_n` is nondecreasing pathwise.  Hence conditional support is
first-order stochastically nonincreasing in central mass `t`, and for every
hard child-type budget `B` the exact violation risk

`P(R_n>B) = sum_(r>B) C(m,r) C(n-1,r-1) / C(m+n-1,n)`

is monotone in `n`.  A planner may sample the complete conditional frontier
with one urn trajectory and may find any chance-constrained central-mass
boundary by monotone search rather than recomputing unrelated rows.

## Sealed unseen checks

All cases below are outside the preceding `q<=50` validation range.

| `q` | `t` | `n` | state `r` | grow probability | stay probability | budget `B` | predicted violation risk |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 52 | 0 | 26 | 13 | `1/4` | `3/4` | 13 | `66301364461/148835093922` |
| 54 | 10 | 17 | 11 | `4/11` | `7/11` | 11 | `35080635/117285338` |
| 58 | 22 | 7 | 5 | `2/3` | `1/3` | 5 | `7605/11594` |
| 60 | 15 | 15 | 10 | `4/9` | `5/9` | 10 | `1127893665/2612632012` |

The corresponding conditional catalogue totals are respectively
`247959266474052`, `421171648758`, `6724520`, and `229911617056`.

## Independent checks

1. The primary checker must prove the uniform-composition update algebraically,
   verify both transition probabilities, propagate the Markov chain from
   `R_0=0`, and match every closed-form row through `q=60`.
2. A zero-production-import audit must enumerate weighted urn states by dynamic
   programming, without importing the primary implementation, and recover the
   same path marginals, transitions, sealed risks, and deterministic digests.
3. Direct sequence enumeration must reproduce every path marginal for all
   `m<=6` and `n<=m`; direct weak-composition enumeration must agree through
   `q=16`.
4. For every `m<=30`, every budget risk must be nondecreasing in `n`; all
   adjacent marginal rows must satisfy the frozen two-transition recurrence.
5. Primary and audit artifacts must reproduce byte-for-byte.  Any mismatch is
   a falsification and must be retained; this protocol cannot be weakened after
   outcomes are opened.

## Claim boundary

Polya urns, Dirichlet-multinomial uniformity at unit concentration, and
occupancy chains are classical.  The bounded claim is their exact pathwise
identification inside the proved height-two complement-fixed query-policy
quotient, giving one executable sampler and a monotone chance-constrained
resource boundary across all central-mass conditions.  No higher-height law,
empirical runtime gain, or external-loss optimality is claimed.
