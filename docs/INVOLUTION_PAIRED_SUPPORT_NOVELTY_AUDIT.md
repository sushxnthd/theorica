# Focused novelty audit: paired-support discovery stopping

Date: 2026-12-12 UTC

Status: **broad threshold novelty falsified; exact first-passage/compiler
novelty unresolved; kernel reformulated.**

## Decisive prior art

Rasmussen and Starr, “Optimal and Adaptive Stopping in the Search for New
Species,” *Journal of the American Statistical Association* 74(367), 661–667
(1979), DOI
[`10.1080/01621459.1979.10481667`](https://doi.org/10.1080/01621459.1979.10481667),
study repeated sampling with reward for discovered species and linear sampling
cost.  Their result includes the optimal missing-mass stopping rule for
nondecreasing concave discovery reward.  In the identity-reward case it stops
when the probability of a new species is at most the per-query cost.  This is
the general principle instantiated by THEORICA's rule
`(P-r)/(P+n) <= eta`; it must not be claimed as new.

Alsmeyer and Irle, “Optimal Strategies for Discovering New Species in
Continuous Time,” *Journal of Applied Probability* 26(4), 695–706 (1989), DOI
[`10.2307/3214375`](https://doi.org/10.2307/3214375), explicitly describe their
continuous-time problem as a generalization of Rasmussen and Starr's
fixed-interarrival discrete-time problem.  This independently confirms that
the stopping formulation is an established research line rather than a new
THEORICA mechanism.

The symmetric Dirichlet-multinomial occupancy distribution is likewise
classical.  Keener and Wu, “On Dirichlet Multinomial Distributions,” in
*Random Walk, Sequential Analysis and Related Topics* (2006), DOI
[`10.1142/9789812772558_0008`](https://doi.org/10.1142/9789812772558_0008),
study occupancy counts under symmetric Dirichlet-multinomial sampling.  The
closed marginal

```text
Pr(R_n=r) = C(P,r) C(n-1,r-1) / C(P+n-1,n)
```

is therefore treated as established occupancy structure, not a novelty claim.

## Overlap decision

| Component | Audit outcome | Consequence |
|---|---|---|
| Stop when missing mass is at most cost | Prior | Novelty claim withdrawn. |
| Symmetric Dirichlet-multinomial support law | Prior/classical | Use as lemma only. |
| Exact two-support first-stop boundary at each draw | No equivalent located in this bounded audit | Correctness retained; novelty remains unknown, not asserted. |
| Complement-involution recurrence to stopped-distribution compiler | No equivalent located in this bounded audit | Retained as THEORICA-specific executable consequence. |
| Coarsened-support identifiability/minimax randomization law | Not covered by inspected sources | Frozen and tested as the reformulated kernel; external novelty remains unknown. |

The bounded search covered the original 1979 article metadata and later
primary papers that extend or reuse its model, plus primary
Dirichlet-multinomial occupancy work.  Failure to locate an equivalent theorem
is not evidence of novelty.

## Reformulation decision

The exact-observation threshold is closed as a correct specialization of
classical species-discovery stopping.  The active kernel now asks what is lost
when THEORICA's algebraic quotient exposes only a support interval rather than
the exact support.  That change produces a falsifiable identifiability
boundary and an executable minimax randomized policy, recorded in
`COARSENED_SUPPORT_MINIMAX_PROTOCOL.md` and
`COARSENED_SUPPORT_MINIMAX_RESULT.md`.

## Remaining competitive blocker

The new one-query minimax law is elementary two-action robust optimization.
Its value is the exact linkage from an algebraically induced support
coarsening to an unavoidable decision regret and constant-time optimal
randomization.  It is too incremental if robust/POMDP or imprecise-probability
work already states the same interval-discovery law with the same quotient
interpretation, or if the law does not extend to a multi-step partially
observed stopping separation.
