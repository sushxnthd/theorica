# Manuscript evidence ledger

Version: v0.5 draft, 2026-11-29 UTC.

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

## Evidence lineage

- Frozen protocol commit: `28b7d80fdbfa105202a2630f4d1e2631bffc875c`.
- Two-scalar protocol commit: `41f8d75a6781a22f48e573ae1831e4964d8cb289`.
- Height-two closed-form protocol commit: `794efc52d4babe622283d09572c927af7a22cff1`.
- Constructive-indexing protocol commit: `043c9f23de9252679255742f87c968b3300fc3e3`.
- Stratified-indexing protocol commit: `b9e4447eaae7a7484604199f3ec129b35d7896ec`.
- Prior theorem chain head: `0fe697c7224e00d39634dada5e56b4e2e6a8e6b4`.
- Primary result SHA-256: `55425d5f72decac69aef29fea0735920a974ff95f6cee51236a758b5507f418a`.
- Independent audit SHA-256: `0f67bdd3ec3dafe6210d923dc091658831c6e69540b751a0b54008188d3540a4`.
- Height-two result SHA-256: `e4cacdff6300665cb88ebe3c7d10260de3aecce381215fd91fde04d10e8cb54e`.
- Height-two audit SHA-256: `f8f526b6175791d025f2496c97e3406f08ba901ed68c25e97ec5c9d86b4bd09f`.
- Constructive-indexing result SHA-256: `b8a6ff82795063c17c4d1ffbd9ad66df502e1fcb1a5b6e3862b7aa5bb4f2c588`.
- Constructive-indexing audit SHA-256: `e614fce09f52f55ebd1fffc63938433264f08bed7fef2ac98ad38bc19ffc85aa`.
- Stratified result SHA-256: `4f948572d610ca50fd0db11ca48c6aabf7e6fa1309dbfefeff65a9bd9293335d`.
- Stratified audit SHA-256: `0d41b7fde659e1f5e05ad38b265012e4c3fcc505a6a0c7ec6cdd8ed6e3004e27`.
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
