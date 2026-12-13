# Preserved falsification: zero-price full-support tie clause

Date: 2026-12-02 UTC

Falsified protocol commit: `904c3eea5235de85674bd141ff945e9a7077df04`

Persistent branch: `breakthrough-engine/additive-product-minimax-law-20261021`

Draft PR: #13

## Counterexample

The frozen protocol allowed `c=0` and asserted that at every exact threshold
tie `p(n,r)=eta`, immediate stopping and exactly one final draw are optimal
while any policy permitting two or more further draws is worse.

Take any `m>=2`, any reachable full-support state `(n,m)`, and zero price
`eta=c/v=0`.  Then

`p(n,m)=(m-m)/(m+n)=0=eta`.

Every future draw has zero discovery probability and zero cost.  Consequently
every stopping rule, including rules that take arbitrarily many additional
draws, has the same zero incremental utility.  The claimed uniqueness of the
one-draw continuation is false at this boundary.

A local independent Bellman-grid construction discovered the counterexample
before any sealed family output was opened.  The four sealed families all have
strictly positive prices and are unaffected.

## Scientific consequence

The theorem must split the boundary:

- for `eta>0`, the original strict tie conclusion remains predicted;
- for `eta=0` and `r<m`, continuing until full support is optimal;
- for `eta=0` and `r=m`, every continuation/stopping rule has equal value.

This negative result is retained rather than silently editing the frozen
claim.  A corrected protocol is required before unseen outputs are evaluated.
