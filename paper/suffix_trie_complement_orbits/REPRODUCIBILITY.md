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
pytest -q tests/test_qary_recursive_cycle_index_complement.py
pytest -q tests/test_qary_complement_fixed_shape_recurrence.py
pytest -q tests/test_qary_height_two_complement_fixed_closed_form.py
pytest -q tests/test_qary_height_two_complement_fixed_indexing.py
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

On the 2026-11-29 runner, all eight scripts, Python compilation, the targeted
tests, and all 350 repository tests passed after the v0.4 integration.
Targeted Ruff checks passed; a whole-repository Ruff scan still reports
pre-existing style debt outside this result's files. PDF compilation was attempted
earlier, but the local TeX format
bundle was absent and the network policy blocked Tectonic's bundle download;
retain the LaTeX source and compile it in hosted CI or another complete TeX
environment.
