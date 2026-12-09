# Volume 12 · Advanced Linear Algebra and Geometry

An abstract linear algebra course for independent learners: vector spaces over general fields, duals and forms, inner products and spectra, canonical forms, tensors, and classical geometry.

## Contents

- `advanced-linear-algebra.pdf` — the finished book (cover, front matter, 16 chapters, 400 worked solutions, quick reference)
- `advanced-linear-algebra.html` — rendered HTML used to produce the PDF
- `complete-manuscript.md` — combined Markdown manuscript
- `front-matter.md`, `reference.md`
- `chapters/01-…` through `chapters/16-…`
- `figures.mjs` — original SVG figure generator (32 figures plus cover art)
- `build-book.mjs` — Markdown → HTML → PDF builder with browser-side audit
- `inspect-pdf.py` — PDF link, bookmark, and layout audit
- `review-layout.py` — contact sheets, diagram-page exports, and the per-figure ink/margin audit
- `qc-mathematics.py` — structural checks plus exact recomputation (SymPy: bases, kernels, duals, signatures, Gram–Schmidt, adjoints, eigenpairs, Cayley–Hamilton examples, tensors, SVD example)
- `verification/` — portable author-stage verification (52 symbolic checks + 104 figure checks) and independent cross-check suite (107 math + 13 figure checks) with saved evidence; see `verification/README.md`
- `book.css`, `package.json`, `package-lock.json`, `requirements.txt`

## Scope

Prerequisites: matrices, systems, determinants, eigenpairs (Volume 5); functions/polynomials (Volumes 2–3). No prior abstract algebra assumed beyond fields as scalar systems.

The route: abstract vector spaces over general fields; independence/bases/dimension; linear maps, rank–nullity, matrices as representations; change of basis and similarity; dual spaces/maps and annihilators; bilinear/quadratic forms, congruence, Sylvester signature; inner products (real/complex), orthogonality, Gram–Schmidt, projections; adjoints, normal operators, abstract least squares; eigenvalues/diagonalisability; characteristic/minimal polynomials and Cayley–Hamilton (stated); spectral theorem (Hermitian/symmetric, existence sketched); invariant subspaces, triangularisation/Schur; Jordan and rational canonical forms (stated where deep); tensor products concretely; affine/Euclidean/projective geometry; conics/quadrics, isometries, SVD/PCA applications.

Deeper results are used with hypotheses stated and labelled, not proved, where flagged (see `reference.md` proof-status list). Matrix verifications are evidence, never proof of general theorems.

## Build

Requires Node.js with npm, Google Chrome (used by `playwright-core`), and Python 3.

```sh
npm ci
npm run build          # writes advanced-linear-algebra.html, advanced-linear-algebra.pdf, complete-manuscript.md
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python qc-mathematics.py                    # 310 assertions; see QUALITY-CONTROL.md
.venv/bin/python inspect-pdf.py advanced-linear-algebra.pdf
.venv/bin/python review-layout.py
.venv/bin/python verification/vol-12-math-checks.py   # 52 checks
node verification/check-figures12.mjs                 # 104 figure checks
.venv/bin/python verification/crosscheck-vol-12-math-checks.py  # 107 cross-checks (Worker B)
node verification/crosscheck-figures12.mjs            # 13 cross-check figure checks
```

The build fails if question/answer counts are not 400/400, links are broken, IDs duplicate, math overflows, or raw markup leaks through. Display equations must begin on their own line (`\[` alone on a line, blank line before).

## Licensing

Educational content and diagrams: CC BY 4.0. Production and checking code: MIT. See the root licensing guide.

## Authorship

Drafted by **Muse Ember 1.1 Free** (delegated author role, Worker A) under the delegation brief, following Volumes 7/9 production templates with all prose, exercises, and figures original to this volume. No paid fallback was used; no additional agents were spawned. Independent cross-check (separate worker/pass, same model — Worker B) complete with documented corrections applied; see `production-review/findings/vol-12-review.md`. This is a same-model cross-check, not external peer review, and the volume is not approved for public release pending coordinator verification.
