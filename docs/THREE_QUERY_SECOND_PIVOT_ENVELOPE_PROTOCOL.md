# Frozen protocol: three-query second-pivot violation envelope

Date frozen: 2026-12-13 UTC

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Question

In the exact family

```text
n=P-1, L=1, U=P-1, eta=1/(2P-1), horizon=3,
```

endpoint-initialized constraint generation first adds
`s=k+1`, where `k=floor((P-4)/3)`.  The prior prospective experiment
falsified a contiguous transient staircase.  Does the exact violation surface
after adding `s` nevertheless have a closed envelope that determines the next
pivot without scanning all `P-3` omitted supports?

## Candidate algebra

For `1<r<s`, the horizon-three oracle takes every action.  Solving the
restricted LP at retained supports `{1,s,P-1}` gives a policy with its first
five action coordinates equal to one.  Eliminating the remaining two policy
coordinates and the epigraph variable predicts the omitted-state violation

```text
V(P,s,r) = 6(r-1)(r-s) Q(P,s,r) / D(P,s),
```

where

```text
Q = 8P^5 - 28P^4 + 8P^3rs + 8P^3r + 8P^3s + 34P^3
    - 12P^2rs + 3P^2 + 6Prs - 2Pr - 2Ps + P - rs,

D = (P-2)(2P-1)(2P+1)(s+1-P)
    (8P^5 + 8P^4s - 20P^4 - 12P^3s + 26P^3
     + 18P^2s + P^2 - 9Ps + 3P + s).
```

The candidate theorem is bounded to the stated family and the opened algebraic
chamber.  It predicts that the forward difference
`Delta(P,s,r)=V(P,s,r+1)-V(P,s,r)` is strictly decreasing over
`r=1,...,s-1`.  Therefore the interior maximizer is unique whenever adjacent
values do not tie, and it is the first integer `r` with
`Delta(P,s,r)<0`.

## Prospectively frozen phase-transition block

No exact LP trace for `P=122,...,129` may be generated before this protocol is
committed.  The symbolic envelope makes these predictions:

| P | k | first pivot s | naive midpoint | predicted second pivot |
|---:|---:|---:|---:|---:|
| 122 | 39 | 40 | 21 | 21 |
| 123 | 39 | 40 | 21 | 21 |
| 124 | 40 | 41 | 21 | 22 |
| 125 | 40 | 41 | 21 | 22 |
| 126 | 40 | 41 | 21 | 22 |
| 127 | 41 | 42 | 22 | 22 |
| 128 | 41 | 42 | 22 | 22 |
| 129 | 41 | 42 | 22 | 22 |

`P=124` is the predicted first failure of the simple midpoint rule over all
integer `P=10,...,123`.  The phase-transition claim passes only if the full
exact LP independently selects the stated first and second pivots with unique
maximizers in all eight cases and selects `22` rather than `21` at each of
`P=124,125,126`.

## Evidence and falsification requirements

The primary verifier must preserve, for every case:

1. the exact restricted primal/dual certificate after the first pivot;
2. every exact omitted-state violation;
3. the symbolic-envelope value for every `1<r<s`;
4. exact agreement between symbolic and solver violations on that interval;
5. strict discrete concavity of the envelope;
6. the unique global second maximizer; and
7. the exact signs of `Delta` immediately around the predicted pivot.

A separate checker may import no primary verifier or production planner.  It
must reconstruct the envelope and its difference signs using exact rational
arithmetic, verify the reported LP certificate directly, and compare every
reported omitted-state violation against a separately reconstructed
horizon-three oracle.

Any formula mismatch, non-unique maximizer, different second pivot, invalid LP
certificate, positive outside-envelope rival, or audit disagreement falsifies
the corresponding claim and must be preserved.

## Product consequence and boundary

A pass replaces an unsafe trace-string heuristic with an executable `O(1)`
second-pivot rule inside the certified chamber: evaluate a quadratic forward
difference rather than scan all supports.  A failure still yields a decisive
counterexample to that compilation.

This protocol does not claim an iteration bound, a formula for later pivots,
an asymptotic active-support theorem, practical prevalence, or novelty over
general exchange/cutting-plane theory.  It does not open any separately sealed
holdout or authorize release or submission.
