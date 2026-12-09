# Volume 10 · Multivariable Calculus and Differential Equations

A first course in calculus in several variables and ordinary differential equations for independent learners: fields, flows, and dynamics.

## Contents

- `multivariable.pdf` — the finished book (cover, front matter, 16 chapters, 400 worked solutions, quick reference)
- `multivariable.html` — rendered HTML used to produce the PDF
- `complete-manuscript.md` — combined Markdown manuscript
- `front-matter.md`, `reference.md`
- `chapters/01-…` through `chapters/16-…`
- `figures.mjs` — original SVG figure generator (32 figures plus cover art)
- `build-book.mjs` — Markdown → HTML → PDF builder with browser-side audit
- `inspect-pdf.py` — PDF link, bookmark, and layout audit
- `review-layout.py` — contact sheets, diagram-page exports, and the per-figure ink/margin audit
- `qc-mathematics.py` — structural checks plus recomputation (vectors, partials, iterated integrals, line/surface integrals, ODE substitution, Euler/RK4)
- `verification/` — portable author-stage verification (65 symbolic/numeric checks + 105 figure checks) and independent cross-check suite (92 math + 14 figure checks) with saved evidence; see `verification/README.md`
- `book.css`, `package.json`, `package-lock.json`, `requirements.txt`

## Scope

Prerequisites: functions, limits, derivatives, integrals (Volume 7); vectors and matrices (Volume 5). No prior multivariable calculus or ODEs assumed.

The route: geometry of \(\mathbb{R}^n\), curves and surfaces; limits and continuity, partial derivatives and differentiability, gradient and chain rule, optimisation and Lagrange multipliers; double/triple integrals with polar/cylindrical/spherical coordinates; vector fields, line integrals, conservative fields, Green, divergence/curl with divergence theorem, Stokes; first-order ODEs, second-order constant-coefficient equations with resonance, systems and phase portraits, Euler/RK4 numerics and modelling.

Deeper results are used with hypotheses stated and labelled, not proved: Fubini/change of variables, Hessian test, Lagrange condition, Green/Stokes/divergence theorems, existence–uniqueness, trace–determinant classification, Hartman–Grobman, Euler/RK4 orders. Finite computations are never presented as proof.

## Build

Requires Node.js with npm, Google Chrome (used by `playwright-core`), and Python 3.

```sh
npm ci
npm run build          # writes multivariable.html, multivariable.pdf, complete-manuscript.md
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python qc-mathematics.py                    # 363 assertions; see QUALITY-CONTROL.md
.venv/bin/python inspect-pdf.py multivariable.pdf     # links, bookmarks, layout
.venv/bin/python review-layout.py                     # review images + diagram audit
.venv/bin/python verification/vol-10-math-checks.py   # 65 checks
node verification/check-figures10.mjs                 # 105 figure checks
.venv/bin/python verification/crosscheck-vol-10-math-checks.py  # 92 cross-checks (Worker B)
node verification/crosscheck-figures10.mjs            # 14 cross-check figure checks
```

The build fails if question/answer counts are not 400/400, links are broken, IDs duplicate, math overflows, or raw markup leaks through. Display equations must begin on their own line (`\[` alone on a line, blank line before) — the build's display-math rule requires it.

## Licensing

Educational content and diagrams: CC BY 4.0. Production and checking code: MIT. See the root licensing guide.

## Authorship

Drafted by **Muse Ember 1.1 Free** (delegated author role, Worker A) under the delegation brief, following Volumes 7/9 production templates with all prose, exercises, and figures original to this volume. No paid fallback was used; no additional agents were spawned. Independent cross-check (separate worker/pass, same model — Worker B) complete with documented corrections applied; see `production-review/findings/vol-10-review.md`. This is a same-model cross-check, not external peer review, and the volume is not approved for public release pending coordinator verification.
