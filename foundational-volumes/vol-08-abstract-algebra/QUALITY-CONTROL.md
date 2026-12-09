# Quality-control record · Volume 8, Abstract Algebra

Author: **Muse Ember 1.1 Free** (delegated author role, free-model subagent per the delegation brief). Independent review: completed by a separate Muse Ember worker/pass (not external peer review) — see "Independent review" below. This record describes the author's own checks plus that review's hardening; it is not a release approval.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 (`chapters/01-…` … `16-…`) |
| Word count (chapters, front matter, reference) | ≈ 26,700 (complete manuscript 27,108 words incl. solutions headings) |
| Indexed questions | 400 (25 per chapter: 3 readiness, 2 guided, 20 independent in categories A–F) |
| Complete solutions | 400, collected at the end, reciprocal links |
| PDF pages | 110 |
| PDF links | 835 |
| PDF bookmarks | 364 |
| Rendered math expressions | 4,319 (post-review rebuild) |
| Original figures + cover art | 23 + cover |
| Manuscript size | ≈ 213 KB Markdown |

## Automated checks

### 1. Build-time browser audit (`npm run build`)

Headless Chrome renders the book, runs KaTeX, inspects the DOM; the build aborts on failure. Final values:

- `questionCount: 400`, `solutionCount: 400`
- `brokenLinks: []`, `duplicateIDs: []`
- `mathOverflow: 0`
- `rawLatex: false`, `rawBold: false`
- `figures: 23`

Contents page numbers come from real PDF destinations after pagination stabilises (3-pass build in `build-book.mjs`).

### 2. PDF audit (`inspect-pdf.py abstract-algebra.pdf`)

- 110 pages, 400 question destinations, 400 solution destinations
- 835 internal PDF links; 364 bookmarks
- All reciprocal destinations valid (every question links to its solution and back)
- No raw markup (`\frac`, `**`, `:::figure`, replacement chars); no text outside the page box

### 3. Diagram audit (`review-layout.py`)

Every page carrying a figure caption is rendered and analysed for ink fraction, content bounding box, margin containment, vector drawings, and uniqueness of figure numbers.

- 22 diagram pages, 23 distinct figure numbers, no duplicates
- Ink fraction range 0.072–0.140
- All figure content inside page margins; vector drawings present on every figure page
- 7 contact sheets and 22 full diagram-page PNGs exported to `review/` (ignored locally)

Author visual review: contact sheet 1 and full-size diagram pages for Figures 1.1, 3.1, 4.1, 4.2, 8.1, 11.1, 12.1, 13.2, 14.1, 14.2, 15.1, 16.1 were inspected. Issues found and fixed before the final build: overlapping labels in the function-mapping figure (1.1), subgroup-lattice labels touching nodes (4.1), overlapping note text in the factor-tree (11.1), tight notes in the extension-tower (12.1) and crystallography (14.2) figures; a misleading worked-example heading in Chapter 11 ("reducible, a caution" → "a caution about the mod-\(p\) test"); and the cover volume number (7 → 8, caught on the contact sheet). Remaining diagram pages were reviewed at contact-sheet size only. **Review update:** the independent reviewer has since inspected all 22 diagram pages full-size and corrected nine figures (see Independent review below). Automated geometry checks confirm nothing is blank/clipped/off-page; they do not judge aesthetics.

### 4. Mathematical checks (`qc-mathematics.py`)

372 assertions at handoff (211 structural, 161 computational), `failures: []`; 376 after review hardening (below). Structural: 16 chapters, exactly 25 labels per chapter, identical ordered question/solution label sets, 400 unique labels, balanced `\(...\)`/`\[...\]` delimiters, matched figure blocks, all required section/category headings.

Computational checks are exact and independent of the prose arithmetic: brute-force group-axiom verification for \(\mathbb Z_n\) (\(n=2,\ldots,12\)), unit groups, and non-group falsification for \((\mathbb Z_6,\cdot)\); element orders and subgroup enumeration in \(\mathbb Z_{12}\); a full subset enumeration proving \(A_4\) has **no subgroup of order \(6\)** (the Lagrange-converse counterexample); left/right coset difference in \(S_3\); homomorphism verifications (reduction mod 6 on a range, parity kernel, determinant instance); permutation compositions, orders, signs, and \(S_4\) conjugacy-class sizes; Burnside necklace counts; direct-product lcm orders; polynomial division over \(\mathbb Q\) (with `Fraction`s), factorisations, Eisenstein predicates, mod-2 irreducibility witnesses; \(\mathbb Q(\sqrt2)\) exact pair arithmetic and inverses; \(\mathbb F_4/\mathbb F_8\) multiplication/power tables via bit-polynomials (including \(\theta^7=1\) and primitivity), discrete logarithms, the Hamming(7,4) syndrome example end-to-end; small RSA encrypt/decrypt cycles and both Diffie–Hellman examples; classification invariants (elements of order 2 in \(\mathbb Z_4\) vs \(\mathbb Z_2\times\mathbb Z_2\), orders in \(S_3\), \(\mathbb Z_8^{\times}\) exponent).

Honest limit: by the script's strict label-name count, 113 of the 400 labels carry a label-bound automated check; additional named-instance checks (whole-class group axioms, the \(A_4\) enumeration, class-size tables) are not bound to a single label. The remaining labels are conceptual, error-analysis, proof-sketch, or stated-theorem items (Sylow applications, simplicity and classification statements, bridge material) verified structurally (present, paired, in order) and by prose review. **The suite does not verify the prose or prove any general theorem**: e.g. it verifies that \(A_4\) has no order-6 subgroup by enumeration (a finite fact), and verifies the *instances* \(\mathbb F_4,\mathbb F_8\) — existence/uniqueness of \(\mathbb F_{p^n}\) in general remains stated-not-proved, exactly as labelled in the book.

During development the checker itself caught errors in its own first drafts (a wrong permutation tuple, a flawed polynomial-division routine that looped, unsorted conjugacy types) and one genuine book typo (an unclosed `\(` in Chapter 2, caught by the delimiter balance check). All were corrected on both sides where needed and re-run clean.

Review hardening (2026-12-09): the independent reviewer found six tautology/weak checks counted toward the 113 labels (9.12 identical literal behind a dead branch; 2.15 vacuous `(p*1)%p==0`; 7.13 literal `1+3+4+4`; 8.13 hand-listed types; 12.19 `5*5-24==1`; 12.04 literal `2*2`). They are now real derivations/brute-force computations (Euclid-lemma instances, computed A₄ classes, computed order-8 profiles, genuine (x+1)² mod x⁵, minpoly expansion, rational-root candidate exhaustion), so all 113 counted labels are substantive. Assertion count (376) is not solution coverage (113/400 by strict name count, plus whole-class checks).

### 5. Portable verification (`verification/`)

Originally `verification/vol-08-math-checks.py` (stdlib only, 39 checks) re-derived headline results with independent code paths (coefficient-list \(\mathbb F_2[x]\) arithmetic instead of bit-polynomials, `Fraction` polynomial multiplication, list-based Hamming syndromes); its core was sound and it caught no errors at review.

**Review supersession (2026-12-09):** `verification/` now holds the reviewer's portable suite: `vol-08-math-checks.py` (193 checks over 118 labels, brute-force via local `mathkit.py`/`algebrakit.py` copies, SymPy for polynomials), `check-figures08.mjs` (31 figure-data checks), fresh `evidence/`. See `verification/REVIEW.md`.

## Independent review (separate Muse Ember worker)

- **Verdict:** acceptable-with-minor-fixes after correction. Full record: `verification/REVIEW.md` and `production-review/findings/vol-08-review.md`.
- **Independent mathematics:** 193 checks / 118 labels (186/193 pre-correction; failures were genuine defects, all fixed), whole-class brute force, Burnside by full enumeration, F₈ field axioms, RSA/DH round-trips. Remaining labels manually read/verified; stated-theorem labelling audited throughout — no unlabelled deep theorem found.
- **Content corrections (reviewer):** 6.G2 (132)→(13) with correct tracking; Ch.11/13 titles to unicode (contents/bookmarks showed raw `\(mathbb…\)`); Figs 5.1 (false isomorphism statement), 1.2 (three→four classes), 6.1 (single ring→two rings), 4.1 (missing lattice edges), 4.2 (pseudo-coset box), 13.2 (two non-codeword labels), 11.1/8.1/3.2 figure fidelity; garbled texts in §2.4, §4.4, 2.13, 11.16/17/20, §12.6, 12.19 (circular → degree argument), 15.08/15.15/15.19, §15.3, 10.14, 9.14.
- **PDF/layout:** reviewer `audit_pdf.py` 0/0 (110 pp, 364 bookmarks, 835 links, 35/35 contents numbers); all 22 diagram pages inspected full-size, affected pages re-inspected. Final PDF SHA-256 `48803de810c30639858bd5b6904964c553ccaeb6e88494156569cfbff60ffb6d`.

## Manual findings fixed during production

- Display-math blocks needed blank lines around them to render (Chapter 7 orbit–stabiliser formula initially leaked raw LaTeX; caught by the browser audit's `rawLatex` check, normalised across all chapters/front matter/reference, rebuilt clean).
- Duplicate figure id `structure-map` (Chapters 10 and 16) — renamed Chapter 16's to `structure-ladder`.
- Cover showed "Volume 7" (template carry-over) — corrected to Volume 8 and re-verified on the contact sheet.
- Chapter 6 solution 6.R3 was a stream-of-consciousness recomputation — rewritten to a clean tracking table; Exercise 6.18 reworded (it asked for an element of order 6 in \(S_4\), which does not exist; now asks to determine existence).
- Chapter 8's finite-abelian example initially miscounted abelian groups of order 12 — corrected to exactly two types (\(\mathbb Z_{12}\), \(\mathbb Z_2\times\mathbb Z_6\)) with the prime-power parts shown.
- Chapter 11's \(x^4+1\) worked example was rewritten to a clean statement of the one-directional mod-\(p\) test; Chapter 15.19's premise corrected (maximal ideals of \(\mathbb Q[x]\) correspond to irreducibles, with \((x-a)\) the degree-1 case); Chapter 2.10 and 9.14 solution wording cleaned up.

## Reproducibility and environment

- Node v24.18.0; Chrome at `/Applications/Google Chrome.app` via `playwright-core`; KaTeX 0.16.x, markdown-it 14.x (`npm ci` from the committed `package-lock.json`).
- Volume-local Python venv (`.venv/`, ignored) created from `requirements.txt`: PyMuPDF 1.28.x, SymPy 1.14.0. The mathematical checker itself needs only the standard library plus the venv interpreter conventions of Volume 7 (`qc-mathematics.py` imports `sympy` in the template lineage; this volume's checker is stdlib-only and also runs under stock `python3`).
- `.venv/`, `node_modules/`, `abstract-algebra.html`, `review/`, and the JSON audit files are ignored by `.gitignore`; audit copies for reviewers live in `verification/evidence/`.

## Known limitations

- A first course, not a graduate text: Sylow's theorems, simplicity of \(A_n\) (\(n\ge5\)), finite abelian structure, \(\mathbb F_{p^n}\) existence/uniqueness/cyclicity of \(\mathbb F_q^{\times}\), Gauss's lemma, the crystallographic restriction, and the shape of the finite-simple classification are stated with hypotheses and used, not proved — labelled as such at every use.
- Solutions are complete but terser than the worked examples; long proofs (tower law, Burnside, first isomorphism theorem) are sketched with the key bijection/counting step given.
- Automated figure checks confirm geometry/data, not aesthetics; the independent reviewer inspected all 22 diagram pages full-size (author had inspected 12).
- **Authorship:** Muse Ember 1.1 Free (author). Separate-worker independent review complete (see above) — not external peer review. Not approved for public release pending the coordinator.
