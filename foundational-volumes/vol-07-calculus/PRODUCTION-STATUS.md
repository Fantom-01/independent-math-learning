# Production status · Volume 7, Calculus

**State:** author draft complete; independent separate-worker review completed with two documented minor content corrections applied. **Ready for the coordinator's release decision, not yet approved for release.**

## Model and role record

- Author: **SubQ Savant 1.4 Free** (delegated author role).
- Earlier attempts on free DeepSeek and MiMo models were blocked by provider free-usage limits and produced no completed draft. No paid fallback was used.
- Independent review was a separate SubQ Savant 1.4 Free worker and review pass. "Independent" here means a separate reviewer, not a different model family and not external peer review. Full record: `production-review/findings/vol-07-review.md`.

## Deliverables (all in this directory)

| Path | Contents |
|---|---|
| `calculus.pdf` | 130-page book: cover, front matter, 16 chapters, 400 solutions, quick reference |
| `calculus.html` | Rendered HTML used for PDF generation |
| `complete-manuscript.md` | Combined Markdown manuscript |
| `chapters/01-functions-and-change.md` … `16-sequences-series-taylor.md` | 16 chapters |
| `front-matter.md` | How to use, prerequisites, conventions, scope |
| `reference.md` | Quick reference, glossary, symbols, proof-status labels |
| `figures.mjs` | Original SVG generator: 30 figures plus cover art |
| `build-book.mjs`, `book.css`, `package.json`, `package-lock.json` | Build framework (adapted from Volume 5's production approach) |
| `inspect-pdf.py`, `review-layout.py`, `qc-mathematics.py` | PDF/layout audit, review exports, mathematics checks |
| `requirements.txt`, `.gitignore` | Python deps; ignored local artifacts |
| `QUALITY-CONTROL.md` | Full QC record and limitations |

## Verified counts

- 16 chapters; ≈25,000 words of chapter/front/reference prose; 130 PDF pages.
- 400 indexed questions and 400 complete solutions (25 per chapter: 3 readiness, 2 guided, 20 independent across six categories).
- 30 original figures with unique numbers, plus cover art.
- 3,274 rendered math expressions (after the reviewer's 10.14 clarification).

## Checks (final run, all passing)

1. `npm run build` — DOM audit: 400/400 questions/solutions, 30 figures, no broken links, no duplicate IDs, no math overflow, no visible raw LaTeX or bold.
2. `.venv/bin/python inspect-pdf.py calculus.pdf` — 130 pages, 835 internal links, 366 bookmarks, all reciprocal question↔solution destinations valid, no raw markup, no text outside the page.
3. `.venv/bin/python qc-mathematics.py` — 661 assertions (212 structural, 449 computational), 400 indexed labels, `failures: []`. Antiderivatives are checked by differentiating back; finite approximations against explicit tolerances.
4. `.venv/bin/python review-layout.py` — 30 diagram pages audited for ink fraction, margins, vector content, and duplicate figure numbers: no issues. 9 contact sheets and 30 diagram pages exported to `review/`.

## Decisions

- 16-chapter sequence chosen to move from limits through derivatives and applications, then accumulation, the Fundamental Theorem, techniques, numerical/improper integration, and sequences/series/Taylor.
- Exercise categories A–F fixed per chapter (Fluency, Understanding, Error analysis, Applications, Transfer and review, Optional challenge).
- Deeper theorems (IVT, EVT, MVT, integrability, inverse function, series tests, Taylor remainder) are stated with hypotheses and labelled as used without full proof.
- Volume 5's build/CSS/PDF-inspection framework was adapted rather than reskinned; all content and figures here are original to this volume.

## Independent review outcome

- Reviewer: **SubQ Savant 1.4 Free**, separate worker/pass (not external peer review).
- Verdict: **acceptable-with-minor-fixes**, corrections applied.
- Independent suite: **462 checks / 375 labels, 0 failures**; the other 25 labels were checked manually as prose/proof items.
- Reviewer PDF audit: **0 errors, 0 warnings**; 130 pages, 366 bookmarks, 835 links, 35/35 contents rows matched.
- Visual review: all 30 figure pages inspected; no misleading diagram mathematics.
- Corrections: 8.19 actual-error figure `2.07e-5` → `2.08e-5`; 10.14 speed/velocity wording clarified.
- QC hardening: the author's checker's wrong-object 11.01 and incomplete 6.18 domain checks were corrected, and 13 tautological checks were replaced by real derivations (AST scan: zero identical-argument checks). The volume's `verification/` directory now carries the independent suite, its helper and saved evidence.

## Limitations

- A substantial first course, not a real-analysis treatise; some general claims are supported by prose argument rather than formal proof.
- Automated math checks cover 385 of 400 labels; conceptual/error-analysis/proof items are checked structurally and by prose review. The checks do not verify prose.
- Automated figure checks confirm geometry, not aesthetics; human inspection of `review/` images remains advisable.
- The review was a separate-worker SubQ pass, not an external peer review. Coordinator approval for release is still pending.

## Handoff

Independent review is complete; see `production-review/findings/vol-07-review.md`. Corrections were confined to this volume; no commits or pushes were made.
