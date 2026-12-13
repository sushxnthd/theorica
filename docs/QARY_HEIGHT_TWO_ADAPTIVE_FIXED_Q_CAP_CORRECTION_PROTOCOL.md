# Frozen protocol: fixed-q cap correction for adaptive support stopping

Date frozen: 2026-12-02 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Parent unbounded-extension result:
`59d39f19318ae73f2b2207f969a49f22efb0c255`

## Preserved scope falsification

The proved Pólya coupling identifies the conditional reusable height-two catalogue
only for noncentral mass `n in {0,...,m}`, because central mass is
`T=m-n`.  The two most recent adaptive reports instead optimized the same
Pólya transition law for all `n>=0` and reported paths with `n>m`.

Those computations are not discarded: they remain valid for the abstract
unbounded Pólya support process.  They are not, however, policies inside one
fixed-`q=2m` height-two class after `n=m`.  This protocol freezes the
correction before any new capped moment, value, or holdout output is opened.

## Corrected decision problem

At state `(n,r)`, with `0<=n<=m`, a draw discovers a new type with
probability

`p(n,r)=(m-r)/(m+n)`.

A discovery earns value `v>0`, every draw costs `c>0`, and
`eta=c/v=a/b` is reduced.  The planner may adapt after each observation but
must stop at `n=m`.  This is the largest adaptive policy class justified by
the fixed-`q` height-two quotient.

## Prospectively frozen theorem

For `n<m`, the globally optimal action is unchanged:

- continue iff `b*(m-r)>a*(m+n)`;
- stop iff `b*(m-r)<a*(m+n)`;
- on equality, stop or take exactly one final draw and then stop, subject to
  the hard cap.

At `n=m`, stopping is mandatory.

Let `H_infinity` be the unbounded-extension sharp horizon,

- `H_infinity=0` if `eta>=1`;
- otherwise
  `H_infinity=max(1,ceil((b*(m-1)-a*m)/a))`.

Then the sharp fixed-`q` maximum draw count is

`H_q=min(m,H_infinity)`.

Sharpness is witnessed by the positive-probability path that discovers one
type on the first draw and repeats it thereafter, unless immediate stopping
applies.

For `0<=n<m`, membership in the continuation region is still equivalent to
survival through time `n`.  With the unconditional hypergeometric support row

`P(R_n=r)=C(m,r)C(n-1,r-1)/C(m+n-1,n)` for `n>=1`,

and the point mass `R_0=0`, the exact capped quantities are

`P(T>n)=sum_{r:b(m-r)>a(m+n)}P(R_n=r)`;

`E[T]=sum_{n=0}^{H_q-1}sum_active P(R_n=r)`;

`E[R_T]=sum_{n=0}^{H_q-1}sum_active P(R_n=r)p(n,r)`;

`V_q^*=E[R_T]-eta E[T]`.

The adaptive fixed-`q` value must dominate the best fixed budget over exactly
`n in {0,...,m}`.  No comparison to budgets above `m` is admissible.

## Prospectively sealed unseen families

No capped moment, value, terminal distribution, or adaptive-gain output for
these cases is opened before this protocol is durable.

| case | `q` | `eta` | frozen `H_infinity` | frozen `H_q` | regime |
|---|---:|---:|---:|---:|---|
| A | 128 | `1/4` | 188 | 64 | cap binds strongly |
| B | 130 | `3/5` | 42 | 42 | endogenous stop before cap |
| C | 134 | `2/5` | 98 | 67 | cap binds |
| D | 138 | `6/5` | 0 | 0 | immediate stop |

## Independent verification

- Primary: exact capped hypergeometric row sums and exact best fixed-budget
  maximization on `0<=n<=m`.
- Independent audit: forward rational state-mass propagation with mandatory
  absorption at `n=m`, without importing the row-sum implementation.
- Third check: backward finite Bellman recursion with terminal value zero at
  `n=m`.
- Exhaustively compare action sets, survival probabilities, moments, values,
  sharp horizons, and adaptive-versus-fixed dominance through `m=70`.
- Preserve the uncapped/capped differences as explicit falsification evidence.

## Falsification and claim boundary

Any state beyond `n=m` counted as a fixed-`q` policy state, any capped path
exceeding `m`, any mismatch among the three exact implementations, any
adaptive value below the best admissible fixed budget, or any sealed-case
mismatch falsifies the correction.

The corrected result is bounded to the fixed-`q` height-two quotient, exact
support observation, linear reward and cost, positive price, and risk-neutral
expectation.  The earlier formulas beyond `m` describe an abstract unbounded
Pólya extension only and must be labelled as such in the result, manuscript,
and evidence ledger.
