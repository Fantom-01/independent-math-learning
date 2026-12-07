# Quality-control record · Volume 7, Calculus

Author: **SubQ Savant 1.4 Free** (delegated author role). Independent review: completed by a separate SubQ Savant 1.4 Free worker/pass (not a different model family, not external peer review). This record describes the author's own checks and the reviewer's separate findings; it is not a release approval.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 (`chapters/01-…` … `16-…`) |
| Word count (chapters, front matter, reference) | ≈ 25,000 |
| Indexed questions | 400 (25 per chapter: 3 readiness, 2 guided, 20 independent in categories A–F) |
| Complete solutions | 400, collected at the end, reciprocal links |
| PDF pages | 130 |
| PDF links | 835 |
| PDF bookmarks | 366 |
| Rendered math expressions | 3,274 (after the reviewer's 10.14 clarification) |
| Original figures + cover art | 30 + cover |
| Manuscript size | ≈ 190 KB Markdown |

## Automated checks

### 1. Build-time browser audit (`npm run build`)

The builder renders the complete book in headless Chrome, runs KaTeX, then inspects the DOM. The build aborts on failure. Final values:

- `questionCount: 400`, `solutionCount: 400`
- `brokenLinks: []`, `duplicateIDs: []`
- `mathOverflow: 0` (no displayed formula wider than its container)
- `rawLatex: false`, `rawBold: false` (no unrendered markup in visible text)
- `figures: 30`

The table of contents is generated with real PDF page numbers only after pagination; every question and answer in the contents map to an existing anchor.

### 2. PDF audit (`inspect-pdf.py calculus.pdf`)

- 130 pages, 400 question destinations, 400 solution destinations
- 835 internal PDF links; 366 bookmarks
- All reciprocal destinations valid: every question links to its solution and every solution back
- No raw markup in extracted text; no text outside the page box

### 3. Diagram audit (`review-layout.py`)

Every page carrying a figure caption is rendered and analysed: non-white ink fraction, content bounding box, margin containment, presence of vector drawing commands, and uniqueness of figure numbers.

- 30 diagram pages, 30 distinct figure numbers, no duplicates
- Ink fraction range 0.048–0.123 (no blank or saturated figure pages)
- All figure content inside the page margins; every figure page contains vector drawings
- 9 contact sheets and 30 full diagram-page PNGs exported to `review/` for human visual review
- Issues found: none

The automated audit confirms geometric sanity (nothing blank, clipped, or off-page). It does not judge aesthetics. A human reviewer should still look at the exported pages.

### 4. Mathematical checks (`qc-mathematics.py`)

661 assertions (after the review hardening pass below; 212 structural and 449 computational). Structural checks verify 16 chapters, exactly 25 labels per chapter, identical ordered question/solution label sets, 400 unique labels, balanced `\(...\)`/`\[...\]` delimiters, matched figure blocks, and all required chapter sections. Computational checks recompute selected final answers with SymPy or exact arithmetic: derivatives and antiderivatives (antiderivatives are verified by differentiating back), limits, one-sided limits, extreme values, optimization answers, Riemann sums, definite integrals, improper integrals, series sums and radii, and Taylor coefficients. Finite numerical approximations are checked against explicit tolerances.

Honest limit: 385 of the 400 labels have at least one automated computational check. The remainder are conceptual, error-analysis, modelling-caveat, or proof-outline questions that are verified structurally (present, paired, in order) and by prose review, not machine-checked. The suite does not verify the prose or every general claim.

## Independent review (separate SubQ worker)

Reviewer: **SubQ Savant 1.4 Free**, separate worker and review pass. Full record: `production-review/findings/vol-07-review.md`.

- **Verdict:** acceptable-with-minor-fixes after correction.
- **Independent mathematics:** 462 checks across 375 labels, all passing (`verification/vol-07-math-checks.py`). The remaining 25 labels are prose/proof/interpretation items and were checked manually; all 400 labels are accounted for.
- **Content findings fixed:** 8.19 printed actual error `2.07e-5`; corrected to `2.08e-5` (true error `2.0831e-5`, bound `2.0833e-5`). 10.14 conflated speed and velocity; clarified that the MVT guarantees instantaneous velocity 60 km/h, hence speed 60 km/h at that instant.
- **QC hardening:** the author's checker had two wrong-object/domain checks and several tautologies. 11.01 checked `-x^2+6x-5` instead of the actual `x^2-6x+5`; 6.18 checked only `x>0` and missed the excluded point `x=1`; 13 checks compared an expression with itself or two identical literals. They are now real recomputations or derivations (for example the Poisson variance from its pmf, the shadow-length chain rule, and the Taylor series from the function), and an AST scan finds zero identical-argument checks. The label count is 385, but it now stands on substantive checks.
- **PDF/layout:** 0 errors and 0 warnings from the reviewer's `audit_pdf.py`: 130 pages, 366 bookmarks, 835 links, 400/400 question and solution destinations, 35/35 contents rows matched.
- **Visual:** 9 contact sheets and all 30 figure pages inspected at full size; no misleading diagram mathematics found.

## Manual and review findings

Issues found and fixed during production:

- Display-math blocks needed blank lines around them to survive Markdown parsing; normalized across chapters, front matter, and reference.
- The raw-LaTeX audit initially counted KaTeX's hidden MathML `annotation` text. The audit now strips hidden MathML before scanning visible text; the rendered book had no visible raw LaTeX.
- Chapter 1, solution 1.13 had a malformed `\boxed{}`; Chapter 8, solution 8.19 had misleading wording; Chapter 11, solutions G2 and 11.13 contained a garbled intermediate derivative line. All corrected.
- Chapter 13's Riemann-sum cross-check had an erroneous intermediate factor; rewritten to show the correct `8/3` limit.
- Script-side QC errors were also corrected (SymPy API usage, float comparisons, one wrong expected constant in 15.19: the exact trapezoid value is `0.7429840978`, not the rounded pencil value first entered). These were errors in the checker, not in the book.

## Reproducibility and environment

- Node v24.18.0; Chrome at `/Applications/Google Chrome.app` for `playwright-core`; KaTeX 0.16.x, markdown-it 14.x.
- Python 3.14 virtual environment with SymPy 1.14.0 and PyMuPDF 1.26.x (`requirements.txt`).
- `.venv/`, `node_modules/`, `calculus.html`, `review/`, and the JSON audit files are ignored by `.gitignore`.

## Known limitations

- A compact first course, not a complete real-analysis treatment. Several theorems are used with stated hypotheses rather than fully proved, and this is labelled in the text.
- Solutions are complete but terse relative to the worked examples in chapters.
- Human visual review of the exported contact sheets and diagram pages is still advisable; automated geometry checks are not aesthetic judgment.
- The book has had a separate-worker SubQ review, not an external peer review. It has not been approved for public release by the coordinator.
