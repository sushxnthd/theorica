# Manuscript evidence ledger

Version: v0.3 draft, 2026-11-29 UTC.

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

## Evidence lineage

- Frozen protocol commit: `28b7d80fdbfa105202a2630f4d1e2631bffc875c`.
- Two-scalar protocol commit: `41f8d75a6781a22f48e573ae1831e4964d8cb289`.
- Height-two closed-form protocol commit: `794efc52d4babe622283d09572c927af7a22cff1`.
- Prior theorem chain head: `0fe697c7224e00d39634dada5e56b4e2e6a8e6b4`.
- Primary result SHA-256: `55425d5f72decac69aef29fea0735920a974ff95f6cee51236a758b5507f418a`.
- Independent audit SHA-256: `0f67bdd3ec3dafe6210d923dc091658831c6e69540b751a0b54008188d3540a4`.
- Height-two result SHA-256: `e4cacdff6300665cb88ebe3c7d10260de3aecce381215fd91fde04d10e8cb54e`.
- Height-two audit SHA-256: `f8f526b6175791d025f2496c97e3406f08ba901ed68c25e97ec5c9d86b4bd09f`.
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
