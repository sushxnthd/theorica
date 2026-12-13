# Corrected frozen protocol: exact fifth adaptivity chamber

Date frozen: 2026-12-03 UTC

Parent falsification commit: `0c598c64a6d578d50fde79ce1376c46755908250`

## Correction forced by the preserved counterexample

The first protocol was falsified at `m=8` because
`A=F=4/15`.  This new protocol changes only that endpoint statement and
restarts the experiment from the preserved negative result.

For `m>=8`, define

```text
L = 1/(2m-1),       T = 2/(2m-1),
C = 1/(m-1),        U = 3/(2m-1),
V = 3/(2m-2),       W = 3/(2m-3),
A = 4/(2m-1),       F = m/(2(2m-1)),
D = binom(2m-2,m-1).
```

The corrected endpoint law is frozen as

```text
U < V < W < A <= F,
```

with `A=F` if and only if `m=8`, and `A<F` for every `m>=9`.

For every `V<=eta<=W`, budget `m` is predicted to remain the unique best
fixed budget and the adaptive advantage is predicted to equal

```text
(m/D)(eta-L)
+ (m(m-1)(m-2)/(2D))(eta-T)
+ (m(m-1)/D)(eta-C)
+ (m(m-1)(m-2)^2(m-3)/(12D))(eta-U)
+ (m(m-1)(m-2)(m-3)/(3D))(eta-V).
```

The fifth coefficient is frozen as `P(R_(m-2)=m-3)`.  State
`(m-2,m-3)` must tie at `V` and become the only newly negative state above
it.  State `(m-3,m-3)` must tie at `W`, proving the sharp upper boundary.

## Frozen execution

The primary sweep and six sealed cases are unchanged from the falsified
protocol: every `8<=m<=167`, five rational prices per arity, and sealed cases
at `m=173,179,181,191,8,9`.  Exact forward propagation, every fixed budget,
state signatures, hinge masses, deterministic reruns, a zero-primary-import
Bellman audit under normal and optimized Python, and the no-optimizable-assert
check remain mandatory.

Any further mismatch falsifies this corrected theorem.  Negative results will
again be retained without retuning.

## Claim boundary

The experiment remains confined to the proved height-two quotient, exact
support observation, unit discovery reward, positive linear price, and
rational expectation.  It does not establish noisy-support robustness,
higher-height behavior, practical materiality, or external novelty.
