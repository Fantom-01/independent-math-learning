# Production status · Volume 10, Multivariable Calculus and Differential Equations

**State:** author draft complete (Worker A); author-stage verification passed; **independent cross-check by Worker B complete with documented corrections applied** (see §Cross-check below and `production-review/findings/vol-10-review.md`); **not yet approved for release** — coordinator verification still pending. This is a same-model, separate-worker review, not external peer review.

## Model and role record

- Author: **Muse Ember 1.1 Free** (delegated author role, Worker A, per `DELEGATION-BRIEF.md`).
- No paid fallback was used; no additional agents were spawned by this author.
- No commits or pushes were made. Volumes 1–9, root README, and roadmap were not modified. (One incident: a Chapter 11 file was briefly created in Worker B's `vol-11-…` directory and immediately moved — single named file only — into this volume; Worker B's own files were unaffected. See `verification/REVIEW.md`.)

## Deliverables (all in this directory)

| Path | Contents |
|---|---|
| `multivariable.pdf` | 111-page book: cover, front matter, 16 chapters, 400 solutions, quick reference |
| `multivariable.html` | Rendered HTML used for PDF generation |
| `complete-manuscript.md` | Combined Markdown manuscript (≈23,600 words after cross-check corrections) |
| `chapters/01-geometry-of-rn.md` … `16-numerical-and-modelling.md` | 16 chapters |
| `front-matter.md` | How to use, prerequisites, conventions, scope |
| `reference.md` | Quick reference, glossary, symbols, proof-status labels |
| `figures.mjs` | Original SVG generator: 32 figures plus cover art |
| `build-book.mjs`, `book.css`, `package.json`, `package-lock.json` | Build framework adapted from Volumes 7/9 (body type 11pt/1.62) |
| `inspect-pdf.py`, `review-layout.py`, `qc-mathematics.py` | PDF/layout audit, review exports, mathematics checks |
| `verification/` | Portable author-stage suite (65 math + 105 figure checks) plus cross-check suite (`crosscheck-vol-10-math-checks.py` 92 checks, `crosscheck-figures10.mjs` 14 checks) with saved evidence |
| `requirements.txt`, `.gitignore` | Python deps; ignored local artifacts |
| `QUALITY-CONTROL.md` | Full QC record, limitations, correction log |

## Verified counts (final run)

- 16 chapters; ≈23,600 words (complete manuscript, 23,637 by whitespace split after corrections); 111 PDF pages.
- 400 indexed questions and 400 complete solutions (25 per chapter: 3 readiness, 2 guided, 20 independent across six categories A–F).
- 32 original figures with unique numbers, plus cover art.
- 3,669 rendered math expressions (build audit, after corrections).

## Checks (final run, all passing)

1. `npm run build` — DOM audit: 400/400, 32 figures, no broken links, duplicate IDs, math overflow, or raw markup (3,669 math expressions after corrections).
2. `.venv/bin/python inspect-pdf.py multivariable.pdf` — 111 pages, 835 links, 307 bookmarks, reciprocal destinations valid, no text outside pages. Reviewer `audit_pdf.py` independently: 0 errors/warnings, 35 contents entries matched.
3. `.venv/bin/python qc-mathematics.py` — 363 assertions (211 structural, 152 computational), 137/400 labels computationally checked by the author suite, `failures: []`.
4. `.venv/bin/python review-layout.py` — 22 diagram pages, 32 distinct figure numbers, ink 0.062–0.119, no issues.
5. `.venv/bin/python verification/vol-10-math-checks.py` — 65/65 passing.
6. `node verification/check-figures10.mjs` — 105/105 passing.
7. Cross-check (Worker B): `.venv/bin/python verification/crosscheck-vol-10-math-checks.py` — 92/92 passing; `node verification/crosscheck-figures10.mjs` — 14/14 passing. Union of author-QC and cross-check labels with a direct computational assertion: **214/400** (method in QUALITY-CONTROL.md). All 22 diagram pages inspected full-size by the cross-checker before and after corrections.

## Decisions

- Chapter sequence follows the delegation scope: \(\mathbb{R}^n\) geometry → curves/surfaces → limits → partials/differentiability → gradient/chain rule → optimisation/Lagrange → double integrals → triple/coordinate change → vector fields → conservative/Green → divergence/curl/divergence theorem → Stokes → first-order ODEs → second-order linear → systems/phase portraits → numerics/modelling.
- Exercise categories A–F fixed per chapter (Fluency, Understanding, Checks and counterexamples, Applications, Transfer and review, Optional challenge).
- Proof-status labels throughout: proved/sketched vs stated-with-hypotheses (see reference). Finite computations labelled as evidence only.
- A first course: PDE theory, measure-theoretic integration, and stiff implicit integrators are named only.

## Limitations

- Direct computational coverage: author QC 137/400 labels; cross-check adds 77 previously unchecked labels, union **214/400** with at least one direct computational assertion (remaining 186 rest on manual reading by author + cross-checker; no suite proves prose or general theorems).
- ≈23,600 words / 111 pages is at the lower end of the target range; solutions are concise by design.
- Visual review: author inspected selected diagram pages; cross-checker inspected **all 22 diagram pages full-size** before corrections and re-inspected every affected page after (Ch. 2 helix, Ch. 7 iterated volume, Ch. 8 polar/spherical cells, Ch. 9 work path, Ch. 11 flux, Ch. 12 hemisphere, Ch. 13 logistic field, Ch. 15 phase portraits).

## Cross-check by Worker B (complete)

Independent cross-check (separate worker/pass, same model Muse Ember 1.1 Free; not external peer review) recorded in `production-review/findings/vol-10-review.md`. Verdict there: **acceptable-with-minor-fixes — fixes applied**. Substantive corrections (author text otherwise recognisable, every change logged in the findings file): solution 2.20 point/tangent error, solution 4.15 expansion coefficient, solution 14.20 beats derivation (cos forcing), truncated solution 13.17 completed, 15.11 radial derivative, readiness 9.R2–9.R3 replaced with chapter prerequisites, plus diagram redraws (helix labels, iterated-volume bars, polar annular cells, spherical patch, logistic curves for \(y_0=-0.5,0.5,2\), node trajectories \(y=Cx^2\)) and caption fixes. PDF rebuilt and all suites re-run passing (see Checks). Outstanding for coordinator: release approval; chapter-level gaps listed in the findings file (no broad rewrite requested).
