# Result: exact height-two complement-fixed law

## Outcome

The prospectively frozen theorem and all three sealed holdouts passed. For
complete rooted q-ary trees at height two,

`N(q,2)=C(2q,q)`

and `F(q,2)=0` for odd `q`, while `F(q,2)=C(q,q/2)` for even `q`. Thus the
exact fraction of complete-tree query-policy shape classes admitting an
internal complement transporter is zero at odd arity and

`rho(q)=C(q,q/2)/C(2q,q) ~ sqrt(2) * 2^(-q)`

along the even arities.

## Proof

A height-one shape is identified by its number `k` of occupied leaves, so
there are `q+1` child types and complement sends `k` to `q-k`. Hence a
height-two shape is a size-`q` multiset of these types, giving
`N(q,2)=C(2q,q)`.

For `q=2m`, complement has `m` non-fixed child-type pairs and the fixed type
`m`. If the paired types consume `2r` children, their common multiplicities
form a size-`r` multiset chosen from `m` pair types, while every remaining
child must be the fixed type. Therefore

`F(2m,2)=sum_{r=0}^m C(m+r-1,r)=C(2m,m)`.

For odd `q`, complement has no fixed child type, and every invariant child
multiset has even cardinality, so `F(q,2)=0`. Standard central-binomial
estimates give the displayed asymptotic ratio.

## Sealed holdouts and independent audit

Protocol commit: `794efc52d4babe622283d09572c927af7a22cff1`.

| Arity | All height-two shapes | Fixed, predicted | Fixed, explicit audit |
|---:|---:|---:|---:|
| 8 | 12,870 | 70 | 70 |
| 9 | 48,620 | 0 | 0 |
| 10 | 184,756 | 252 | 252 |

The audit imports no production verifier. It explicitly generated every
unordered size-`q` multiset of the `q+1` height-one types and tested equality
with its sorted complement. It visited exactly 246,246 shapes. The arity-4
and arity-6 regressions also returned 6 and 20 fixed classes.

- Primary result SHA-256: `e4cacdff6300665cb88ebe3c7d10260de3aecce381215fd91fde04d10e8cb54e`.
- Independent audit SHA-256: `f8f526b6175791d025f2496c97e3406f08ba901ed68c25e97ec5c9d86b4bd09f`.
- Primary case-stream SHA-256: `f00fb5322a474a79382430658119024131385bff1bd0bfbe6b44ccabfbd3c64a`.

## Executable consequence and limitations

At height two, policy synthesis can decide the existence and exact number of
complement-reusable shape classes from arity alone, without materializing the
group, cycle distribution, or any shapes. The fraction is exponentially small
at even arity and identically zero at odd arity.

This is a statement about complete rooted trees and the existing complete
explicit-sentinel hierarchical query model. It does not extend by itself to
incomplete trees, aliased outside responses, non-level costs, DAG sharing, or
arbitrary query libraries. Hockey-stick and central-binomial identities are
classical and are not claimed as standalone novelty. The bounded contribution
is the sharp query-policy specialization plus prospectively sealed exhaustive
validation on unseen arities.
