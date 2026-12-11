# Manuscript evidence ledger

Version: v2.5 draft, 2026-12-11 UTC.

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
`T=m-n`, the proved catalogue identification ends at `n=m`. The prior
transition calculations beyond that point remain exact for an abstract
unbounded Polya extension and are preserved under that label.

The corrected fixed-q theorem imposes mandatory stopping at `n=m`, leaves the
local threshold unchanged for `n<m`, and has sharp horizon
`H_q=min(m,H_infinity)`. Four prospectively sealed arities
`q=128,130,134,138` passed. The cap changed the frozen horizons
`188->64` and `98->67`, while the other two cases stopped before the cap.
Primary row sums checked 941 settings through `m=70`; an independent forward
audit and finite-cap Bellman recursion checked 198,099 active states, 693,299
Bellman states, and 664,947 exact action sets. All 941 capped adaptive values
weakly dominated the best admissible fixed budget, with 695 strict gains.


## v1.6 exact fixed-q price phase law

Hosted full-suite validation falsified the original `m>=2` scope at `m=2`,
where `U_2=1/4<L_2=1/3`; no state-dependent middle phase exists and adaptive
value always equals a best fixed budget.  The counterexample is preserved and
`q=4` is now an explicit degenerate exception.  For `m>=3`, the fixed-q
correction has two sharp price boundaries.  With
`L_m=1/(2m-1)` and `U_m=(m-1)/(2m)`, an optimal full-budget policy exists
and adaptive gain is exactly zero for `0<eta<=L_m`; in the open interval
`L_m<eta<U_m`, positive-probability repeated-first and all-distinct paths
force different strict actions, so the adaptive policy strictly beats every
fixed budget; and for `eta>=U_m`, the abstract unbounded extension stops by
the fixed-q cap and is therefore exact.  Below `U_m`, the repeated-first
terminal state supplies an explicit positive lower bound on extension
inflation.

Five prospectively sealed arities `q=142,146,148,150,152` passed, including
both exact boundaries.  The primary row implementation checked 946 settings
through `m=80` and 429,770 active terms.  A zero-primary-import forward audit
and finite Bellman recursion checked 437,730 active states, 1,116,679 Bellman
states, and 1,076,498 exact action comparisons.  Case `q=146, eta=1/144`
exhibited a theorem-strict but approximately `2.36e-45` adaptive gain,
making explicit that mathematical onset and practical materiality differ.

- Price-phase protocol commit:
  `ca919ddf8445fd7a0b15d59d2ad9de471a67de44`.
- Price-phase result SHA-256:
  `b913878931d695a76cd0aa6eb199253018cd5e88c55a68fcb108722630463441`.
- Price-phase audit SHA-256:
  `13ca50ee63cccc9d0c7b060cdca409bb7a81bc45a715734c9f00336f730357ca`.


## v1.7 exact adaptivity-onset gap

The first strict-adaptivity chamber is now quantitative.  For `m>=3`, let
`L_m=1/(2m-1)` and
`B_m=min(2/(2m-1),m/(2(2m-1)))`.  Throughout
`L_m<=eta<=B_m`, the exact advantage over the best fixed budget is

`G_m(eta)=m/C(2m-2,m-1)*(eta-L_m)`.

The slope is the exact all-distinct state probability.  The two ceiling terms
separately enforce the next reachable state threshold and the last
fixed-budget marginal; the latter binds at `m=3`, both coincide at `m=4`,
and the former binds for `m>=5`.  All six prospectively sealed cases passed,
including both small-`m` sentinels.  The primary checker covered 590 grid
settings plus the six holdouts and 1,457,525 forward states.  An independent
finite Bellman/row-recurrence audit reconstructed all 596 entries, 1,530,849
Bellman states, and 1,493,591 action comparisons.

- Onset-gap protocol commit:
  `ffb6ca8bfcff0b07499861dab692ad434ba5e2f1`.
- Onset-gap result SHA-256:
  `3ce0c6d3eb49c233b524bf7953e7051dbcb82de7107b4f869e45bd99b8d4411a`.
- Onset-gap audit SHA-256:
  `be0fa4fe0c9805f68fcd5d3d18006c0b1a20b1c05aa750235f0e257abd7131b8`.

Central-binomial and hypergeometric ingredients are classical.  The bounded
claim is their exact first-chamber specialization inside the proved fixed-q
policy quotient and the executable gap/inversion certificate.  No global gap
law above `B_m` is claimed.


## v1.8 exact second adaptivity chamber

For `m>=5`, the first statewise breakpoint does not yet change the best fixed
budget.  With `L_m=1/(2m-1)`, `T_m=2/(2m-1)`,
`C_m=1/(m-1)`, and `D_m=C(2m-2,m-1)`, the complete second
chamber `T_m<=eta<=C_m` has exact gap

`G_m(eta)=m/D_m*(eta-L_m)+m(m-1)(m-2)/(2D_m)*(eta-T_m)`.

The coefficients are the exact terminal probabilities of supports `m-1`
and `m-2`.  The sharp upper boundary is the earlier-level all-distinct
state: at `C_m`, state `(m-2,m-2)` ties; above it a third contribution is
required.  Six prospectively sealed cases and 680 grid settings passed.
The independent implementation reconstructed 2,422,324 Bellman states and
2,371,793 action comparisons; normal and optimized Python produced
byte-identical audit output.

- Second-chamber protocol commit:
  `37f5e1c599a5671813fd7df46d60f0bc881385c0`.
- Second-chamber result SHA-256:
  `a2d68581d5128eafc79ca427a8197956a8e1160a8dbe64e12bbccd5c72446bf4`.
- Second-chamber audit SHA-256:
  `1e92cafacbb131ae95d2ae177ae042dddc652715d8046246fe0a0f804ea3c128`.

The result is bounded to the fixed-`q` height-two quotient.  It does not
claim a global piecewise law beyond `C_m`, practical large-arity
materiality, or novelty for the classical hypergeometric identities.


## 2026-12-03 — Draft v1.9: exact third adaptivity chamber

The frozen three-hinge law passed for every `5<=m<=160` at five exact
chamber fractions and all six sealed cases.  The new coefficient is the exact
all-distinct mass at time `m-2`,

`m(m-1)/binom(2m-2,m-1)`.

The upper boundary has three mechanisms: the fixed marginal binds first at
`m=5`, it coincides with the next state threshold at `m=6`, and the state
threshold binds first for `m>=7`.  The independent implementation
reconstructed 3,591,723 Bellman states and 3,525,956 action comparisons;
normal and optimized Python produced byte-identical output.

- Protocol commit: `5a8080a8f8cd676bf6b810c53fda085c3facfe37`.
- Primary summary SHA-256:
  `044099a2a35265fbcb2ebd9c972f8cf65ea8935d1f8d43f190cbb50773306bf0`.
- Independent audit SHA-256:
  `964d31eacac86a1ecde70cfb2495be61156f269e1dd1d4a862aaffa114180854`.

The theorem remains bounded to the fixed-`q` height-two quotient.  It does
not claim a fourth chamber, practical large-arity materiality, noisy-support
robustness, higher-height transfer, or standalone novelty for classical
hypergeometric masses.


## 2026-12-03 — Draft v2.0: exact fourth adaptivity chamber

The frozen four-hinge law passed for every `7<=m<=166` at five exact
chamber fractions and all six sealed cases.  The new coefficient is the exact
support-`m-3` mass one draw before the horizon,

`m(m-1)(m-2)^2(m-3)/(12 binom(2m-2,m-1))`.

The endpoint order is sharp for the whole scope:
`1/(m-1)<3/(2m-1)<3/(2m-2)<m/(2(2m-1))`.  Consequently the earlier state
`(m-2,m-3)` binds before the fixed marginal for every `m>=7`.  The
independent implementation reconstructed 4,013,245 Bellman states and
3,942,524 action comparisons; normal and optimized Python produced
byte-identical output.  A complete rerun reproduced the primary artifact
byte-for-byte, and the full local suite passed 413/413.

- Protocol commit: `c11f2d6262dd0eaf083fd6d0a9af30474c1dec7e`.
- Full result SHA-256:
  `b3c3077c893965bea9d4a5b7f05b9db4a515dbb3fbf6839d56144e3625245248`.
- Primary summary SHA-256:
  `215b2e4cb62570929cd76bafc9947c5bcf3bc8dbfcbca3c3840ce277875b17e0`.
- Independent audit SHA-256:
  `dd34e23a085366e788387c89694e9442608fe2166cdfb69f698d7b30adb821c1`.

The theorem remains bounded to the fixed-`q` height-two quotient.  It does
not claim a fifth chamber, practical large-arity materiality, noisy-support
robustness, higher-height transfer, or standalone novelty for classical
hypergeometric masses.

## 2026-12-03 — Draft v2.1: corrected exact fifth adaptivity chamber

The first frozen fifth-chamber protocol was falsified before enumeration at
its first allowed arity: for `m=8`, the claimed strict endpoint relation
fails because `4/(2m-1)=m/(2(2m-1))=4/15`.  The counterexample was retained
in commit `0c598c64a6d578d50fde79ce1376c46755908250`.  A corrected protocol,
changing only that endpoint claim to equality exactly at `m=8`, was frozen in
commit `fefd29756a15eb6f4863c01a6d36059f60830943`.

Under the corrected protocol, all 800 exact chamber settings for
`8<=m<=167` and all six sealed cases passed.  The new coefficient is the
exact support-`m-3` mass two draws before the horizon,

`m(m-1)(m-2)(m-3)/(3 binom(2m-2,m-1))`.

The independent implementation reconstructed 4,088,396 Bellman states and
4,016,849 action comparisons.  A complete rerun reproduced the primary
artifact byte-for-byte, normal and optimized Python produced byte-identical
audit output, and the full local suite passed 420/420.

- Original protocol commit: `1e16e41148d22d99a30b14778fd735ee76f94bb2`.
- Preserved falsification commit: `0c598c64a6d578d50fde79ce1376c46755908250`.
- Corrected protocol commit: `fefd29756a15eb6f4863c01a6d36059f60830943`.
- Full result SHA-256:
  `09f963250d1dbbb65f4937610b143f994fb7321b59ed4feb43be308832c16a2a`.
- Primary summary SHA-256:
  `876cc34b6a4fbab5e12a2037ca0da75122749b7f015fe0b888d9219531ae6056`.
- Independent audit SHA-256:
  `d3dfe2ebea23185047a6a3f094cfdb2b0867e2aba328e6c4ac89836ba51a131b`.

The theorem remains bounded to the fixed-`q` height-two quotient.  It does
not claim a sixth chamber, practical large-arity materiality, noisy-support
robustness, higher-height transfer, or standalone novelty for classical
hypergeometric masses.

## 2026-12-04 — Draft v2.2: exact sixth adaptivity chamber

For every `m>=9`, the sixth chamber is
`3/(2m-3)<=eta<=4/(2m-1)`.  Its new coefficient is the exact all-distinct
mass three draws before the horizon,

`m(m-1)(2m-3)/(3 binom(2m-2,m-1))`.

All 795 exact grid settings and five in-scope sealed cases passed.  The frozen
`m=8` sentinel preserved the sharp scope failure: at `eta=4/15`, fixed budgets
7 and 8 tie.  The independent zero-primary-import implementation reconstructed
all 800 in-scope entries, 4,088,126 backward Bellman states, and 4,017,433
transition-row states.  Normal and optimized outputs were byte-identical, and
the complete local suite passed 424/424.

- Protocol commit: `35249084a48812d9a98e5bb95168d6978d033785`.
- Full result SHA-256:
  `da72f37ebe0ef2f4da9a3971450291ea91ea0ed54ee4180203b13f8f9672d528`.
- Primary summary SHA-256:
  `7b8c5fab41a062b6484a99746a6f42a787e172d656b7a725b9a9d6657c6300ba`.
- Independent audit SHA-256:
  `e94a008d0462420037bcfa5ddd0c324fb4132dd1fe0a1bac8250aee38adb6712`.

The theorem remains bounded to the fixed-`q` height-two quotient.  It does
not claim a seventh chamber, practical large-arity materiality, noisy-support
robustness, higher-height transfer, or standalone novelty for the classical
occupancy identity.

## 2026-12-04 — Draft v2.3: exact seventh adaptivity chamber

For every `m>=9`, the seventh chamber is
`4/(2m-1)<=eta<=4/(2m-2)`. Its new coefficient is the exact terminal
four-collision mass

`m(m-1)(m-2)^2(m-3)^2(m-4)/(144 binom(2m-2,m-1))`.

All 795 exact grid settings and five in-scope sealed cases passed. The frozen
`m=8` sentinel again preserved the sharp unique-budget failure at `eta=4/15`.
The independent zero-primary-import implementation reconstructed all 800
in-scope entries, 4,088,126 backward Bellman states, and 4,017,433
transition-row states. Normal and optimized outputs were byte-identical, and
the complete local suite passed 429/429.

- Protocol commit: `9c75e4b3f822906bb08d559d38e17b8aba6fadbe`.
- Full result SHA-256:
  `cf53bd6d90526c921217158189a085ac4945481b2865947ffe8f6b47f2412936`.
- Primary summary SHA-256:
  `920757fa60cd8efbad7f0078798a92eeee6b7cf8d7bccba3623d8a22af87f92d`.
- Independent audit SHA-256:
  `601cda0659b0844de08aba60826130f9787e74c0affefe47b8564894dafe1a48`.

The theorem remains bounded to the fixed-`q` height-two quotient. It does
not claim an eighth chamber, practical large-arity materiality, noisy-support
robustness, higher-height transfer, or standalone novelty for the classical
occupancy identity.

## 2026-12-04 — Draft v2.4: exact eighth adaptivity chamber

For every `m>=10`, the eighth chamber is
`4/(2m-2)<=eta<=4/(2m-3)`. Its new coefficient is

`m(m-1)(m-2)(m-3)^2(m-4)/(24 binom(2m-2,m-1))`.

All 795 exact grid settings and five sealed unseen cases passed. The frozen
`m=9` control proved the new scope boundary:
`1/4<9/34<4/15`, with fixed budgets 8 and 9 tied at `9/34`. The independent
zero-primary-import audit reconstructed all 800 entries, 4,159,687 backward
Bellman states, and 4,088,198 transition-row states. Normal and optimized
outputs were byte-identical.

- Protocol commit: `535833888dd683f996beab36eace4438a08197e1`.
- Full result SHA-256:
  `e60e6b89f83bb7b31b1d76ea22c9b3208db850eac64384bb1297c9add54af941`.
- Primary summary SHA-256:
  `8bfb6b370bcea29da93d1f79acdf571ef50ac0d4a1f0f6085b54825a53a07741`.
- Independent audit SHA-256:
  `eab529a64d2400acf9deb08c05d54fcadf6e3d2105f7ce857697c374ab2fc5bd`.

The theorem remains bounded to the fixed-`q` height-two quotient. It does not
claim a ninth chamber, practical materiality, noisy-support robustness,
higher-height transfer, or standalone novelty for the occupancy identity.

## 2026-12-10 — Draft v2.5: exact ninth adaptivity chamber

For every `m>=10`, the ninth chamber is
`4/(2m-3)<=eta<=4/(2m-4)`. Its new coefficient is

`m(m-1)(m-3)(m-4)(2m-3)/(12 binom(2m-2,m-1))`.

All 755 exact grid settings and five sealed cases passed. The frozen `m=9`
control proved the sharp comparator boundary: `9/34<4/15`, with budget 8
uniquely optimal at the new lower endpoint. The zero-primary-import audit
reconstructed all 760 entries, 3,606,373 backward Bellman states, and
3,541,476 transition-row states. Normal and optimized outputs were
byte-identical.

Before any grid or sealed case was opened, the first durable protocol's order
of `5/(2m-1)` and the fixed ceiling was found to be reversed and corrected.
The correction did not change the chamber or theorem prediction and is
preserved in Git history.

- Original protocol commit: `786952326626fb15639e069b21c84b7a374f150e`.
- Corrected protocol commit: `a7998fec2a1201d045f0178672352ded4739fa1c`.
- Full result SHA-256:
  `0f1d3e65240cc13843716d7a02a688f6a58ecb128b506543424cb807090b9250`.
- Deterministic gzip SHA-256:
  `59117cc77a0019d47f642c89db7158f0d4ad79601de943e5a782e93d0df3e8be`.
- Primary summary SHA-256:
  `a3768ed83a5793070dfcc457863d7ded50dcaf0fe06524614d8c1db99fb389fe`.
- Independent audit SHA-256:
  `f29e9d07c63ba10a228181f04e0f1f1927c5adc97114d9041fac16be89c72b45`.

The theorem remains bounded to the fixed-`q` height-two quotient. It does not
claim a tenth chamber, practical materiality, noisy-support robustness,
higher-height transfer, or standalone novelty for the occupancy identity.

## 2026-12-10 — Draft v2.6: global adaptivity hinge-sum theorem

The chamber-by-chamber sequence is replaced by one exact theorem over the
complete regime `0<=eta<=m/[2(2m-1)]`. The adaptive advantage over the best
fixed policy is the occupancy-weighted sum of all negative fixed-path
marginals, and the optimal policy is the executable threshold rule “continue
iff current discovery probability exceeds price.” The fixed marginal law
proves the upper comparator boundary exactly.

The frozen run passed 4,897 grid settings, six sealed cases through `m=197`,
279 explicit recoveries of the preceding nine chamber laws, and the sharp
above-boundary refusal. The independent audit imported no primary code and
reconstructed all 4,903 entries, 4,153,866 Bellman states, 419,902 transition
states, and 804,204 pathwise monotonicity checks. Normal and optimized outputs
were byte-identical; all 445 repository tests passed.

- Protocol commit: `be98e1bfa3e8403640314d2ce3c4686104a04fc8`.
- Full result SHA-256:
  `90489ea02b5efd5b38b406a4a1e0938de0b60d938f89e8277ebc1da6d7f1179e`.
- Deterministic gzip SHA-256:
  `3b89829c3ecb5d2c014acf0dcbc64aa2bb18f7a4ab3fa71dffeb27232a86dd71`.
- Summary SHA-256:
  `d93bf8e40331417caf38e71f85b7af6b06dded7db438ebedc3644d6605ed2da3`.
- Independent audit SHA-256:
  `c9d9b2159f841766b0eb8e80fe0b1f8dfddb37956e880e70a80e9e934de3b231`.

The result remains bounded to exact height two. External mathematical review,
prior-art audit, noisy-support robustness, and higher-height transfer remain
open. No external submission is authorized.

## 2026-12-10 — Draft v2.7: global best-fixed hinge decomposition

The preceding above-boundary refusal is replaced by one exact theorem over
the complete nonnegative price axis. The decreasing fixed-marginal ladder
gives the best fixed budget or adjacent tie in closed form, while the adaptive
advantage is the sum of negative state hinges before an optimal fixed cutoff
and positive state hinges after it. The same myopic state-feedback policy is
optimal globally: continue exactly while discovery probability exceeds price.

The frozen run passed 36,790 grid settings and six sealed cases, including
interior comparator changes, the root tie, and immediate stopping. It exactly
recovered all 4,903 settings from v2.6. The independent audit imported no
primary code and reconstructed 36,796 entries, 27,468,895 Bellman states,
1,498 fixed-budget ties, and 804,204 pathwise inequalities. Normal and
optimized outputs were byte-identical.

The first audit execution exposed noncanonical ordering in its state-signature
serialization. That audit-only defect was corrected without changing the
protocol, primary evidence, theorem, sealed outcomes, or primary hashes.

- Protocol commit: `c4b897a406ce39cbb0f411603764fa632a401754`.
- Full result SHA-256:
  `7f0a996730a8bcc02d00bf883745d83c846a81d10f64dff8af71d90b89813749`.
- Deterministic gzip SHA-256:
  `15c1f61d47bc6fd01efadbf47e40c5fbd3b129389cd95faf0ff16d83297d099c`.
- Summary SHA-256:
  `f091eab9bea52c59cef15fe6b55241e3152860022429b70dbe1d80cf740fe5c4`.
- Independent audit SHA-256:
  `7e9cc26d29c78b7de41981739f0a140edf3f4e5b657561c0d20f2d0e401f851c`.

The claim remains bounded to exact height two, finite horizon, unit discovery
reward, and nonnegative linear query price. External review, focused prior-art
audit, noisy-support robustness, higher-height transfer, and PDF compilation
remain open. No external submission is authorized.
