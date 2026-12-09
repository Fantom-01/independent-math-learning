# Quality-control record · Volume 9, Numerical Methods and Optimisation

Author: **Muse Ember 1.1 Free** (delegated author role). Independent review: completed by a separate Muse Ember worker/pass (not external peer review) — see "Independent review" below. This record describes the author's own checks plus that review's hardening; it is not a release approval.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 (`chapters/01-…` … `16-…`) |
| Word count (chapters, front matter, reference, incl. solutions) | ≈ 25,300 |
| Indexed questions | 400 (25 per chapter: 3 readiness, 2 guided, 20 independent in categories A–F) |
| Complete solutions | 400, collected at the end, reciprocal links |
| PDF pages | 111 |
| PDF links | 835 |
| PDF bookmarks | 313 |
| Rendered math expressions | 2,721 (post-review rebuild) |
| Original figures + cover art | 32 + cover |
| Manuscript size | ≈ 199 KB Markdown |

## Automated checks

### 1. Build-time browser audit (`npm run build`)

Headless Chrome renders the book, runs KaTeX, inspects the DOM; the build aborts on failure. Final values:

- `questionCount: 400`, `solutionCount: 400`
- `brokenLinks: []`, `duplicateIDs: []`
- `mathOverflow: 0`
- `rawLatex: false`, `rawBold: false`
- `figures: 32`

Contents page numbers are generated with real PDF page numbers after pagination stabilises (3-pass protocol inherited from Volume 7).

### 2. PDF audit (`inspect-pdf.py numerical-methods.pdf`)

- 111 pages, 400 question destinations, 400 solution destinations
- 835 internal PDF links; 313 bookmarks
- All reciprocal destinations valid (question ↔ solution)
- No raw markup; no text outside the page box

### 3. Diagram audit (`review-layout.py`)

Every figure page rendered and analysed (ink fraction, bounding box, margins, vector content, unique figure numbers):

- 28 diagram pages, 32 distinct figure numbers, no duplicates (four pages carry two figures)
- Ink fraction range 0.060–0.224
- All figure content inside page margins; vector drawings present
- 7 contact sheets and 28 diagram pages exported to `review/`; issues: none

Figures visually inspected by the author (cover, contents, Chapters 1–2 pages, Figures 1.1, 5.2 Runge, 7.1–7.2, 9.2 Monte Carlo, 10.1 pivoting, 14.1–14.2). Two cosmetic defects were fixed after inspection (pivot-figure label overlap; finite-difference label placement). Automated geometry checks are not aesthetic judgment; a human reviewer should still inspect `review/`.

### 4. Mathematical checks (`qc-mathematics.py`)

375 assertions (211 structural, 164 computational), `failures: []`. Structural: 16 chapters, 25 labels each, identical ordered question/solution sets, 400 unique labels, balanced math delimiters, matched figure blocks, required sections. Computational: the suite *re-implements the book's methods* (bisection, Newton, secant, false position, Lagrange/divided differences, trapezoid/midpoint/Simpson, 2- and 3-point Gauss, central/Richardson differences, exact-Fraction elimination, conditioning via exact inverses, Jacobi/Gauss–Seidel, exact least squares, power/Rayleigh, gradient descent, KKT penalty/LP vertices) and recomputes printed answers; convergence orders are measured empirically (trapezoid 2, Simpson 4, central difference 2, forward 1, Newton quadratic, secant superlinear, \(\sqrt{x}\) trapezoid \(\approx1.5\) under singularity). Required failure exhibits are verified numerically: Newton on \(e^x=2\) from \(-10\) jumps to \(\approx44042\); Newton on \(x^3-2x+2\) cycles \(0\leftrightarrow1\); multiple-root Newton halves errors; naive \(\sqrt{1+x}-1\) collapses at \(h=10^{-16}\).

Honest limit: 95 of the 400 labels have at least one direct computational assertion. The remaining labels are conceptual, error-analysis, modelling, or proof-sketch items verified structurally (present, paired, in order) and by prose review. The suite does not verify prose.

Review hardening (2026-12-09): the independent reviewer found 7 of the 95 counted labels rested on tautological checks (identical literals, `2.0==2.0`, `1e6==1e6`, `check("12.01", True)`) plus a dead-branch check and an unused placeholder line. Those checks are now real derivations/recomputations, so all 95 counted labels are substantive. Assertion count (375) is not solution coverage (95/400).

### 5. Independent portable suite (`verification/vol-09-math-checks.py`)

Originally 85 standard-library checks written during production. That suite caught two genuine book errors — solution 5.G2 printed \(p(x)=x^2+1\) for data whose interpolant is \(x^2+2\), and solution 4.13 printed a second Newton iterate \(\approx1.2599\) instead of \(\approx1.2609\) — both corrected in the text and now asserted in both suites. It also caught an imprecise identity statement in §8.2 (\(S=(2M+T)/3\) needs panelwise \(M,T\) definitions), now corrected in text, exercise 8.05, and the reference.

**Review supersession (2026-12-09):** the reviewer's read of that suite found ≥5 tautological/weak/wrong-object checks (an always-true `>=0` check, a multiply-back identity, literal arithmetic, a trivial KKT check, and a bisection run labelled false-position). `verification/` now holds the reviewer's portable suite instead: `vol-09-math-checks.py` (262 checks over 129 labels, printed excerpts executed, empirical orders), `check-figures09.mjs` (43 figure-data checks), local `mathkit.py`/`numerkit.py`, and fresh `evidence/`. The stale author evidence JSON was removed. See `verification/REVIEW.md`.

## Independent review (separate Muse Ember worker)

- **Verdict:** acceptable-with-minor-fixes after correction. Full record: `verification/REVIEW.md` (portable) and `production-review/findings/vol-09-review.md`.
- **Independent mathematics:** 262 checks / 129 labels, all passing post-correction (255/262 pre-correction; 7 failures were genuine defects, all fixed). Remaining 271 labels manually read/verified. Figure regression 43/43. Printed code excerpts extracted and executed.
- **Content corrections (reviewer):** 15.12 optimum (5,5)/25 → (50,50)/2500; Ch.2 bisection sign-change guard (printed code failed its own printed test); §10.4 residual ≈10⁻⁸ → exact (0,10⁻¹²); 3.12 f(2) 2.39→3.39; 1.12 uncertainty →2×10⁻⁵°; §10.3 LU pivots → 2, 5/2, 7/5; 3.20 solution rewritten; drafting artifacts in 5.20/7.14/15.13 cleaned; nine figures redrawn from computed values (1.2, 6.2, 8.1, 11.1, 11.2, 12.2, 13.2, 14.1, 15.1).
- **PDF/layout:** reviewer `audit_pdf.py` 0 errors/0 warnings (111 pp, 313 bookmarks, 835 links, 35/35 contents); all 28 diagram pages inspected at full size pre-fix, affected pages re-inspected post-fix. Final PDF SHA-256 `5b2d0fd0dbb86c722386f0b382de71a2e495742971d05cf93df550421411b918`.

## Manual findings fixed during production

- Simpson-panel identity clarified (panelwise midpoint + single-panel trapezoid).
- Two numeric slips above (5.G2, 4.13) caught by the independent suite.
- Markdown table cell containing `|` inside math (\(|\lambda_2/\lambda_1|\)) broke the build's inline-math parser; reworded.
- Several solution drafts cleaned (stray placeholder bullet in Ch. 5, duplicated 8.20 entry, garbled 2.17/3.17/10.01/13.01 workings).
- Chapter 3 exercise 3.13 is a deliberate trap checked by signs (no root exists); solution states this explicitly.
- Chapter 7 exercise 7.14 premise ("exact") is false; solution corrects it (\(\sin h/h\), error \(h^2/6\)).

## Incident disclosure

During setup, a mis-scoped relative-path shell command briefly deleted the tracked contents of `foundational-volumes/` (Volumes 1–7). All tracked files were restored unchanged from git immediately (`git checkout HEAD -- foundational-volumes`); no tracked content was lost or altered (verified: `git status` shows no modifications to earlier volumes at handoff). Ignored local build artifacts in other volumes (their `.venv`/`node_modules`/generated HTML, e.g. Volume 7's) were removed by the same command and are rebuildable via each volume's documented `npm ci` / venv steps; the coordinator should note that other volumes may need artifact rebuilds before their next local build. No commits or pushes were made by this author.

Reviewer verification (2026-12-09): `git status --porcelain` for Volumes 1–7 is empty (no tracked modifications; only untracked vol-08/vol-09 appear), and `.venv`/`node_modules` are absent in all of vols 1–7, consistent with this disclosure. Tracked content intact; other volumes need artifact rebuilds before their next local builds.

## Reproducibility and environment

- Node v24.18.0; Chrome via `playwright-core`; KaTeX 0.16.x, markdown-it 14.x (exact versions in `package-lock.json`).
- Python 3.14 venv created locally in this volume (`.venv`, ignored) with SymPy 1.14.0 and PyMuPDF 1.26+ (`requirements.txt`); the independent `verification/` suite needs only the standard library.
- `.venv/`, `node_modules/`, `numerical-methods.html`, `review/`, and JSON audit files are ignored by `.gitignore`.

## Known limitations

- A first course: CG convergence rates, KKT sufficiency, spline order, QR-algorithm behaviour, BFGS properties, LP vertex theorem, and backward stability are labelled as used without proof.
- Computational coverage: author suite 95/400 labels directly (all substantive after review hardening); reviewer portable suite 262 checks over 129 labels plus 43 figure-data checks; the remaining labels rest on manual prose review. Neither suite proves prose or general theorems.
- Solutions are complete but terse relative to chapter worked examples.
- Author visual review covered selected pages and all diagram-page audits; the independent reviewer has since inspected every diagram page at full size (see Independent review above).
- The review was a separate-worker Muse Ember pass, not external peer review. Release approval is pending the coordinator.
