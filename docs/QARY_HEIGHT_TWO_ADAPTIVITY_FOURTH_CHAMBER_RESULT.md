# Exact fourth adaptivity chamber

Date: 2026-12-03 UTC

Parent evidence head: `9c75c6585c45c927edc14852099a53865bcc2c61`

Frozen protocol commit: `c11f2d6262dd0eaf083fd6d0a9af30474c1dec7e`

## Result

The prospectively frozen fourth-chamber theorem passed without retuning.

For `q=2m`, `m>=7`, define

```text
L_m = 1/(2m-1),       T_m = 2/(2m-1),
C_m = 1/(m-1),        U_m = 3/(2m-1),
V_m = 3/(2m-2),       F_m = m/(2(2m-1)),
D_m = binom(2m-2,m-1).
```

The exact endpoint ordering is `C_m<U_m<V_m<F_m`.  For every
`U_m<=eta<=V_m`, the unique best fixed budget remains `m`, while the
adaptive advantage is

```text
G_m(eta)
 = (m/D_m)(eta-L_m)
 + (m(m-1)(m-2)/(2D_m))(eta-T_m)
 + (m(m-1)/D_m)(eta-C_m)
 + (m(m-1)(m-2)^2(m-3)/(12D_m))(eta-U_m).
```

The new coefficient is exactly

```text
P(R_(m-1)=m-3)
 = binom(m,m-3) binom(m-2,m-4) / D_m
 = m(m-1)(m-2)^2(m-3)/(12D_m).
```

It is the probability of reaching support `m-3` one draw before the
horizon.  Above `U_m`, stopping there adds the fourth linear hinge.

## Sharp boundary

At the lower endpoint, final-time state `(m-1,m-3)` ties.  At the upper
endpoint, the earlier state `(m-2,m-3)` ties at discovery probability
`3/(2m-2)`.  The next final-time threshold `4/(2m-1)`, the all-distinct
earlier threshold `3/(2m-3)`, and the fixed `m` versus `m-1` marginal all
lie strictly above `V_m`.  Thus the state threshold is the unique sharp
ceiling for every `m>=7`.

## Frozen unseen cases

All six sealed cases passed exactly.  The small cases protect the first
allowed arities and the large cases were outside the primary sweep.

| case | m | eta | exact gap | boundary fact |
|---|---:|---:|---:|---|
| A | 167 | `997/110556` | `1169/4463159583700419932317911714012327044144031739454161640735598802376127806576321157584321071564860` | interior |
| B | 173 | `517/59340` | `730937/5231711573469626689678650544531200985051487699268835219464586833549409235907566622188421605177074363200` | interior |
| C | 179 | `1/119` | `569/441820325205818858706093067652677456267191049847987345834709992328547401301586557329221260208937382247340` | lower tie `(178,176)` |
| D | 181 | `1/120` | `3805247/1026993498366735342489952280113470528198323260686351661090119143747007837627326994835565948178977418497842560` | upper tie `(179,178)` |
| E | 7 | `1/4` | `10/429` | first allowed upper endpoint |
| F | 8 | `29/140` | `607/90090` | first interior sentinel |

The large-arity gains are positive but extremely small.  The theorem is an
exact policy boundary, not a practical-materiality claim.

## Verification

Primary exact sweep:

- 800 grid settings over every `7<=m<=166`, plus six sealed cases;
- 3,872,447 positive-mass forward states and action comparisons;
- 70,721 exact fixed-budget values;
- deterministic grid SHA-256
  `0308d614263e310f700ab383a3abfbabf63b96244315c9845a6d1ffb54188c60`;
- a byte-identical complete primary rerun; and
- six focused regressions, including an unopened `m=191` mass identity.

Independent zero-primary-import audit:

- all 806 entries reconstructed;
- 4,013,245 finite Bellman states;
- 3,942,524 independent action comparisons;
- 3,943,330 transition-row states;
- normal and `python -O` outputs were byte-identical; and
- the audit source contains no optimizable `assert`.

The complete local repository suite passed **413/413**.  Targeted Ruff and
`git diff --check` passed.  Result SHA-256:
`b3c3077c893965bea9d4a5b7f05b9db4a515dbb3fbf6839d56144e3625245248`.
Primary summary SHA-256:
`215b2e4cb62570929cd76bafc9947c5bcf3bc8dbfcbca3c3840ce277875b17e0`.
Independent audit SHA-256:
`dd34e23a085366e788387c89694e9442608fe2166cdfb69f698d7b30adb821c1`.

## Product consequence

For `(m,eta)` in the fourth chamber, a reasoning system can compute the
optimal adaptive advantage in constant time from one central binomial
coefficient, keep the unique optimal fixed-budget baseline, and issue an
exact certificate that state `(m-2,m-3)` invalidates the formula above the
sharp endpoint.

## Limitations

The theorem is confined to the proved height-two fixed-`q` quotient, exact
support observation, unit discovery reward, positive linear price, rational
expectation, and `m>=7`.  It does not provide a fifth chamber, practical
large-arity materiality, noisy-support robustness, a higher-height result,
external mathematical review, or standalone novelty for the classical
hypergeometric mass identity.
