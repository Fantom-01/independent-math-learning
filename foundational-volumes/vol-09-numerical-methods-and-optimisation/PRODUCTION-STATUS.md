# Production status · Volume 9, Numerical Methods and Optimisation

**State:** author draft complete; independent separate-worker review completed with documented corrections applied (1 blocker, several majors — see Independent review outcome). **Ready for the coordinator's release decision, not yet approved for release.**

## Model and role record

- Author: **Muse Ember 1.1 Free** (delegated author role, per user request for Muse Ember Free subagents with minimal GPT coordinator usage).
- No paid fallback was used; no additional agents were spawned by this author.
- Independent review was completed by a separate **Muse Ember 1.1 Free** worker/pass (not external peer review, not a different model family). Full record: `production-review/findings/vol-09-review.md`; portable copy in `verification/REVIEW.md`.

## Deliverables (all in this directory)

| Path | Contents |
|---|---|
| `numerical-methods.pdf` | 111-page book: cover, front matter, 16 chapters, 400 solutions, quick reference |
| `numerical-methods.html` | Rendered HTML used for PDF generation |
| `complete-manuscript.md` | Combined Markdown manuscript |
| `chapters/01-why-numerical-methods.md` … `16-reliability-and-practice.md` | 16 chapters |
| `front-matter.md` | How to use, prerequisites, conventions, scope |
| `reference.md` | Quick reference, glossary, symbols, proof-status labels |
| `figures.mjs` | Original SVG generator: 32 figures plus cover art |
| `build-book.mjs`, `book.css`, `package.json`, `package-lock.json` | Build framework adapted from Volume 7's production approach |
| `inspect-pdf.py`, `review-layout.py`, `qc-mathematics.py` | PDF/layout audit, review exports, mathematics checks |
| `verification/` | Portable independent suite (stdlib-only) + saved evidence |
| `requirements.txt`, `.gitignore` | Python deps; ignored local artifacts |
| `QUALITY-CONTROL.md` | Full QC record, limitations, and incident disclosure |

## Verified counts

- 16 chapters; ≈25,300 words (chapters + front matter + reference, including solutions); 111 PDF pages.
- 400 indexed questions and 400 complete solutions (25 per chapter: 3 readiness, 2 guided, 20 independent across six categories A–F).
- 32 original figures with unique numbers, plus cover art.
- 2,721 rendered math expressions (post-review rebuild).

## Checks (final run, all passing)

1. `npm run build` — DOM audit: 400/400 questions/solutions, 32 figures, no broken links, no duplicate IDs, no math overflow, no visible raw LaTeX or bold.
2. `.venv/bin/python inspect-pdf.py numerical-methods.pdf` — 111 pages, 835 internal links, 313 bookmarks, all reciprocal question↔solution destinations valid, no raw markup, no text outside the page.
3. `.venv/bin/python qc-mathematics.py` — 375 assertions (211 structural, 164 computational), `failures: []`. Methods are re-implemented and recomputed; convergence orders measured empirically; required Newton failure exhibits verified numerically. Direct computational coverage: 95/400 labels (remainder structural/conceptual — see QUALITY-CONTROL.md).
4. `.venv/bin/python review-layout.py` — 28 diagram pages, 32 distinct figure numbers, ink 0.060–0.224, no issues. 7 contact sheets + 28 diagram pages in `review/`.
5. Reviewer portable suite (post-review): `.venv/bin/python verification/vol-09-math-checks.py` — 262 checks over 129 labels, all passing; `node verification/check-figures09.mjs` — 43 figure-data checks, all passing; evidence in `verification/evidence/`. (The author's original 85-check suite caught 5.G2, 4.13, and the §8.2 identity during production; it was superseded at review — see `verification/REVIEW.md`.)
6. Reviewer production audits: `audit_sources.py` 0 errors/1 warning (terse-solution heuristic, 7.R2); `audit_pdf.py` 0 errors/0 warnings (111 pp, 313 bookmarks, 835 links, 35/35 contents). Post-correction PDF SHA-256 `5b2d0fd0dbb86c722386f0b382de71a2e495742971d05cf93df550421411b918`.

## Decisions

- Chapter sequence follows the delegation scope: errors/floating point → algorithms/convergence → roots (bisection/fixed-point, then Newton/secant/hybrids) → interpolation (polynomial, then splines/monotone) → differentiation → integration (Newton–Cotes, then Gauss/adaptive/singular/Monte Carlo) → linear systems (direct, then iterative/CG) → least squares → eigenvalues → optimisation (unconstrained, then constrained/KKT/LP) → reliability synthesis.
- Exercise categories A–F fixed per chapter (Fluency, Understanding, Error analysis, Applications, Transfer and review, Optional challenge), matching Volumes 1–7.
- Deeper theorems (CG termination/rates, KKT necessity/sufficiency status, spline order, QR properties, BFGS properties, LP vertex theorem, backward stability) are stated with hypotheses and labelled as used without proof; finite-precision computation is explicitly stated not to be proof.
- Volume 7's build/CSS/PDF-inspection framework was adapted; all prose, examples, exercises, and figures are original to this volume. Build infrastructure reuse is confined to generic tooling (Markdown/KaTeX rendering rules, the SVG plot helper, audit scripts), with subject-specific figures written from scratch.

## Independent review outcome

- Reviewer: **Muse Ember 1.1 Free**, separate worker/pass (not external peer review).
- Verdict: **acceptable-with-minor-fixes after correction** (1 blocker + majors found and fixed; no unresolved blocker).
- Reviewer mathematics: 262 checks / 129 labels (255/262 pre-correction — failures were genuine defects, all fixed), printed excerpts executed, empirical orders measured; remaining 271 labels manually read/verified. Figure regression 43/43.
- Corrections: 15.12 optimum (5,5)/25 → (50,50)/2500; Ch.2 bisection sign-change guard; §10.4 residual → exact (0,10⁻¹²); 3.12, 1.12, §10.3 numerics; 3.20 solution; nine figures redrawn from computed values; drafting artifacts cleaned.
- QC hardening: 7 tautology-counted labels in `qc-mathematics.py` replaced by derivations (95 counted labels now substantive); author 85-check verification suite superseded by the portable reviewer suite in `verification/` (its ≥5 weak/wrong-object checks documented in `verification/REVIEW.md`).
- Incident: reviewer verified tracked vols 1–7 unchanged (`git status` clean; only untracked vol-08/vol-09); ignored artifacts absent in all vols 1–7, rebuildable — disclosure confirmed complete for tracked content.

## Limitations

- Direct computational label coverage: author suite 95/400 (substantive after hardening); reviewer suite 129 labels computationally + 271 manually read. Structural assertions are not mathematical verification; no suite proves prose.
- A first course, not a research treatment: differential equations, FFT, sparse-direct internals, global and stochastic optimisation (beyond Monte Carlo integration) are out of scope and named only.
- Automated figure checks confirm data values/geometry, not aesthetics; the reviewer inspected every diagram page at full size, but further human visual review remains advisable.

## Incident disclosure (coordinator attention)

During setup, a mis-scoped relative-path shell command briefly deleted the tracked contents of `foundational-volumes/` (Volumes 1–7). All tracked files were restored unchanged from git within the same session and verified clean (`git status` shows no modifications to earlier volumes at handoff; only the new untracked vol-08/vol-09 directories appear). Ignored local artifacts in other volumes (`.venv`, `node_modules`, generated HTML) were removed by the same command and are rebuildable from each volume's documented steps (e.g. Volume 7 needs `npm ci` and venv recreation before its next local build). Full details in `QUALITY-CONTROL.md`. Reviewer re-verified 2026-12-09: tracked vols 1–7 still clean; artifacts absent in all vols 1–7. No commits or pushes were made.

## Handoff

Independent review complete; see `verification/REVIEW.md` (portable) and `production-review/findings/vol-09-review.md`. Corrections confined to this volume; no commits or pushes. Coordinator: please note the incident disclosure above before any release decision.
