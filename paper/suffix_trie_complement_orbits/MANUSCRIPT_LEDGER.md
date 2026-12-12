# Manuscript evidence ledger

Version: v2.6 draft, 2026-12-11 UTC.

## Central bounded claim

The complete-tree wreath cycle index gives an exact recursive evaluator for
complement-fixed suffix-trie/query-policy classes.  A new two-scalar recurrence
computes the same count from only the total and complement-fixed shape counts.
Prospectively sealed tests give 85,598 fixed classes for `(q,h)=(2,6)`, 20 for
`(6,2)`, and the predicted structural zero for `(3,4)`.  A zero-import wreath
audit and enumeration of all 924 senary height-two shapes independently agree.
The height-two specialization is now closed exactly: `F(q,2)=0` for odd `q`
and `F(q,2)=C(q,q/2)` for even `q`, among `C(2q,q)` total classes, so the
even-arity reusable fraction is asymptotic to `sqrt(2)*2^(-q)`. Sealed
explicit enumeration passed at `q=8,9,10`, visiting 246,246 shapes in total.
For even `q=2m`, a constructive bijection with weak compositions of `m` into
`m+1` parts now ranks and unranks every fixed class without rejection. Sealed
audits exhaustively visited all 3,409,588 ambient `q=11,12` shapes, obtained
the predicted zero and 924 fixed classes, and matched the exact constructive
set. An independent `q=14` enumeration matched all 3,432 ranks and its digest.
Conditioning on half the central multiplicity now partitions the fixed classes
into exact strata of size `C(2m-t-1,m-1)`, with exact tail
`C(2m-t,m)/C(2m,m)` and a geometric `2^(-t-1)` limit. Independent primary
and zero-import implementations reconstructed all 246,246 fixed classes at
`q=16,18,20`, matching every stratum stream, global image, and exact moment.
The exact child-type support law now partitions every reusable class by the
number `D` of instantiated child types. Its distribution is symmetric with
mean `(q+1)/2`, so exactly half the classes satisfy `D<=q/2`. A factorized
support/positive-composition index gives direct uniform sampling under any
hard budget. Primary and zero-import implementations independently rebuilt
all 13,810,188 unseen classes at `q=22,24,26` and matched every frozen
histogram, budget prefix, and stream commitment.
The joint central-multiplicity/support law now closes the two-resource
feasibility question: for positive central multiplicity, `C+D<=q+1` is sharp
at every feasible lattice point, and the equality frontier has `2^(q/2)-1`
classes. A Cartesian cell index gives direct rank/unrank under simultaneous
`C>=L` and `D<=B`. The primary closed form and a zero-production-import
dynamic program matched every joint cell, both marginals, conditional
moments, all sealed dual-budget counts, and all unseen predictions at
`q=28,30,32`; direct enumeration supplied a third check through `q=12`.
Conditioned on central mass, the exact adjacent-cell ratio now yields a
constant-time support-mode rule. With `n=m-t` and `x=mn/(m+n+1)`, the unique
mode is `floor(x)+1` unless `x` is integral, when `x,x+1` tie exactly. Ten
sealed rows at `q=34,36,40` passed, including a predicted two-cell plateau;
an independent coordinate-mass-support dynamic program matched every row
digest, direct enumeration checked all rows through `q=14`, and the complete
local repository suite passed 360/360.
The complete conditional row is now identified exactly as
`Hypergeometric(N=m+n-1,K=m,draws=n)`. This yields closed-form rational mean
and variance plus a direct without-replacement support sampler. Seven sealed
rows at `q=42,46,50`, all 350 rows through `q=50`, direct enumeration through
`q=14`, an independent coordinate DP, and the full 363-test suite passed.
All conditional rows now share one pathwise Polya-urn coupling.  The support
process has exact stay/grow probabilities `(n+r)/(m+n)` and `(m-r)/(m+n)`,
so it is nondecreasing on every path and every support-budget violation risk
is monotone.  Four sealed families at `q=52,54,58,60` passed; the primary
checker matched 495 rows, 4,525 transitions, and 10,415 monotonicity checks,
while an independent integer-weight path audit reproduced every fraction and
digest.  Direct draw-sequence and weak-composition enumeration supplied two
additional checks, and the full 367-test suite passed.
The coupled support process now has an exact first-passage law and a sharp
finite-horizon feasibility certificate.  Full support is maximized at zero
central mass but succeeds with probability only `1/C(2m-1,m)`, so THEORICA
routes that boundary to constructive indexing rather than rejection sampling.
All four prospectively frozen targets at `q=62,66,70,74` were infeasible and
were preserved unchanged.  Primary and zero-import integer-path checkers
matched 860 rows and 22,960 first-hit identities through `q=80`; the complete
371-test suite passed.
The support prior now yields an exact cost-benefit policy.  Expected support
has marginal gain `m(m-1)/((m+n)(m+n-1))`, a strictly decreasing sequence, so
an exact integer threshold returns the optimal noncentral budget and central
mass.  Sealed `q=82,86,90,94` families exercised full-budget, zero-budget,
strict-interior, and exact-tie regimes.  The primary checker matched 6,141
direct rational optimizations through `q=120`; an independent coordinate DP
reproduced every sealed policy, and the complete 375-test suite passed.

The fixed-budget policy now lifts to a globally optimal adaptive stopping
rule.  At observed state `(n,r)`, continue exactly when
`(m-r)/(m+n)>c/v`; equality at positive price permits either stopping or one
last draw.  A first frozen protocol was correctly falsified at the zero-price,
full-support boundary, where arbitrary costless useless draws tie; the
counterexample is preserved and the corrected theorem separates that case.
Four sealed unseen families at `q=98,102,106,110` matched, including an exact
state tie.  Primary forward propagation checked 1,016,441 states, an
independent zero-import Bellman recursion checked 1,001,339 states, and
adaptive value dominated the best fixed budget in all 660 tested settings
(strictly in 478).  Four direct regression functions passed.

The adaptive policy now has a hypergeometric row-tail collapse and a sharp
worst-case draw certificate. For positive price `a/b<1`, the exact maximum
is `max(1,ceil((b(m-1)-am)/a))`; price at least one stops immediately.
Survival, expected draws, terminal support, and optimal value are finite sums
over unconditional support rows below the same integer boundary. Four sealed
families at `q=114,118,122,126` matched sharp horizons `111,38,0,17`,
including a constructed equality at state `(17,1)`. Closed row sums,
zero-import forward propagation, and backward Bellman recursion agreed over
580 settings, 113,954 active row terms, and 325,528 Bellman states.

The height-two restriction is now removed.  For an arbitrary child
complement involution with `P` non-fixed pairs and `F>=1` fixed types,
conditioning on paired mass makes the common pair multiplicities a uniform
weak composition.  The exact discovery probability is `(P-r)/(P+n)`, so the
threshold policy, strict fixed-budget ladder for `P>=2`, and two-sided hinge
decomposition transfer to every complete-tree height.  The frozen broad
prediction was falsified at `P=1,H=2,eta=0`, where all positive budgets tie;
the exact degenerate policy is stated separately.  `F=0` is terminal-only
and cannot define the proposed sequential process.  Primary and zero-import
checkers agreed on all 1,326 explicit `q=4,h=3` fixed parents, five
complete-tree families, 756 synthetic involutions, and 1,810 exact price
settings, including sealed `P=6,400` and
`P=439,243,762,050,048` cases.  Six targeted regressions passed.

The optimal stopped process now has an exact sparse first-passage law.  The
two incoming occupancy masses give the first-stop probability at `(n,r)`, and
every nonzero stop lies in a half-open support interval of length below two.
Consequently the full stop distribution, terminal survival, expected draws,
expected support, and value have an exact `O(H)` evaluator independent of the
catalogue size `P`.  The frozen matrix covered 32,542 boundary/chamber prices,
408 opened and 24 unseen `(P,H)` families, and five complete-tree transfers.
The maximum stop support count per draw was two.  Direct forward propagation,
backward Bellman recursion, and a zero-import audit agreed exactly, including
sealed `P=6,400` and `P=439,243,762,050,048` catalogues.  Two pre-opening
implementation faults at `H=0` and a zero-probability direct-check transition
were corrected and pinned by regressions.

## Evidence lineage

- Frozen protocol commit: `28b7d80fdbfa105202a2630f4d1e2631bffc875c`.
- Two-scalar protocol commit: `41f8d75a6781a22f48e573ae1831e4964d8cb289`.
- Height-two closed-form protocol commit: `794efc52d4babe622283d09572c927af7a22cff1`.
- Constructive-indexing protocol commit: `043c9f23de9252679255742f87c968b3300fc3e3`.
- Stratified-indexing protocol commit: `b9e4447eaae7a7484604199f3ec129b35d7896ec`.
- Support-budget protocol commit: `8817fffdf8b177168a0e71475c26d3d8894be3a9`.
- Joint-frontier protocol commit: `0a318bd436cd3ac0db1d920d8d1d96b2dc5022fd`.
- Conditional-support-mode protocol commit: `e83bdf54d77c304173d52605b6993ef657d9632c`.
- Conditional-support-distribution protocol commit: `691743a0507fd2c373f979c5f90f9e0839286db2`.
- Pathwise conditional-support protocol commit: `714772d6c74e0845b38c0b9526859abb30dd4886`.
- Support hitting-time protocol commit: `d31b9b0e8d9491d2339ed651c20ccedea12cd33d`.
- Support utility-policy protocol commit: `cdde47fe72f1ed87a748ddb0cf27b363df7ab42d`.
- Falsified adaptive-stopping protocol commit: `904c3eea5235de85674bd141ff945e9a7077df04`.
- Preserved zero-price counterexample commit: `524992d25c0f4410b9febc5c59de31b37ce10b4b`.
- Corrected adaptive-stopping protocol commit: `5b6042b37cd242a90675744351fc7158c08ec0a7`.
- Hypergeometric stopping-collapse protocol commit: `f33a3f8ea52fa0ebffc1b88c3747cf1b516a86b7`.
- Hypergeometric stopping-collapse result SHA-256: `ef2b974fcc60944f1a3e763197f13f651f8bf2d4ec7a9fc7447fda007b9bafa3`.
- Hypergeometric stopping-collapse audit SHA-256: `5192fa4f2bb92e6b135bc68ecf4a4465485d284113816a0bc71deb3ddfb84541`.
- Arbitrary-height paired-support protocol commits: `b9ccfd2e06e8f09662b6dc20b9d4600e2919ca91`,
  `83aabdaf1f648e2fe6deaa01b348ffeae8ec111b`, and
  `87c52820f2b4a5669cca45de7805abb6ebdb6e5b`.
- Arbitrary-height paired-support raw SHA-256:
  `bc3b14eb7fbfde5e2f726554a5556d20ecd7a1c43469c56f60b71a9bc7cfc3f8`.
- Arbitrary-height paired-support audit SHA-256:
  `0c6634e8f85c5c6ac9ea828182bfb1da8a4b45ae41a98ac5a59c846ee7e85223`.
- Paired-support first-passage protocol commit:
  `816cb0cde46b2f9a77ce1b6940666761c0d1fc43`.
- Paired-support first-passage raw SHA-256:
  `b4e13b0c86a4d660ab33b477fe25991c3c75d401023371cca10e2545af79d290`.
- Paired-support first-passage audit SHA-256:
  `73b608f43ac46e625122065b6f09020a8774eef75e613f33fdcbd8d071eae3e3`.
- Adaptive-stopping result SHA-256: `c6b91ec9cd01b60c9049a28e7cddd757f6643c08477d426ae133bf61f1cf23ed`.
- Adaptive-stopping audit SHA-256: `1612f4b177d4fed29e5fee7dd88053ba5c37931ec5a4b4c26cba7a3bbe8270ac`.
- Prior theorem chain head: `0fe697c7224e00d39634dada5e56b4e2e6a8e6b4`.
- Primary result SHA-256: `55425d5f72decac69aef29fea0735920a974ff95f6cee51236a758b5507f418a`.
- Independent audit SHA-256: `0f67bdd3ec3dafe6210d923dc091658831c6e69540b751a0b54008188d3540a4`.
- Height-two result SHA-256: `e4cacdff6300665cb88ebe3c7d10260de3aecce381215fd91fde04d10e8cb54e`.
- Height-two audit SHA-256: `f8f526b6175791d025f2496c97e3406f08ba901ed68c25e97ec5c9d86b4bd09f`.
- Constructive-indexing result SHA-256: `b8a6ff82795063c17c4d1ffbd9ad66df502e1fcb1a5b6e3862b7aa5bb4f2c588`.
- Constructive-indexing audit SHA-256: `e614fce09f52f55ebd1fffc63938433264f08bed7fef2ac98ad38bc19ffc85aa`.
- Stratified result SHA-256: `4f948572d610ca50fd0db11ca48c6aabf7e6fa1309dbfefeff65a9bd9293335d`.
- Stratified audit SHA-256: `0d41b7fde659e1f5e05ad38b265012e4c3fcc505a6a0c7ec6cdd8ed6e3004e27`.
- Support result SHA-256: `42f373922952b003e3dbe09fd98e5df0172b20f8027d28152d87e940235dd8bf`.
- Support audit SHA-256: `2a5f95ab3fb767b6ad80ac703934602133c8263122dfb3bb46c250757322fc1b`.
- Joint-frontier result SHA-256: `62313c82b41a7bd99fd44989a3851dd6e4839e9523cdf9a92b44f26a4f896843`.
- Joint-frontier audit SHA-256: `9621c856b8f574faa7e2f80648d91ce48ab1b85cb8499be526cfec52d07e91aa`.
- Conditional-support-mode result SHA-256: `b1bde8c68c6de693b52872df8ee6975eaf7aaf1638bac002be99c485e0efab40`.
- Conditional-support-mode audit SHA-256: `66d77dde86c4c5a809b33a604df1618535611525b5f65be56f0dcb9e8fda0c44`.
- Conditional-support-distribution result SHA-256: `4ca23b5a0b23ccf40885b22520b5cfb7a074d57bcee83e32adb80f60c8c639e0`.
- Conditional-support-distribution audit SHA-256: `7d1e417fce322d8751f7c6b5c4cecb2f4e9f77ccae8defbef4d469ac60fb97f9`.
- Pathwise conditional-support result SHA-256: `6e584774cca10024b0f6b24db54e972521c01117c58bd1baad707d704829f83b`.
- Pathwise conditional-support audit SHA-256: `c186fc177e68cf036141c8b9378a4153a3f46d16a1809f3b4f6f12d1e1f4b18a`.
- The exact result commit is recorded here after publication; no acceptance or
  external submission is claimed.

The new result and independent-audit SHA-256 values are recorded in the
evidence manifest generated at the durable result commit.

## Claim corrections from novelty audit

Dover, arXiv:2105.07439, Proposition 3.3 already contains the complement-plus-
permutation even-cycle criterion and `2^o(g)` fixed-subset count.  The paper
therefore disclaims novelty for twisted Burnside, parity, Pólya theory, and
wreath products.  Its claim is limited to the complete-tree executable
specialization and query-policy consequence.  Counting invariant multisets of
an involution is also elementary and is not claimed as a standalone novelty.
The height-two hockey-stick identity and central-binomial asymptotics are
likewise classical; the claim is the sharp executable query-policy boundary
and its prospectively sealed exhaustive validation.
Stars-and-bars and combination ranking are also classical. The manuscript
claims only their constructive integration with the complete-tree
query-policy quotient and the prospectively falsified executable catalogue.
The beta-binomial marginal and geometric limit of a uniform weak composition
are also treated as classical; the claim is the stratified executable policy
catalogue and its frozen independent validation.
Positive-composition support counts, binomial symmetry, and indicator moments
are likewise classical. The manuscript claims only the exact child-type
resource boundary and direct budgeted synthesis inside the proved policy
quotient, with prospectively sealed large-family validation.
The joint occupancy law, its moments, and Cartesian ranking ingredients are
also classical. The manuscript claims only their integration into a sharp
two-resource boundary and executable dual-budget catalogue for the proved
policy quotient, with prospectively sealed independent validation.
The conditional binomial log-concavity and adjacent-ratio mode test are also
classical. The manuscript claims only the constant-time modal specialization
and exact tie boundary inside the proved query-policy quotient, with sealed
independent validation.
The hypergeometric distribution and its moments are likewise classical. The
claim is limited to its exact policy-quotient identification and executable
randomized support prior, with frozen independent validation.
Polya urns, unit-parameter Dirichlet-multinomial uniformity, and occupancy
chains are classical.  The claim is limited to the exact pathwise coupling
inside this policy quotient and its executable whole-frontier sampler and
monotone chance-constrained resource boundary.
Occupancy first-passage laws, beta integrals, and harmonic divergence are
classical.  The claim is limited to their exact finite-horizon specialization
inside this policy quotient, its executable feasibility certificate, and the
prospectively preserved negative boundaries.
Discrete concavity and thresholding decreasing marginal values are classical.
The claim is limited to the exact support-reward/noncentral-cost specialization
inside this quotient and its frozen executable boundary policies.


## v1.5 fixed-q adaptive scope correction

A scope audit falsified the interpretation of post-`m` adaptive states as
policies inside one fixed-`q=2m` height-two quotient. Since central mass is
`T=m-n`, the pr