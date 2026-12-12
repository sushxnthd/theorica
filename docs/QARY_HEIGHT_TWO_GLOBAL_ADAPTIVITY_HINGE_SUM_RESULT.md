# Global height-two adaptivity hinge sum

Date: 2026-12-10 UTC

Status: **passed within the frozen scope**.

Frozen protocol commit:
`be98e1bfa3e8403640314d2ce3c4686104a04fc8`.

## Theorem

Let `q=2m`, `m>=2`, and let `R_n` denote the support state before query
`n+1`. Write

```text
pi(m,n,r) = P(R_n=r),
p(m,n,r)  = (m-r)/(m+n),
F_m       = m/[2(2m-1)].
```

For every `0<=eta<=F_m`, the exact adaptive advantage over the best fixed
policy is

```text
sum_{n=0}^{m-1} sum_r pi(m,n,r) [eta-p(m,n,r)]_+.
```

The optimal executable policy continues exactly when the current discovery
probability is strictly greater than `eta`; ties stop. For `eta<F_m`, fixed
budget `m` is uniquely optimal. At the sharp boundary `eta=F_m`, budgets
`m-1` and `m` tie.

This closes the complete best-fixed-`m` price phase in one expression and
strictly subsumes the preceding nine separately proved chamber laws.

## Proof mechanism

Both successors of `(n,r)` have strictly smaller discovery probability:

```text
(m-r)/(m+n+1)       < (m-r)/(m+n),
(m-r-1)/(m+n+1)     < (m-r)/(m+n).
```

Consequently the first nonpositive net marginal is an absorbing stopping
certificate. Against a full `m`-query reference trajectory, adaptive stopping
removes exactly the negative suffix, whose expectation is the positive-part
sum above. Separately,

```text
V_n-V_(n-1) = m(m-1)/[(m+n-1)(m+n-2)] - eta
```

decreases with `n`; its final value is `F_m-eta`. This proves the fixed-policy
identity and makes `F_m` the exact comparator boundary.

## Prospective evidence

- 4,369 settings covered every exact linearity chamber for `2<=m<=40`.
- 528 additional settings covered six frozen prices for every `41<=m<=128`.
- All six sealed cases passed, including prime arities `131,137,149,163,197`
  and the sharp small case `m=2`.
- All 279 explicit recovery checks for the previous nine chamber laws passed.
- The primary run checked 4,903 settings, 3,849,047 forward states, and
  683,006 pathwise monotonicity inequalities.
- The zero-primary-import audit independently reconstructed all 4,903 entries,
  4,153,866 Bellman states, 419,902 recursive transition states, and 804,204
  pathwise inequalities over 132 distinct arities.
- Normal and optimized audit artifacts were byte-identical.
- Six focused tests and the complete 445-test suite passed.

Artifact commitments:

- grid SHA-256:
  `ea399d9691552ede3be1656e0c4c7cc38af22f950ee9abd546a456843f8b68d3`;
- full uncompressed result SHA-256:
  `90489ea02b5efd5b38b406a4a1e0938de0b60d938f89e8277ebc1da6d7f1179e`;
- deterministic gzip SHA-256:
  `3b89829c3ecb5d2c014acf0dcbc64aa2bb18f7a4ab3fa71dffeb27232a86dd71`;
- summary SHA-256:
  `d93bf8e40331417caf38e71f85b7af6b06dded7db438ebedc3644d6605ed2da3`;
- independent audit SHA-256:
  `c9d9b2159f841766b0eb8e80fe0b1f8dfddb37956e880e70a80e9e934de3b231`.

## Preserved falsification boundary and audit corrections

At the frozen out-of-scope control `m=23` and
`eta=F_m+1/[100(2m-1)]`, budget 22 is uniquely optimal. The global formula is
therefore refused as an advantage over the *best* fixed policy above `F_m`.

The first independent-audit executions exposed an unreachable zero-mass
state lookup and noncanonical signature ordering. Both were audit-only
implementation defects, were corrected before a passing audit, and did not
alter the theorem, protocol, primary output, sealed outcomes, or hashes of the
primary result.

## Limitations

The theorem is confined to the exact fixed-`q`, height-two quotient, exact
support observation, unit discovery reward, and positive linear query price.
It does not establish the corresponding best-fixed comparison above `F_m`,
noisy-support robustness, a higher-height transfer, empirical materiality, or
standalone novelty for the classical occupancy distribution. External
mathematical review and a focused prior-art audit remain open.
