# Exact adaptivity-onset gap

Date: 2026-12-03 UTC

Persistent branch:
`breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol:
`ffb6ca8bfcff0b07499861dab692ad434ba5e2f1`

## Result

The prospectively frozen theorem passed without retuning.  The qualitative
strict-adaptivity phase now has an exact quantitative first chamber.

Let `q=2m`, `m>=3`,

`L_m = 1/(2m-1)`

and

`B_m = min(2/(2m-1), m/(2(2m-1)))`.

For every rational `eta` in `[L_m,B_m]`, the adaptive advantage over the best
fixed budget is exactly

`G_m(eta) = m/C(2m-2,m-1) * (eta-L_m)`.

Thus the gain is zero at `L_m` and grows linearly in price in the first
chamber.  Its slope is the probability of the unique all-distinct state after
`m-1` draws.  This is a closed-form executable gap, not merely a proof of
strict inequality.

## Proof

At draw count `n<m`, every reachable state satisfies `r<=n`.  The discovery
probability `p(n,r)=(m-r)/(m+n)` decreases in both coordinates.  Its unique
minimum is

`p(m-1,m-1)=1/(2m-1)=L_m`.

The next smallest reachable value is `2/(2m-1)`, attained at
`(m-1,m-2)`.  Therefore, through that threshold, no state other than the
all-distinct state creates a strict difference from drawing to the cap.  At
the upper equality, stopping or drawing from `(m-1,m-2)` is value-neutral.

The fixed-budget marginal from `m-1` to `m` is

`E[R_m-R_(m-1)] = m/(2(2m-1))`.

Consequently budget `m` remains a best fixed policy exactly through the second
component of `B_m`.  These two independent ceilings explain the small cases:

- `m=3`: the fixed-budget marginal binds first;
- `m=4`: the two ceilings coincide;
- `m>=5`: the next state threshold binds first.

Finally, the closed support row gives

`P(R_(m-1)=m-1) = m/C(2m-2,m-1)`.

On that state, stopping avoids an expected final-draw loss of exactly
`eta-L_m`.  Every other strict contribution is zero in the chamber, proving
the formula.

## Prospectively sealed outcomes

| case | q | price | best fixed budget(s) | exact gap | decimal summary |
|---|---:|---:|---:|---:|---:|
| A | 166 | `1/110` | 83 | `1/5783773055153536355462596370912166360010757312400` | `1.729e-49` |
| B | 178 | `2/177` | 89 | `1/11440087123680035843577904835047874118894631741197000` | `8.741e-53` |
| C | 194 | `1/193` | 97 | `0` | `0` |
| D | 202 | `1/200` | 101 | `1/36040101873023286166824236816978845423317668365857585554664000` | `2.775e-62` |
| E | 6 | `3/10` | 2, 3 | `1/20` | `0.05` |
| F | 8 | `2/7` | 3, 4 | `1/35` | `0.0285714` |

All six predictions passed exactly.  Cases E and F independently exercised
the frozen small-`m` ceiling switch and coincidence.

## Verification

The primary implementation used exact forward state-mass propagation and
directly compared all admissible fixed budgets.

- 590 frozen grid settings for every `3<=m<=120`, plus six sealed cases;
- 1,457,525 positive-mass forward states;
- 1,457,525 exact continuation comparisons;
- 37,258 fixed-budget values; and
- 596 independently closed support rows.

The zero-primary-import audit used finite backward Bellman recursion and a
separately generated transition-row recurrence.

- 596 complete entries reconstructed;
- 1,530,849 Bellman states;
- 1,493,591 Bellman action comparisons;
- 1,494,187 row states; and
- every exact adaptive value, fixed optimum, budget tie, all-distinct
  probability, and gap matched.

Primary result SHA-256:
`3ce0c6d3eb49c233b524bf7953e7051dbcb82de7107b4f869e45bd99b8d4411a`.

Independent audit SHA-256:
`be0fa4fe0c9805f68fcd5d3d18006c0b1a20b1c05aa750235f0e257abd7131b8`.

Four focused regression functions passed under direct execution.  Hosted
exact-head validation is required before claiming the repository suite green.

## Executable consequence

THEORICA can now return the exact value of adaptivity at phase onset using one
binomial coefficient and one rational subtraction.  It can also invert the
formula inside the chamber: a requested gap `gamma` requires

`eta = L_m + gamma*C(2m-2,m-1)/m`,

provided that price does not exceed `B_m`; otherwise the first-chamber oracle
returns an explicit out-of-scope certificate rather than extrapolating.

Because `C(2m-2,m-1)` grows centrally like `4^(m-1)/sqrt(pi(m-1))`, the
initial slope is exponentially small.  The q=202 sealed result makes the
product consequence concrete: a mathematically real adaptive improvement can
be about `2.8e-62`, far below practical materiality.

## Limitations and novelty boundary

Central-binomial probabilities, hypergeometric rows, and one-step stopping
regret are classical ingredients.  The bounded claim is their exact
first-chamber specialization inside the already proved fixed-q policy quotient
and the resulting executable gap/inversion certificate.  No global gap law is
claimed above `B_m`.

The theorem assumes the height-two fixed-q quotient, exact support
observation, unit discovery reward, positive linear rational price, and
risk-neutral expectation.  It does not cover noisy support, nonlinear or
risk-sensitive objectives, higher height, practical speedup, or external
empirical performance.  PR #13 remains draft and unmerged; no external
submission is claimed.
