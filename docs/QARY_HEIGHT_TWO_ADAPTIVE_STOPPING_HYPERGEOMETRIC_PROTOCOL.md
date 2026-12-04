# Frozen protocol: hypergeometric collapse of adaptive support stopping

Date frozen: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent adaptive theorem:
`5b6042b37cd242a90675744351fc7158c08ec0a7`

## Objective

Strengthen the exact adaptive support-discovery threshold into closed formulas
for its maximum horizon, survival law, expected draws, expected terminal
support, and optimal value.  The result must eliminate forward path
propagation and use only independent conditional support rows.

At state `(n,r)`, the proved discovery probability is

`p(n,r)=(m-r)/(m+n)`.

For positive rational price `eta=a/b` in lowest terms, the canonical policy
continues exactly when

`b*(m-r) > a*(m+n)`

and stops on equality.

## Prospectively frozen theorem

Let `T` be the number of draws taken by the canonical stop-on-tie optimal
policy.

### Exact deterministic maximum horizon

- If `eta>=1`, then `T=0`.
- If `0<eta<1`, then
  `T <= H=max(1, ceil((b*(m-1)-a*m)/a))`.
- The bound is sharp: the path whose first draw discovers one type and every
  later draw repeats it has positive probability and attains `T=H`.

### Hypergeometric survival collapse

For `n>=1`, the unconditional support row is

`P(R_n=r)=C(m,r) C(n-1,r-1) / C(m+n-1,n)`.

Because `p(n,R_n)` decreases on every path, being in the continuation region
at time `n` is equivalent to never having stopped earlier.  Therefore

`P(T>n)=sum_{r: b(m-r)>a(m+n)} P(R_n=r)`.

The `n=0` row is the point mass `R_0=0`.

### Exact moments and value

With active row set `A_n={r:b(m-r)>a(m+n)}`:

`E[T]=sum_{n=0}^{H-1} sum_{r in A_n} P(R_n=r)`.

`E[R_T]=sum_{n=0}^{H-1} sum_{r in A_n} P(R_n=r) p(n,r)`.

The optimal scaled value is

`V*=sum_{n=0}^{H-1} sum_{r in A_n} P(R_n=r) (p(n,r)-eta)`

and must equal `E[R_T]-eta E[T]` and the independent backward Bellman value.

These formulas require `O(mH)` exact row terms and no path-state
probability propagation.

## Prospectively sealed unseen families

No moment, value, or row-tail output for these arities is opened before this
protocol is durable.

| case | `q` | `eta` | frozen horizon prediction | regime |
|---|---:|---:|---:|---|
| A | 114 | `1/3` | `H=111` | long strict horizon |
| B | 118 | `3/5` | `H=38` | short interior horizon |
| C | 122 | `6/5` | `H=0` | immediate stop |
| D | 126 | `31/40` | `H=17` | exact boundary at `(17,1)` |

Case D is constructed so
`(63-1)/(63+17)=62/80=31/40`.  The canonical policy must stop on this
equality, and the repeated-first-type path must attain exactly 17 draws.

## Independent verification

- Primary: evaluate the closed hypergeometric row sums directly.
- Independent audit: forward exact state-mass propagation under the threshold,
  without importing the row-sum implementation.
- Third check: backward finite Bellman recursion beyond `H`.
- Exhaustively compare all three exact values, moments, and maximum horizons
  through `m=60` over strict, immediate-stop, and exact-boundary prices.
- Preserve any disagreement, empty row, off-by-one horizon, or unreachable
  claimed extremizer.

## Falsification and scope

Any path exceeding `H`, any survival-tail mismatch, any moment/value
disagreement, any failure of sharpness, or any sealed-case mismatch falsifies
the theorem.

The result retains the parent assumptions: height-two Polya coupling, exact
support observation, constant value per discovery, constant positive
per-draw cost, and risk-neutral expectation.  It does not cover zero price,
exogenous horizons, noisy support, risk-sensitive objectives, or higher
height.  Hypergeometric tails and tail-sum expectations are classical; the
bounded contribution sought here is their exact collapse of the proved
adaptive query-policy planner and the sharp algebraic horizon certificate.
