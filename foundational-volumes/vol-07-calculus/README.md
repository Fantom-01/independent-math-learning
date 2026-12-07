# Volume 7 · Calculus

A first single-variable calculus course for independent learners, built to be read in order and worked with a pencil.

## Contents

- `calculus.pdf` — the finished book (cover, front matter, 16 chapters, 400 worked solutions, quick reference)
- `calculus.html` — rendered HTML used to produce the PDF
- `complete-manuscript.md` — combined Markdown manuscript
- `front-matter.md`, `reference.md`
- `chapters/01-…` through `chapters/16-…`
- `figures.mjs` — original SVG figure generator (30 figures plus cover art)
- `build-book.mjs` — Markdown → HTML → PDF builder with browser-side audit
- `inspect-pdf.py` — PDF link, bookmark, and layout audit
- `review-layout.py` — contact sheets, diagram-page exports, and the per-figure ink/margin audit
- `qc-mathematics.py` — structural and exact algebraic checks with SymPy
- `book.css`, `package.json`, `package-lock.json`, `requirements.txt`

## Scope

Prerequisites: arithmetic and algebra (Volumes 1–2), functions, graphs, exponentials, logarithms, trigonometry (Volume 3), and logic/proof language (Volume 4). No prior calculus is assumed, and Volume 6 is not a prerequisite.

The route: functions and secant lines; limits; continuity and the Intermediate Value Theorem; the derivative at a point; differentiation rules; the chain rule; exponential and logarithmic derivatives; trigonometric and inverse-trigonometric derivatives (radians); implicit differentiation and inverses; derivative geometry, extrema, and the Mean Value Theorem; optimization and related rates; accumulation and Riemann sums; the Fundamental Theorem of Calculus; substitution and integration by parts; numerical integration, error bounds, and improper integrals; sequences, series, and Taylor approximation with remainder bounds.

Deeper existence theorems are stated with their hypotheses and used, not fully proved: the Intermediate Value Theorem, Extreme Value Theorem, Mean Value Theorem, integrability of continuous functions, the inverse-function theorem, series convergence tests, and Taylor's theorem with Lagrange remainder.

## Build

Requires Node.js with npm, Google Chrome (used by `playwright-core` for pagination and the browser audit), and Python 3 for checks.

```sh
npm ci
npm run build          # writes calculus.html, calculus.pdf, complete-manuscript.md
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python qc-mathematics.py          # symbolic/numerical checks
.venv/bin/python inspect-pdf.py calculus.pdf   # links, bookmarks, layout
.venv/bin/python review-layout.py              # review images + diagram audit
```

The build fails if question/answer counts are not 400/400, links are broken, IDs duplicate, math overflows, or raw markup leaks through.

## Licensing

Educational content and diagrams: CC BY 4.0. Production and checking code: MIT. See the root licensing guide.

## Authorship

Drafted by **SubQ Savant 1.4 Free** (author role) under the delegation brief. Earlier attempts on other free models were blocked by provider quota; no paid fallback was used. Independent review by a separate reviewer is pending; this draft is not approved for public release.
