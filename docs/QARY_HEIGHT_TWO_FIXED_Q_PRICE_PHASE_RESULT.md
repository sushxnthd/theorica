# Exact fixed-q adaptive price phase law

Date: 2026-12-03 UTC

Persistent branch:
`breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

Frozen protocol:
`ca919ddf8445fd7a0b15d59d2ad9de471a67de44`

## Preserved protocol falsification and scope correction

Hosted full-suite validation falsified the protocol's claim at `m=2`.
There, `U_2=1/4<L_2=1/3`, so the proposed ordered middle phase does not
exist.  The support state after one draw is deterministic, and the adaptive
value equals a best fixed-budget value for every positive price.  The result
therefore treats `q=4` as a degenerate zero-adaptivity exception and asserts
the ordered three-phase theorem only for `m>=3`.

The failed exact-head run and its counterexample are preserved; the correction
was made before any claim of hosted success.

## Theorem

Let `q=2m`, `m>=3`, and let a draw from state `(n,r)` discover a new
child type with probability

`p(n,r)=(m-r)/(m+n)`,

under the fixed-q height-two cap `0<=n<=m`.  With unit discovery value and
positive per-draw price `eta`, define

`L_m=1/(2m-1)` and `U_m=(m-1)/(2m)`.

Then:

1. If `0<eta<=L_m`, a full-budget policy is optimal.  At equality, its only
   non-strict decision is the final all-distinct state.  The adaptive value
   equals the best fixed-budget value at `n=m`.
2. If `L_m<eta<U_m`, the optimal policy is genuinely state-dependent and
   strictly beats every fixed budget in `{0,...,m}`.
3. If `eta>=U_m`, the abstract unbounded Pólya optimum stops no later than
   `m`, so the fixed-q and extension values coincide.  If `eta<U_m`, the
   extension value is strictly larger.
4. If `eta>=1`, immediate stopping remains optimal.

These are sharp boundaries.

## Proof

Every reachable state before the cap satisfies `r<=n<=m-1`.  Since
`p(n,r)` decreases in both `n` and `r`, its minimum is

`p(m-1,m-1)=1/(2m-1)=L_m`.

Therefore every path can optimally draw to the cap exactly when
`eta<=L_m`; at equality, taking the final tied action preserves value.

For the parent extension,

`H_infinity=max(1,ceil((m-1)/eta-m))`

when `eta<1`.  Since `ceil(x)>m` exactly when `x>m`,

`H_infinity>m iff eta<(m-1)/(2m)=U_m`.

Below `U_m`, the repeated-first-type path reaches `(m,1)` with positive
probability and has extension continuation advantage
`U_m-eta>0`.  Their product is an explicit positive lower bound on the
extension's excess value.  At or above `U_m`, the extension stops by the
fixed-q cap, hence the two values are identical.

In the open middle phase, the repeated-first path continues strictly to the
cap, whereas the all-distinct path stops strictly before it.  Any fixed budget
`k<m` incurs strict regret on the former path; budget `m` incurs strict
regret on the latter.  Both paths have positive probability, proving strict
dominance over every fixed budget.

## Prospectively sealed unseen families

| case | q | price | phase | `H_infinity` | fixed-q horizon | adaptive gain |
|---|---:|---:|---|---:|---:|---:|
| A | 142 | `1/141` | lower boundary/full budget | 9,799 | 71 | exactly 0 |
| B | 146 | `1/144` | strict adaptive cap | 10,295 | 73 | positive, about `2.36e-45` |
| C | 152 | `37/76` | strict adaptive cap | 79 | 76 | about `0.0222193` |
| D | 148 | `73/148` | exact upper boundary | 74 | 74 | about `0.0220398` |
| E | 150 | `1/2` | extension exact | 73 | 73 | about `0.0210857` |

Case B is informative: useful adaptivity begins exactly at the theorem
boundary, but its first strict gain can be exponentially small because it is
carried by a rare high-support path.  The theorem therefore distinguishes a
mathematical strict gain from a practically material one.

All exact fractions, survival rows, fixed-budget optima, and positive
extension-gap certificates are retained in the result JSON.

## Independent verification

- The primary hypergeometric-row implementation checked **946** settings for
  every `2<=m<=80`, including **156** full-budget, **231** strict-middle,
  **550** extension-exact/immediate-stop, and **9** degenerate-`m=2` checks.
- It evaluated **429,770** active row terms.
- A zero-primary-import forward state-mass implementation and independent
  finite Bellman recursion checked the same **946** settings plus all five
  sealed cases.
- The audit covered **437,730** positive-mass forward states,
  **1,116,679** Bellman states, and **1,076,498** exact action comparisons.
- Primary result SHA-256:
  `b913878931d695a76cd0aa6eb199253018cd5e88c55a68fcb108722630463441`.
- Independent audit SHA-256:
  `13ca50ee63cccc9d0c7b060cdca409bb7a81bc45a715734c9f00336f730357ca`.
- Deterministic local reruns were byte-identical and both scripts completed
  successfully.

## Executable consequence

For `m>=3`, THEORICA can now classify a fixed-q support-stopping problem in constant time:

- return a full-budget fixed policy when `eta<=L_m`;
- synthesize the exact state-dependent capped policy when
  `L_m<eta<U_m`;
- safely reuse the simpler unbounded-extension evaluator when
  `eta>=U_m`; and
- stop immediately when `eta>=1`.

The result also supplies a strict applicability certificate for the corrected
scope boundary, rather than merely truncating an implementation.

## Limitations

The ordered theorem requires `m>=3`; `m=2` is the preserved degenerate
zero-adaptivity exception.  It otherwise assumes the proved fixed-q height-two
quotient, exact support
observation, constant discovery value, positive linear price, and risk-neutral
expectation.  It does not cover noisy support, nonlinear or risk-sensitive
objectives, unknown q, higher height, or external empirical performance.
The extension-gap lower bound proves strictness but is not generally the exact
gap.  No deployment or external review is claimed.
