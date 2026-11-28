# Reproducibility

From the repository root:

```bash
python scripts/verify_qary_recursive_cycle_index_complement.py
python scripts/audit_qary_recursive_cycle_index_complement.py
pytest -q tests/test_qary_recursive_cycle_index_complement.py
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

On the 2026-11-29 runner, both scripts, Python compilation, and a direct call
to the targeted test passed.  `pytest` itself was not installed.  PDF
compilation was attempted but the local TeX format bundle was absent and the
network policy blocked Tectonic's bundle download; retain the LaTeX source and
compile it in hosted CI or another complete TeX environment.
