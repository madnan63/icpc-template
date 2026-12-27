# ICPC Python Reference

[Open the indexed PDF](output/ICPC_Individual_Review_v5.pdf) · [LaTeX source](template.tex)

The first page of the PDF is a clickable contest index with 99 entries. The 25 numbered reference pages follow it. Select **Index** in a page header to return. Print all 26 pages on 13 A4 sheets using double-sided printing and long-edge binding.

## Build the PDF

Use pdfLaTeX in Overleaf or run these commands from the repository root. The second pass resolves the index, links and bookmarks.

```sh
pdflatex -halt-on-error template.tex
pdflatex -halt-on-error template.tex
```

The source is self-contained. Changes to the Python files must also be reflected in the printed listings. When adding an indexed topic, use the existing `\idxentry` pattern with a matching label or anchor. Check the printed page pointers and header labels after repagination.

## Layout

- `code/01_python` — Python syntax, fast I/O, integer dictionaries and interactive problems
- `code/02_binary_search` — binary search on the answer
- `code/03_number_theory` — primes, factorization and combinatorics
- `code/04_geometry` — polygon area
- `code/05_graph` — traversals, shortest paths, grids, DSU, MST, Euler tours and binary lifting
- `code/06_data_structures` — Fenwick and segment trees, sparse tables, compression and inversions
- `notes` — formulas and short reference material

## Third-party code

[Binary lifting](code/05_graph/binary_lifting_on_tree.py) adapts [PyRival](https://github.com/cheran-senthil/PyRival/blob/master/pyrival/graphs/binary_lifting_on_tree.py) under the [Apache 2.0 license](LICENSE-PyRival.txt). It supports both neighbor IDs and weighted edges. See pages 19–20 for examples.
