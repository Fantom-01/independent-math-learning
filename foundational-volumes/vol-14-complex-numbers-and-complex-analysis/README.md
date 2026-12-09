# Volume 14 · Complex Numbers and Complex Analysis

Holomorphic functions, contours, residues, and conformal maps.

## Contents

- `complex-analysis.pdf` — the finished book (cover, front matter, 16 chapters, 400 worked solutions, quick reference)
- `complex-analysis.html` — rendered HTML used to produce the PDF
- `complete-manuscript.md` — combined Markdown manuscript
- `front-matter.md`, `reference.md`
- `chapters/` — 16 chapters (01–16)
- `figures.mjs` — original SVG figure generator (21 figures plus cover art)
- `build-book.mjs` — Markdown → HTML → PDF builder with browser-side audit
- `inspect-pdf.py` — PDF link, bookmark, and layout audit
- `review-layout.py` — contact sheets, diagram-page exports, ink/margin audit
- `qc-mathematics.py` — structural checks plus independent recomputation of numeric claims
- `verification/` — portable independent checks with saved evidence; see `verification/README.md`
- `book.css`, `package.json`, `package-lock.json`, `requirements.txt`

## Scope

Complex arithmetic/polar/roots, transformations, exp/log branches, trig/hyperbolic/powers, analyticity/cr, contour integrals, cauchy theorem/formula, taylor/laurent, singularities/residues, real integrals, maximum modulus/liouville/fta, conformal/mobius, argument principle/rouche, continuation/riemann sphere. Deeper results are used with hypotheses stated and labelled, not proved (see `reference.md` proof-status list and `QUALITY-CONTROL.md` limitations).

## Build

Requires Node.js with npm, Google Chrome (via `playwright-core`), and Python 3.

```sh
npm ci
npm run build
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python qc-mathematics.py
.venv/bin/python inspect-pdf.py complex-analysis.pdf
.venv/bin/python review-layout.py
.venv/bin/python verification/vol-14-math-checks.py
node verification/check-figures14.mjs
```

The build fails if question/answer counts are not 400/400, links are broken, IDs duplicate, math overflows, or raw markup leaks.

## Licensing

Educational content and diagrams: CC BY 4.0. Production and checking code: MIT.

## Authorship

Drafted by **Muse Ember 1.1 Free** (Worker B, delegated author role) under `DELEGATION-BRIEF.md`, following Volumes 9/7 production templates with all prose, exercises, solutions, and figures original to this volume. No paid fallback, no commits/pushes, no extra agents. Cross-check by worker a pending (coordinator stage); not approved for release pending coordinator verification.
