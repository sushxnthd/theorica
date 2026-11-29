# Reproducibility

From the repository root:

```bash
python scripts/verify_qary_recursive_cycle_index_complement.py
python scripts/audit_qary_recursive_cycle_index_complement.py
python scripts/verify_qary_complement_fixed_shape_recurrence.py
python scripts/audit_qary_complement_fixed_shape_recurrence.py
pytest -q tests/test_qary_recursive_cycle_index_complement.py
pytest -q tests/test_qary_complement_fixed_shape_recurrence.py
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

On the 2026-11-29 runner, all four scripts, Python compilation, and the targeted
tests passed.  PDF compilation was attempted earlier, but the local TeX format
bundle was absent and the network policy blocked Tectonic's bundle download;
retain the LaTeX source and compile it in hosted CI or another complete TeX
environment.
