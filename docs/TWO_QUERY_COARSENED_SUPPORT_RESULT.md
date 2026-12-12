# Two-query endpoint-transfer certificate under coarsened support

Date: 2026-12-12 UTC

Status: **PASS for the frozen bounded transfer test and independent exact
reconstruction; a universal transfer theorem remains unproved.**

## Bounded result

The frozen process hides a paired-support state `r in [L,U]`.  A first query
reveals only `novel` or `repeat`, after which the policy may query once more.
Writing

```text
x = Pr(first query),
y = Pr(first query and query again after novel),
z = Pr(first query and query again after repeat),
```

the feasible policy region is `0 <= y,z <= x <= 1`.  For every frozen opened
and sealed case, the exact minimax regret over all latent states equalled the
relaxation containing only `L` and `U`.  At least one endpoint-optimal policy
also satisfied every interior-state regret constraint exactly.

This is a prospective bounded transfer certificate, not a proof that endpoints
control every catalogue, interval, price, or longer horizon.

## Evidence

- 70,928 exact opened price cases across 2,860 intervals, with `2<=P<=16`,
  `0<=n<=12`, every interval of width at least two, every current/next-step
  threshold, and every adjacent midpoint.
- 408 sealed cases in four unseen families, including `P=65,537` and
  `P=439,243,762,050,048`.
- The primary solver minimizes the upper envelope of the two endpoint regrets
  over the square-pyramid policy polytope and checks every interior state.
- A zero-production-import audit independently reconstructed every opened and
  sealed case with separately written exact rational geometry.
- Primary evidence SHA-256:
  `eea919ddafd78ab88f3479597f215210a38693c1e685cb41e2baa2a671dc91cb`.
- Independent audit SHA-256:
  `3418cb6cfb14106de0a8bf8fa60ac80b5be8604ac958468642b450a6736df7e4`.
- Frozen protocol SHA-256:
  `e83fcd16f1439c1ed5982e6dfb7438dbe47353f60b968101d2aa0dbf4016e6b5`.

The first generic independent LP reconstruction was stopped after one minute:
it produced no artifact and was needlessly expensive.  The replacement uses
the exact fact that the maximum of two affine endpoint losses over the policy
pyramid is minimized at a pyramid vertex or an equality-plane intersection
with one of its eight edges.  This changes runtime, not the acceptance rule.

## Preserved falsifications

No fixed ordering between the two second-query probabilities is valid.

- At `(P,n,L,U,eta)=(2,2,0,2,1/10)`, the exact endpoint policy is
  `(x,y,z)=(1,1,1/5)` with regret `3/25`; the interior regret is `17/200`.
  Requiring repeat-continuation to dominate novel-continuation is suboptimal.
- At `(3,2,0,2,1/12)`, the exact endpoint policy is
  `(x,y,z)=(1,9/10,1)` with regret `3/200`; the interior regret is `1/300`.
  The reverse ordering also fails as a universal restriction.

Thus endpoint transfer in the tested horizon cannot be explained by a simple
monotone ordering of outcome-contingent continuation probabilities.

## Executable consequence

A two-query reasoner may solve the endpoint game using at most thirteen exact
rational policy candidates, then validate all latent states before returning a
certificate.  It must fail closed if any interior state exceeds the endpoint
value.  The bounded result justifies this verifier-backed fast path on the
tested domain; it does not justify deleting the interior validation.

## Research-quality gates

### Significance

**UNKNOWN beyond a substantive bounded transfer and two sharp
falsifications.**  The one-query endpoint law survived the first information-
value extension on 71,336 prospective exact cases, but neither natural policy
ordering explains it.  The contribution is too incremental unless the next
run proves a structural endpoint theorem or finds the smallest higher-horizon
failure.

### Competitive position

**UNKNOWN.**  No new novelty claim is made.  The underlying occupancy stopping
law is classical, and the current evidence is an internal exact transfer
certificate.  A field-level claim requires a proof and comparison with robust
partially observed stopping and interval-MDP results.

### Evidence

**PASS for the frozen bounded scope.**  Exact arithmetic, all interior states,
unseen large catalogues, two opposite monotonicity falsifiers, focused
regressions, and a zero-import reconstruction agree.  Universality, horizon
three, noisy observations, and deployed value remain untested.

## Next decisive test

Do not enlarge this grid.  Either prove that the endpoint relaxation always
admits a full-state-optimal certificate at horizon two without imposing an
ordering on `(y,z)`, or freeze the smallest horizon-three process and seek an
interior-state counterexample.  Failure to obtain a proof or falsifier in the
next substantive run changes the experiment; a second such run kills this
transfer direction.
