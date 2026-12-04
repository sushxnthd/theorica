# Exact eighth adaptivity chamber

Date: 2026-12-04 UTC

Frozen protocol: `535833888dd683f996beab36eace4438a08197e1`.

## Theorem

For `q=2m`, `m>=10`, let

```text
B_m = 4/(2m-2),       Q_m = 4/(2m-3),
F_m = m/(2(2m-1)),    D_m = binom(2m-2,m-1).
```

The exact endpoint order is `A_m<B_m<Q_m<F_m`. For every
`B_m<=eta<=Q_m`, the unique best fixed budget remains `m`. Relative to the
proved seven-hinge law, the adaptive advantage gains exactly

```text
[m(m-1)(m-2)(m-3)^2(m-4)/(24D_m)](eta-B_m).
```

The coefficient is the closed support-row mass

```text
P(R_(m-2)=m-4)
 = binom(m,m-4) binom(m-3,m-5) / binom(2m-3,m-2)
 = m(m-1)(m-2)(m-3)^2(m-4)/(24D_m).
```

State `(m-2,m-4)` ties at `B_m` and is the sole newly negative state above
it. State `(m-3,m-4)` ties at `Q_m`, proving the sharp upper boundary.

## Sharp arity boundary

The lower scope changes from `m>=9` to `m>=10`. At `m=9`,

```text
B_m = 1/4 < F_m = 9/34 < Q_m = 4/15.
```

The excluded-scope control at `eta=F_m` returned co-optimal fixed budgets
`[8,9]`. Thus the fixed comparator changes before the next state threshold,
and the unique-budget eighth-chamber theorem cannot cover the full
state-defined interval at `m=9`.

## Prospective verification

The primary exact sweep passed:

- 795 grid settings over every `10<=m<=168`;
- five sealed unseen cases, including both endpoints and first-scope `m=10`;
- 4,013,348 exact forward states/action comparisons;
- 72,289 fixed-budget values; and
- grid SHA-256
  `a83d03532925f437bcb0f357c654ef584f8bef747c176a0c8723f6e57640c876`.

The zero-primary-import audit independently reconstructed:

- all 800 in-scope entries;
- 4,159,687 backward Bellman states;
- 4,088,198 recursive transition-row states;
- all five sealed cases and the `m=9` collision; and
- byte-identical normal and `python -O` artifacts.

All five focused regressions passed under a direct test-function runner;
Python compilation and `git diff --check` passed. The runner did not expose
the `pytest` package, so no new full local-suite count is claimed; exact-head
hosted workflows remain the authoritative complete-suite gate.

- Full result SHA-256:
  `e60e6b89f83bb7b31b1d76ea22c9b3208db850eac64384bb1297c9add54af941`.
- Deterministic gzip archive SHA-256:
  `7011df5c9a1043fb21e0ffef766e9cf474db5a5be02891d9280bad1914147206`.
- Primary summary SHA-256:
  `8bfb6b370bcea29da93d1f79acdf571ef50ac0d4a1f0f6085b54825a53a07741`.
- Independent audit SHA-256:
  `eab529a64d2400acf9deb08c05d54fcadf6e3d2105f7ce857697c374ab2fc5bd`.

The durable repository stores the 1.58 MB raw result as deterministic gzip to
avoid transport-layer truncation. `gzip -dc` reproduces the exact committed
uncompressed SHA above.

## Executable consequence

Within the eighth chamber, a reasoning system can compute the exact optimal
adaptive advantage in constant time from one central binomial coefficient,
retain the unique fixed-budget comparator, and emit two refusal certificates:
`(m-3,m-4)` blocks extrapolation above `Q_m`, while the `m=9` fixed-policy
collision blocks extension to smaller arity.

## Limitations

The theorem is confined to the proved height-two fixed-`q` quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=10`. It does not establish a ninth chamber, practical
large-arity materiality, noisy-support robustness, a higher-height result,
external mathematical review, or standalone novelty for the classical
occupancy mass identity.
