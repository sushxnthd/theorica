# Reproducibility

From the repository root:

```bash
python scripts/verify_qary_recursive_cycle_index_complement.py
python scripts/audit_qary_recursive_cycle_index_complement.py
python scripts/verify_qary_complement_fixed_shape_recurrence.py
python scripts/audit_qary_complement_fixed_shape_recurrence.py
python scripts/verify_qary_height_two_complement_fixed_closed_form.py
python scripts/audit_qary_height_two_complement_fixed_closed_form.py
python scripts/verify_qary_height_two_complement_fixed_indexing.py
python scripts/audit_qary_height_two_complement_fixed_indexing.py
python scripts/verify_qary_height_two_complement_fixed_stratified.py
python scripts/audit_qary_height_two_complement_fixed_stratified.py
python scripts/verify_qary_height_two_complement_fixed_support.py
python scripts/audit_qary_height_two_complement_fixed_support.py
python scripts/verify_qary_height_two_complement_fixed_joint_frontier.py
python scripts/audit_qary_height_two_complement_fixed_joint_frontier.py
python scripts/verify_qary_height_two_conditional_support_mode.py
python scripts/audit_qary_height_two_conditional_support_mode.py
python scripts/verify_qary_height_two_conditional_support_hypergeometric.py
python scripts/audit_qary_height_two_conditional_support_hypergeometric.py
python scripts/verify_qary_height_two_conditional_support_polya.py
python scripts/audit_qary_height_two_conditional_support_polya.py
python scripts/verify_qary_height_two_support_hitting_time.py
python scripts/audit_qary_height_two_support_hitting_time.py
python scripts/verify_qary_height_two_support_utility_policy.py
python scripts/audit_qary_height_two_support_utility_policy.py
pytest -q tests/test_qary_recursive_cycle_index_complement.py
pytest -q tests/test_qary_complement_fixed_shape_recurrence.py
pytest -q tests/test_qary_height_two_complement_fixed_closed_form.py
pytest -q tests/test_qary_height_two_complement_fixed_indexing.py
pytest -q tests/test_qary_height_two_complement_fixed_stratified.py
pytest -q tests/test_qary_height_two_complement_fixed_support.py
pytest -q tests/test_qary_height_two_complement_fixed_joint_frontier.py
pytest -q tests/test_qary_height_two_conditional_support_mode.py
pytest -q tests/test_qary_height_two_conditional_support_hypergeometric.py
pytest -q tests/test_qary_height_two_conditional_support_polya.py
pytest -q tests/test_qary_height_two_support_hitting_time.py
pytest -q tests/test_qary_height_two_support_utility_policy.py
cd paper/suffix_trie_complement_orbits
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The primary method propagates exact cycle-type multiplicities through the
rooted-tree wreath product.  The audit uses only canonical unordered child-
shape multisets and complement recursion; it imports no production module and
contains no cycle-distribution logic.

The two-scalar script separately propagates only `(N,F)`.  Its audit imports no
production module, independently rebuilds the wreath cycle distribution for
all three sealed holdouts, and explicitly enumerates all 924 senary height-two
shapes.

The height-two verifier evaluates the exact binomial formula and independently
checks it against the two-scalar fixed-multiset sum. Its audit imports no
production module and explicitly enumerates all 246,246 unordered shapes in
the sealed `q=8,9,10` families, preserving per-family all-shape and fixed-shape
stream hashes.

The constructive-indexing verifier uses lexicographic combination rank/unrank
to enumerate only fixed classes. Its audit imports no production module,
exhaustively checks all 3,409,588 ambient `q=11,12` shapes, requires exact-set
equality at `q=12`, and independently regenerates the entire `q=14` stream.

The stratified verifier constructs a separate gap-free combination index for
every central-multiplicity stratum. Its audit imports no production module,
enumerates all corresponding combinations independently, and matches every
local stream plus the canonical global image and exact moments at
`q=16,18,20` (246,246 fixed classes in total).

The support-budget verifier factorizes every child-type support cell into an
active-coordinate subset and a positive composition, then ranks the Cartesian
cell directly. Its zero-production-import audit starts from raw bar placements
and independently rebuilds the support histograms and budget streams. Both
paths reconstruct all 13,810,188 fixed classes at `q=22,24,26`.

The joint-frontier verifier constructs the exact bivariate cell table and
factorized rank/unrank indices, then concatenates cells under simultaneous
central-multiplicity and support constraints. Its zero-production-import
audit uses a coordinate-by-coordinate mass/support dynamic program rather
than the closed form, matches every sealed cell and conditional moment at
`q=28,30,32`, and checks direct weak-composition enumeration through `q=12`.

The conditional-mode verifier uses the closed-form adjacent ratio and exact
integer division to identify all modal support cells. Its zero-production-
import audit obtains the same rows with coordinate-by-coordinate mass/support
dynamic programming. Ten frozen rows at `q=34,36,40`, all 230 rows through
`q=40`, and direct weak-composition enumeration through `q=14` are checked.

The conditional-distribution verifier normalizes the joint row as an exact
hypergeometric mass and checks rational first and second moments for all 350
rows through `q=50`. Its zero-production-import audit reconstructs sealed
rows by coordinate dynamic programming; direct enumeration checks through
`q=14`.

The pathwise-coupling verifier propagates the exact two-transition support
chain and compares it with every closed row through `q=60`.  Its independent
audit imports no production code and propagates integer weights of reinforced
draw histories instead of evaluating the hypergeometric formula.  Direct
weighted sequence enumeration checks `m<=6`; weak-composition enumeration
checks through `q=16`.

The hitting-time verifier evaluates the exact first-passage mass, CDF, minimal
valid budget, reciprocal full-support boundary, and finite/infinite mean split.
Its zero-production-import audit obtains first-hit masses from successive
integer-path CDF differences.  Both checked 860 rows and 22,960 first hits
through `q=80`; all four sealed `q=62,66,70,74` targets were infeasible and
remain preserved as negative results.

The support-utility verifier evaluates the closed mean, exact adjacent
marginal, integer price boundary, and every co-optimal budget.  Its independent
audit imports no production code and counts weak compositions by mass and
support with a coordinate DP before maximizing each exact utility row.  The
primary checker tested 6,141 prices through `q=120`; the audit independently
reproduced the sealed full, zero, interior, and tie regimes.

On the 2026-11-30 runner, the new primary and audit artifacts reproduced
byte-for-byte, six targeted tests passed, the complete local repository suite
passed 360/360, and targeted Ruff checks passed. Exact-head hosted CI remains
a separate gate.
For the hypergeometric extension, three targeted tests and the complete
363-test suite passed with targeted Ruff clean.
For the pathwise coupling, four targeted tests and the complete 367-test suite
passed with targeted Ruff clean on the 2026-12-02 runner.
For the support hitting-time boundary, four targeted tests and the complete
371-test suite passed with targeted Ruff clean on the 2026-12-02 runner.
For the support-utility policy, four targeted tests and the complete 375-test
suite passed with targeted Ruff clean on the 2026-12-02 runner.
Targeted Ruff checks passed; a whole-repository Ruff scan still reports
pre-existing style debt outside this result's files. PDF compilation was attempted
earlier, but the local TeX format
bundle was absent and the network policy blocked Tectonic's bundle download;
retain the LaTeX source and compile it in hosted CI or another complete TeX
environment.

## Exact sixth adaptivity chamber

```bash
python scripts/verify_qary_height_two_adaptivity_sixth_chamber.py \
  --output results/qary_height_two_adaptivity_sixth_chamber/results.json \
  --summary-output results/qary_height_two_adaptivity_sixth_chamber/summary.json
python scripts/audit_qary_height_two_adaptivity_sixth_chamber.py \
  results/qary_height_two_adaptivity_sixth_chamber/results.json \
  --output results/qary_height_two_adaptivity_sixth_chamber/audit.json
python -O scripts/audit_qary_height_two_adaptivity_sixth_chamber.py \
  results/qary_height_two_adaptivity_sixth_chamber/results.json \
  --output /tmp/qary-height-two-sixth-audit-optimized.json
cmp results/qary_height_two_adaptivity_sixth_chamber/audit.json \
  /tmp/qary-height-two-sixth-audit-optimized.json
pytest -q tests/test_qary_height_two_adaptivity_sixth_chamber.py
```

The primary implementation propagates exact stopped mass.  The independent
audit imports no primary code and reconstructs both transition rows and the
optimal value with backward Bellman recursion.  The `m=8` fixed-budget
collision is a required excluded-scope control.

## Exact seventh adaptivity chamber

```bash
python scripts/verify_qary_height_two_adaptivity_seventh_chamber.py \
  --output results/qary_height_two_adaptivity_seventh_chamber/results.json \
  --summary-output results/qary_height_two_adaptivity_seventh_chamber/summary.json
python scripts/audit_qary_height_two_adaptivity_seventh_chamber.py \
  results/qary_height_two_adaptivity_seventh_chamber/results.json \
  --output results/qary_height_two_adaptivity_seventh_chamber/audit.json
python -O scripts/audit_qary_height_two_adaptivity_seventh_chamber.py \
  results/qary_height_two_adaptivity_seventh_chamber/results.json \
  --output /tmp/qary-height-two-seventh-audit-optimized.json
cmp results/qary_height_two_adaptivity_seventh_chamber/audit.json \
  /tmp/qary-height-two-seventh-audit-optimized.json
pytest -q tests/test_qary_height_two_adaptivity_seventh_chamber.py
```

The primary implementation propagates exact stopped mass.  The independent
audit imports no primary code and reconstructs both transition rows and the
optimal value with backward Bellman recursion.  The `m=8` fixed-budget
collision remains a required excluded-scope control.


## Exact adaptivity-onset gap

```bash
python scripts/verify_qary_height_two_adaptivity_onset_gap.py \
  --output results/qary_height_two_adaptivity_onset_gap/results.json
python scripts/audit_qary_height_two_adaptivity_onset_gap.py \
  results/qary_height_two_adaptivity_onset_gap/results.json \
  --output results/qary_height_two_adaptivity_onset_gap/audit.json
pytest -q tests/test_qary_height_two_adaptivity_onset_gap.py
```

The primary implementation propagates exact stopped state mass.  The audit
imports no primary code and independently uses finite Bellman recursion plus
transition-row recurrence.


## Exact third adaptivity chamber

```bash
python scripts/verify_qary_height_two_adaptivity_third_chamber.py \
  --output /tmp/qary-height-two-third-full.json \
  --summary-output results/qary_height_two_adaptivity_third_chamber/primary_summary.json
python scripts/audit_qary_height_two_adaptivity_third_chamber.py \
  /tmp/qary-height-two-third-full.json \
  --output results/qary_height_two_adaptivity_third_chamber/audit.json
python -O scripts/audit_qary_height_two_adaptivity_third_chamber.py \
  /tmp/qary-height-two-third-full.json \
  --output /tmp/qary-height-two-third-audit-optimized.json
cmp results/qary_height_two_adaptivity_third_chamber/audit.json \
  /tmp/qary-height-two-third-audit-optimized.json
pytest -q tests/test_qary_height_two_adaptivity_third_chamber.py
```

The full 780-row exact grid is reproducible but intentionally written to a
temporary path; the durable primary summary binds it by SHA-256 and preserves
all sealed cases.  The audit imports no primary code and reconstructs the
finite Bellman recursion and transition rows independently.


## Exact fourth adaptivity chamber

```bash
python scripts/verify_qary_height_two_adaptivity_fourth_chamber.py \
  --output /tmp/qary-height-two-fourth-full.json \
  --summary-output results/qary_height_two_adaptivity_fourth_chamber/summary.json
python scripts/audit_qary_height_two_adaptivity_fourth_chamber.py \
  /tmp/qary-height-two-fourth-full.json \
  --output results/qary_height_two_adaptivity_fourth_chamber/audit.json
python -O scripts/audit_qary_height_two_adaptivity_fourth_chamber.py \
  /tmp/qary-height-two-fourth-full.json \
  --output /tmp/qary-height-two-fourth-audit-optimized.json
cmp results/qary_height_two_adaptivity_fourth_chamber/audit.json \
  /tmp/qary-height-two-fourth-audit-optimized.json
pytest -q tests/test_qary_height_two_adaptivity_fourth_chamber.py
```

The primary implementation propagates exact stopped state mass and enumerates
every fixed budget.  Its complete temporary result and durable summary
reproduced byte-for-byte; the summary binds the full grid by SHA-256.
The audit imports no primary code and reconstructs finite Bellman values and
transition rows independently.  Normal and optimized audit artifacts were
byte-identical; six targeted tests and the complete 413-test suite passed.

## Corrected exact fifth adaptivity chamber

The first frozen protocol is retained as a falsification: at `m=8`, its
claimed strict order fails because `4/(2m-1)=m/(2(2m-1))=4/15`.  The
corrected protocol changes only that endpoint statement and is reproduced by:

```bash
python scripts/verify_qary_height_two_adaptivity_fifth_chamber.py \
  --output results/qary_height_two_adaptivity_fifth_chamber/results.json \
  --summary-output results/qary_height_two_adaptivity_fifth_chamber/summary.json
python scripts/audit_qary_height_two_adaptivity_fifth_chamber.py \
  results/qary_height_two_adaptivity_fifth_chamber/results.json \
  --output results/qary_height_two_adaptivity_fifth_chamber/audit.json
python -O scripts/audit_qary_height_two_adaptivity_fifth_chamber.py \
  results/qary_height_two_adaptivity_fifth_chamber/results.json \
  --output /tmp/qary-height-two-fifth-audit-optimized.json
cmp results/qary_height_two_adaptivity_fifth_chamber/audit.json \
  /tmp/qary-height-two-fifth-audit-optimized.json
pytest -q tests/test_qary_height_two_adaptivity_fifth_chamber.py
```

The primary implementation uses exact rational forward propagation and
enumerates every fixed budget.  A second complete execution must reproduce
both its full result and durable summary byte-for-byte.  The audit imports no
primary code and independently reconstructs finite Bellman values, fixed
budgets, hinge masses, state signatures, and transition rows.  Seven focused
tests and the complete 420-test suite passed.

## Exact eighth adaptivity chamber

```bash
python scripts/verify_qary_height_two_adaptivity_eighth_chamber.py \
  --output results/qary_height_two_adaptivity_eighth_chamber/results.json \
  --summary-output results/qary_height_two_adaptivity_eighth_chamber/summary.json
gzip -n -9 -c results/qary_height_two_adaptivity_eighth_chamber/results.json \
  > results/qary_height_two_adaptivity_eighth_chamber/results.json.gz
python scripts/audit_qary_height_two_adaptivity_eighth_chamber.py \
  results/qary_height_two_adaptivity_eighth_chamber/results.json \
  --output results/qary_height_two_adaptivity_eighth_chamber/audit.json
python -O scripts/audit_qary_height_two_adaptivity_eighth_chamber.py \
  results/qary_height_two_adaptivity_eighth_chamber/results.json \
  --output /tmp/qary-height-two-eighth-audit-optimized.json
cmp results/qary_height_two_adaptivity_eighth_chamber/audit.json \
  /tmp/qary-height-two-eighth-audit-optimized.json
pytest -q tests/test_qary_height_two_adaptivity_eighth_chamber.py
```

The primary implementation propagates exact stopped state mass and enumerates
every fixed budget. The audit imports no primary code and reconstructs both
transition rows and optimal stopping values by backward Bellman recursion.
The `m=9` fixed-budget collision is a required excluded-scope control.

## Exact ninth adaptivity chamber

```bash
python scripts/verify_qary_height_two_adaptivity_ninth_chamber.py \\
  --output results/qary_height_two_adaptivity_ninth_chamber/results.json \\
  --summary-output results/qary_height_two_adaptivity_ninth_chamber/summary.json
gzip -n -9 -c results/qary_height_two_adaptivity_ninth_chamber/results.json \\
  > results/qary_height_two_adaptivity_ninth_chamber/results.json.gz
python scripts/audit_qary_height_two_adaptivity_ninth_chamber.py \\
  results/qary_height_two_adaptivity_ninth_chamber/results.json \\
  --output results/qary_height_two_adaptivity_ninth_chamber/audit.json
python -O scripts/audit_qary_height_two_adaptivity_ninth_chamber.py \\
  results/qary_height_two_adaptivity_ninth_chamber/results.json \\
  --output /tmp/qary-height-two-ninth-audit-optimized.json
cmp results/qary_height_two_adaptivity_ninth_chamber/audit.json \\
  /tmp/qary-height-two-ninth-audit-optimized.json
pytest -q tests/test_qary_height_two_adaptivity_ninth_chamber.py
```

The primary implementation propagates exact stopped state mass and enumerates
every fixed budget. The audit imports no primary code and independently
reconstructs recursive transition rows, Bellman values, state signatures,
and the sharp `m=9` comparator-change control.

## Global height-two adaptivity hinge sum

```bash
python scripts/verify_qary_height_two_global_adaptivity_hinge_sum.py \
  --output results/qary_height_two_global_adaptivity_hinge_sum/results.json \
  --summary-output results/qary_height_two_global_adaptivity_hinge_sum/summary.json
gzip -n -9 -c results/qary_height_two_global_adaptivity_hinge_sum/results.json \
  > results/qary_height_two_global_adaptivity_hinge_sum/results.json.gz
python scripts/audit_qary_height_two_global_adaptivity_hinge_sum.py \
  results/qary_height_two_global_adaptivity_hinge_sum/results.json \
  --output results/qary_height_two_global_adaptivity_hinge_sum/audit.json
python -O scripts/audit_qary_height_two_global_adaptivity_hinge_sum.py \
  results/qary_height_two_global_adaptivity_hinge_sum/results.json \
  --output /tmp/global-hinge-audit-optimized.json
cmp results/qary_height_two_global_adaptivity_hinge_sum/audit.json \
  /tmp/global-hinge-audit-optimized.json
pytest -q tests/test_qary_height_two_global_adaptivity_hinge_sum.py
pytest -q
```

The primary implementation uses exact rational stopped-state propagation and
the closed occupancy support law. The audit imports no primary or chamber
checker and independently builds recursive transition rows, solves the finite
Bellman recursion, enumerates every fixed budget, and reproduces signatures
and the above-boundary refusal.

## Global best-fixed hinge decomposition

```bash
python scripts/verify_qary_height_two_global_best_fixed_hinge_decomposition.py \
  --output results/qary_height_two_global_best_fixed_hinge_decomposition/results.json \
  --summary-output results/qary_height_two_global_best_fixed_hinge_decomposition/summary.json \
  --prior-result results/qary_height_two_global_adaptivity_hinge_sum/results.json.gz
gzip -n -9 -c results/qary_height_two_global_best_fixed_hinge_decomposition/results.json \
  > results/qary_height_two_global_best_fixed_hinge_decomposition/results.json.gz
cat results/qary_height_two_global_best_fixed_hinge_decomposition/results.json.gz.part* \
  > /tmp/global-best-fixed-results.json.gz
sha256sum /tmp/global-best-fixed-results.json.gz
gzip -dc /tmp/global-best-fixed-results.json.gz \
  > results/qary_height_two_global_best_fixed_hinge_decomposition/results.json
python scripts/audit_qary_height_two_global_best_fixed_hinge_decomposition.py \
  results/qary_height_two_global_best_fixed_hinge_decomposition/results.json \
  --output results/qary_height_two_global_best_fixed_hinge_decomposition/audit.json
python -O scripts/audit_qary_height_two_global_best_fixed_hinge_decomposition.py \
  results/qary_height_two_global_best_fixed_hinge_decomposition/results.json \
  --output /tmp/global-best-fixed-audit-optimized.json
cmp results/qary_height_two_global_best_fixed_hinge_decomposition/audit.json \
  /tmp/global-best-fixed-audit-optimized.json
pytest -q tests/test_qary_height_two_global_best_fixed_hinge_decomposition.py
pytest -q
```

The primary implementation compares exact forward stopping, backward Bellman
recursion, all fixed budgets, and both hinge decompositions. The audit imports
no primary or prior checker and reconstructs transition rows, Bellman values,
fixed comparators, tied-cutoff identities, state signatures, and the
negative-price refusal independently.

## Arbitrary-height paired-support transfer

```bash
python scripts/verify_involution_paired_support_global_policy.py
python scripts/audit_involution_paired_support_global_policy.py
pytest -q tests/test_involution_paired_support_global_policy.py
sha256sum results/involution_paired_support_global_policy/*
```

The primary verifier scans the full 1,088,430-parent `q=4,h=3` catalogue,
checks every exact policy boundary and chamber, and preserves the frozen
`P=1,H=2,eta=0` counterexample.  The audit imports no primary implementation:
it constructively rebuilds the height-three fixed catalogue, independently
derives the complete-tree recurrence, and recomputes Bellman values, fixed
optima, and hinge decompositions from the compressed raw evidence.

## Sparse paired-support first passage

```bash
python scripts/verify_involution_paired_support_first_passage.py
python scripts/audit_involution_paired_support_first_passage.py
pytest -q tests/test_involution_paired_support_first_passage.py
sha256sum results/involution_paired_support_first_passage/*
```

The primary implementation evaluates the closed first-stop law and compares
every distribution and moment with direct state propagation and backward
Bellman recursion.  The audit imports no primary implementation and
independently reconstructs all occupancy rows, stopped processes, Bellman
values, complete-tree recurrences, digests, and aggregates.  Deterministic
gzip output uses an empty filename and timestamp zero.
