# Volume 5 · Linear Algebra

Fifth foundation volume in **Mathematics for Independent Learners**.

## Reading files

- `linear-algebra.pdf` — primary reading edition with clickable contents and reciprocal question/solution links.
- `linear-algebra.html` — linked HTML companion, generated locally by the build and not committed.
- `complete-manuscript.md` — combined editable manuscript, with all solutions at the end.
- `chapters/` — authoritative chapter sources; each contains a `<!-- SOLUTIONS -->` separator for production.
- `QUALITY-CONTROL.md` — checking record and limitations.

Prerequisites: arithmetic/algebra from Volumes 1–2, coordinates/functions from Volume 3, and proof/function language from Volume 4. Neither calculus nor programming experience is required.

## Chapter sequence

1. Vectors, Coordinates, and Linear Combinations
2. Length, Dot Products, and Angles
3. Linear Systems and Their Geometry
4. Elimination, Pivots, and Free Variables
5. Matrix Arithmetic and Composition
6. Linear Transformations and Geometry
7. Inverses, Rank, and Solvability
8. Span, Subspaces, and Vector Spaces
9. Independence, Bases, and Coordinates
10. Linear Maps, Kernels, and Dimension
11. Determinants, Area, and Orientation
12. Eigenvectors and Repeated Transformations
13. Orthonormal Bases and Orthogonal Projection
14. Least Squares and Data Fitting
15. Symmetric Matrices and Quadratic Forms
16. Singular Values, Approximation, and Reliable Computing

Each chapter has three readiness questions, two guided questions, and twenty independent exercises: **400 indexed questions total**. Multipart questions count as one label.

Independent categories are fluency, understanding, error analysis, applications, transfer/review, and optional challenge. Answers are collected only in the final part of the built book.

The full spectral theorem and general truncated-SVD optimality are explicitly used without complete proofs. Other advanced subjects, including full complex theory and numerical linear algebra, are not claimed as prerequisites or completed courses.

## Rebuild

Requirements: Node.js, Python 3, and Google Chrome.

```sh
npm ci
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
npm run check:math
npm run build
.venv/bin/python inspect-pdf.py linear-algebra.pdf
.venv/bin/python review-layout.py
```

`CHROME_PATH` selects another compatible Chrome executable. `PYTHON` selects an alternative Python with PyMuPDF.

- `build-book.mjs`: Markdown/KaTeX/SVG rendering, linked labels, stable PDF contents pagination, and HTML audit.
- `figures.mjs`: original explanatory diagrams; plane geometry uses equal coordinate scales.
- `qc-mathematics.py`: selected exact answers, symbolic identities, example reconstruction, and finite structural tests.
- `inspect-pdf.py`: actual PDF destinations, links from the expected source pages, bookmarks, and text bounds.
- `review-layout.py`: contact sheets and full-size diagram pages for visual inspection.

Historical scaffold-creation tooling is omitted from this publication and is not needed for rebuilding.

All visual assets were generated locally. No subagents or external contributors were used in the initial authoring.

## Licensing

Book content and original diagrams: **CC BY 4.0**. Production/checking code and stylesheets: **MIT**. See the repository's [licensing guide](../../LICENSE.md).
