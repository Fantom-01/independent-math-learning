# Quality-control record · Volume 10, Multivariable Calculus and Differential Equations

Author: **Muse Ember 1.1 Free** (delegated author role, Worker A). Independent cross-check by Worker B (separate worker/pass, same model; not external peer review) is complete with documented corrections applied — see §6 below and `production-review/findings/vol-10-review.md`. This record is not a release approval; coordinator verification is still pending.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 (`chapters/01-…` … `16-…`) |
| Word count (complete manuscript) | ≈ 23,600 (23,637 by whitespace split, after cross-check corrections) |
| Indexed questions | 400 (25 per chapter: 3 readiness, 2 guided, 20 independent in categories A–F) |
| Complete solutions | 400, collected at the end, reciprocal links |
| PDF pages | 111 |
| PDF links | 835 |
| PDF bookmarks | 307 |
| Rendered math expressions | 3,669 (after corrections; author draft 3,645) |
| Original figures + cover art | 32 + cover |
| Manuscript size | ≈ 201 KB Markdown |

Typography note: body text is set at 11pt/1.62 (adapted from the Volume 7/9 template's 10.5pt/1.55) for readability; this moved the book from 105 to 111 pages without adding or removing content. Word count is unchanged by typography.

## Automated checks

### 1. Build-time browser audit (`npm run build`)

Headless Chrome renders the book, runs KaTeX, inspects the DOM; the build aborts on failure. Final values: `questionCount: 400`, `solutionCount: 400`, `figures: 32`, `brokenLinks: []`, `duplicateIDs: []`, `mathOverflow: 0`, `rawLatex: false`, `rawBold: false`. Contents page numbers are generated with real PDF page numbers after pagination stabilises (3-pass protocol inherited from Volume 7).

### 2. PDF audit (`inspect-pdf.py multivariable.pdf`)

111 pages, 400 question + 400 solution destinations, 835 internal links, 307 bookmarks, all reciprocal destinations valid, no raw markup, no text outside the page box.

### 3. Diagram audit (`review-layout.py`)

22 diagram pages, 32 distinct figure numbers, no duplicates, ink fraction 0.062–0.119 (after cross-check redraws), all figure content inside margins, vector drawings present, 7 contact sheets exported; issues: none. Author visually inspected the cover and diagram pages for Chapters 1, 4, 8, and 16 (including the Euler-stability figure, whose unstable iterates were corrected to their true times after inspection — see `verification/REVIEW.md`). Cross-checker subsequently inspected **all 22 diagram pages full-size** (§6).

### 4. Mathematical checks (`qc-mathematics.py`)

363 assertions (211 structural, 152 computational), `failures: []`. Computational checks re-implement the book's work: vector algebra (exact), arc-length quadrature, path-limit values, partials (finite differences + closed forms), Hessian data, iterated integrals (nested Simpson), polar/spherical values, parametrised line integrals, potential gradients, divergence/curl (symbolic-pattern exact arithmetic), ODE solutions by substitution residuals, characteristic roots, Euler/RK4 recomputation including the stability polynomial \(R(-10)=291\). Honest limit: 137 of 400 labels have at least one direct computational assertion; the remainder are conceptual/proof/modelling items verified structurally and by manual reading. The suite does not verify prose.

### 5. Author-stage portable suite (`verification/`)

65 SymPy-based checks deriving expected values from question statements (symbolic partials/integrals, substitution residuals, eigenvalues, RK4), plus 105 figure-rendering checks — all passing, evidence in `verification/evidence/`. This suite caught no book errors beyond those the QC suite caught (RK4 \(R(-10)\)); its value is independence of derivation, not coverage. See `verification/REVIEW.md` for the correction log, including the Chapter 11 directory incident (single named file moved, nothing else touched).

## Manual findings fixed during production

- Missing readiness sections (Chapters 4, 9) inserted to match prepared solutions.
- Display-math blank-line formatting fixed globally (one literal `\frac` leak), then the one overwide reference display split.
- Solution 16.10: \(R(-10)\) corrected \(2925\to291\) (book and QC).
- Euler-stability figure: unstable iterates redrawn at true times \(t=0,2.5,5\).
- Figure 1.1 projection redrawn non-degenerate; caption recomputed.
- Multiple drafting artefacts in questions/solutions (5.14 premise, 7.17/7.20 limit order, 15.20 system, 11.18 div-curl) rewritten and re-verified.

## Reproducibility and environment

- Node v24.18.0; Chrome via `playwright-core`; KaTeX 0.16.x, markdown-it 14.x (exact versions in `package-lock.json`).
- Python venv (`.venv`, ignored locally, currently a symlink to the shared build venv in this workspace) with SymPy and PyMuPDF (`requirements.txt`); recreate with `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt` for a clean checkout.
- `.venv/`, `node_modules/`, `multivariable.html`, `review/`, and JSON audit files are ignored by `.gitignore`.

### 6. Independent cross-check (Worker B, separate pass)

Reviewer recomputed answers from the question statements (92 assertions, 85 distinct labels of which 77 were not in the author QC set; portable copy `verification/crosscheck-vol-10-math-checks.py`, evidence `verification/evidence/crosscheck-vol-10-mathematics.json`; reviewer copy `production-review/audits/vol-10-math-checks.py`), inspected all 22 diagram pages full-size, and re-ran the author suites after corrections. Union coverage (a label counts if any author-QC or cross-check check name begins with it): **214/400 labels** with at least one direct computational assertion; the remaining 186 are conceptual/proof/modelling items read by both workers. Corrections applied and logged in `production-review/findings/vol-10-review.md`: solutions 2.20, 4.15, 13.17, 14.20, 15.11; question 1.12 wording; readiness 9.R2–9.R3; draft-artefact cleanups (Chs. 1, 3, 6, 13–15); diagram redraws Figs. 2.1, 7.2, 8.1, 8.2, 9.2, 11.1, 12.1, 13.2, 15.1. PDF rebuilt (111 pages, 835 links, 307 bookmarks; independent PDF audit 0 errors).

## Known limitations

- Labelled without proof (hypotheses stated): continuous-partials differentiability, Clairaut, arc-length invariance, Fubini/change of variables, Hessian test, Lagrange condition, implicit-function existence, Green/Stokes/divergence theorems, Picard existence–uniqueness, linear solution-space dimension, trace–determinant classification, Hartman–Grobman, Euler/RK4 orders and stability ranges.
- Computational coverage: author QC 137/400 labels, verification suite 65 checks, cross-check suite 92 checks; union 214/400 (see §6 for the counting method). Remaining labels rest on manual reading by both workers; no suite proves prose or general theorems. Finite computations (direction fields, RK4 runs) are labelled as evidence, never proof.
- Solutions are complete but terse relative to chapter worked examples.
- Visual review: author selected pages + automated audit; cross-checker all 22 diagram pages full-size before and after corrections. A few schematic figures (Ch. 10.2 hole field, Ch. 11.2 ball, Ch. 12.1 now upper dome only) remain schematic by design with captions carrying the precise claims.
- ≈23,600 words / 111 pages is at the lower end of the target range; solutions are intentionally concise. Length follows substance; no padding was added.
- Same-model, separate-worker review (Worker A author, Worker B cross-check), not external peer review. Release approval is pending the coordinator.
