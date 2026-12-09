# Volume 9 · Numerical Methods and Optimisation

A first course in numerical analysis and optimisation for independent learners: approximation with error control, computation you can trust.

## Contents

- `numerical-methods.pdf` — the finished book (cover, front matter, 16 chapters, 400 worked solutions, quick reference)
- `numerical-methods.html` — rendered HTML used to produce the PDF
- `complete-manuscript.md` — combined Markdown manuscript
- `front-matter.md`, `reference.md`
- `chapters/01-…` through `chapters/16-…`
- `figures.mjs` — original SVG figure generator (32 figures plus cover art)
- `build-book.mjs` — Markdown → HTML → PDF builder with browser-side audit
- `inspect-pdf.py` — PDF link, bookmark, and layout audit
- `review-layout.py` — contact sheets, diagram-page exports, and the per-figure ink/margin audit
- `qc-mathematics.py` — structural checks plus recomputation of method outputs (roots, quadrature orders, linear solves, least squares, eigenvalues, optimisation iterates) with exact arithmetic where the book is exact
- `verification/` — portable independent-review checks (262 mathematics checks + 43 figure-data checks) with saved evidence; see `verification/README.md`
- `book.css`, `package.json`, `package-lock.json`, `requirements.txt`

## Scope

Prerequisites: algebra and functions (Volumes 2–3), linear algebra including eigenpairs (Volume 5), limits, derivatives, integrals, and Taylor's theorem (Volume 7), and basic programming. No prior numerical analysis is assumed.

The route: errors, floating point, cancellation, conditioning; algorithms and convergence rates; bisection and fixed-point iteration; Newton, secant, false position, hybrids; polynomial interpolation and Runge's phenomenon; splines and monotonicity; numerical differentiation with the truncation/roundoff trade-off; Newton–Cotes, Gauss, adaptive, singular, and Monte Carlo integration; Gaussian elimination, pivoting, LU, conditioning; Jacobi, Gauss–Seidel, conjugate gradient; least squares and overfitting; eigenvalues by power, inverse, Rayleigh, QR; unconstrained optimisation (gradient descent, line search, Newton, BFGS); constrained optimisation (Lagrange, KKT, penalties, LP); and reliability — verification, validation, scaling, reproducibility.

Deeper results are used with hypotheses stated and labelled, not proved: CG termination and rates, KKT necessity under qualification and sufficiency under convexity, spline \(O(h^4)\) order, QR-algorithm properties, BFGS properties, LP vertex theorem, and backward stability of pivoted elimination. Finite-precision computation is never presented as proof.

## Build

Requires Node.js with npm, Google Chrome (used by `playwright-core`), and Python 3.

```sh
npm ci
npm run build          # writes numerical-methods.html, numerical-methods.pdf, complete-manuscript.md
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python qc-mathematics.py                    # 375 assertions (211 structural, 164 computational); 95 of 400 labels have direct computational checks, the rest are structural/conceptual (see QUALITY-CONTROL.md)
.venv/bin/python inspect-pdf.py numerical-methods.pdf # links, bookmarks, layout
.venv/bin/python review-layout.py                     # review images + diagram audit
.venv/bin/python verification/vol-09-math-checks.py   # reviewer portable suite (262 checks)
node verification/check-figures09.mjs                  # figure-data regression (43 checks)
```

The build fails if question/answer counts are not 400/400, links are broken, IDs duplicate, math overflows, or raw markup leaks through.

## Licensing

Educational content and diagrams: CC BY 4.0. Production and checking code: MIT. See the root licensing guide.

## Authorship

Drafted by **Muse Ember 1.1 Free** (delegated author role) under the delegation brief, following Volume 7's production template with all content and figures original to this volume. No paid fallback was used. Independent review by a separate Muse Ember worker/pass is complete (acceptable-with-minor-fixes after documented corrections; see `verification/REVIEW.md`); this draft is not approved for public release pending the coordinator's decision.
