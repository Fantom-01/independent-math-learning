# Volume 8 · Abstract Algebra: Groups, Rings, and Fields

A first abstract algebra course for independent learners, built to be read in order and worked with a pencil.

## Contents

- `abstract-algebra.pdf` — the finished book (cover, front matter, 16 chapters, 400 worked solutions, quick reference)
- `abstract-algebra.html` — rendered HTML used to produce the PDF
- `complete-manuscript.md` — combined Markdown manuscript
- `front-matter.md`, `reference.md`
- `chapters/01-…` through `chapters/16-…`
- `figures.mjs` — original SVG figure generator (23 figures plus cover art)
- `build-book.mjs` — Markdown → HTML → PDF builder with browser-side audit
- `inspect-pdf.py` — PDF link, bookmark, and layout audit
- `review-layout.py` — contact sheets, diagram-page exports, and the per-figure ink/margin audit
- `qc-mathematics.py` — structural checks plus brute-force/exact mathematical checks (groups, permutations, polynomials, finite fields, codes, RSA/DH)
- `book.css`, `package.json`, `package-lock.json`, `requirements.txt`
- `verification/` — portable reviewer checks (193 mathematics + 31 figure-data) and saved evidence; see `verification/README.md`

## Scope

Prerequisites: sets, functions, relations, and proof technique (Volumes 4–5), matrices and complex numbers (Volume 5). No prior abstract algebra or calculus is assumed.

The route: sets/functions/relations and equivalence classes; integers, divisibility, the Euclidean algorithm, primes, modular arithmetic; groups and examples (abelian/non-abelian, Cayley tables); subgroups, cyclic groups, cosets, Lagrange's theorem and its failing converse (\(A_4\) has no subgroup of order \(6\)); homomorphisms, kernels, normal subgroups, quotient groups, first isomorphism theorem; permutations, parity, \(A_n\) (simplicity stated); group actions, orbits, stabilisers, Burnside, Cayley; direct products, finite abelian structure and Sylow's theorems (stated); rings, domains, fields, characteristic, polynomial rings; ideals, quotient rings, maximal/prime ideals; polynomial factorisation and irreducibility over \(\mathbb Q\); field extensions and minimal polynomials; finite fields, discrete logarithms, Hamming codes; applications (RSA, Diffie–Hellman sketched, crystallography, coding, complexity); structure/classification themes; synthesis with labelled bridges to Galois and representation theory.

Deep theorems are stated with hypotheses and labelled as used without proof: Sylow's theorems, simplicity of \(A_n\) (\(n\ge5\)), finite abelian structure, existence/uniqueness of \(\mathbb F_{p^n}\), Gauss's lemma, the crystallographic restriction, and the shape of the classification of finite simple groups.

## Build

Requires Node.js with npm, Google Chrome (used by `playwright-core` for pagination and the browser audit), and Python 3 for checks. The volume carries its own `.venv` (created from `requirements.txt`); build dependencies live in ignored local directories.

```sh
npm ci
npm run build          # writes abstract-algebra.html, abstract-algebra.pdf, complete-manuscript.md
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python qc-mathematics.py          # structural + mathematical checks
.venv/bin/python inspect-pdf.py abstract-algebra.pdf   # links, bookmarks, layout
.venv/bin/python review-layout.py           # review images + diagram audit
.venv/bin/python verification/vol-08-math-checks.py  # reviewer portable suite (193 checks)
node verification/check-figures08.mjs                  # figure-data regression (31 checks)
```

The build fails if question/answer counts are not 400/400, links are broken, IDs duplicate, math overflows, or raw markup leaks through.

## Licensing

Educational content and diagrams: CC BY 4.0. Production and checking code: MIT. See the root licensing guide.

## Authorship

Drafted by **Muse Ember 1.1 Free** (author role) under the delegation brief, as one of the requested free-model subagents. No paid fallback was used. Independent review by a separate Muse Ember worker/pass is complete (acceptable-with-minor-fixes after documented corrections; see `verification/REVIEW.md`); this draft is not approved for public release pending the coordinator's decision.
