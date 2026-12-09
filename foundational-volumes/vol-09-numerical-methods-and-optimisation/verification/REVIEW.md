# Volume 9 · independent review

**Volume:** 9 · Numerical Methods and Optimisation
**Reviewer:** Muse Ember 1.1 Free, separate worker/pass (not external peer review)
**Author worker:** Muse Ember 1.1 Free (delegated author role, separate worker)
**Intake date:** 2026-12-09 (PDF SHA-256 `6d5541ad…eac04`)
**Post-correction PDF SHA-256:** `5b2d0fd0dbb86c722386f0b382de71a2e495742971d05cf93df550421411b918`
**Artifacts reviewed:** PDF, all 16 chapter sources, front matter, reference, `figures.mjs`, build/QC scripts, both author check suites, contact sheets and every figure page at full size. Full record: `production-review/findings/vol-09-review.md` (review workspace; this file is the portable copy).

## Verdict

**Acceptable-with-minor-fixes after correction.** One blocker and several major defects in worked examples, a printed code excerpt, and figure data were found by independent recomputation, corrected, and re-verified (262/262 checks, figure regression 43/43, PDF audit 0 errors/0 warnings). No unresolved blocker remains; this is not a release approval.

## Reproduced counts

16 chapters; 400 questions/solutions; 32 figures + cover; 111 pages; 313 bookmarks; 835 links; 35/35 contents rows matched; 2,721 rendered math expressions (post-correction). Author QC reproduced: 375 assertions, 95 labels counted (88 substantive pre-hardening — see findings).

## Independent coverage

262 reviewer checks over 129 labels (pre-correction 255 pass / 7 fail — the failures were the defects below), 43 figure-data checks, printed excerpts extracted and executed (Ch.2 bisection, Ch.4 Newton, Ch.7 Richardson, Ch.11 Gauss–Seidel with supplied `residual_norm`, Ch.12 `fit_line`, Ch.14 gradient descent). Orders measured empirically with roundoff-floor discipline (Newton quadratic; forward 1 / central 2; trapezoid 2 / Simpson 4; √x trapezoid 1.5; Gauss exactness 3/5 re-derived). Remaining 271 labels read and checked manually; see the review record for the honest limits.

## Findings (all corrected unless noted)

| ID | Severity | Location | Defect → correction |
|---|---|---|---|
| V9-001 | blocker | 15.12 | Optimum printed (5,5)/25 for x+y≤100 → corrected (50,50)/2500 |
| V9-002 | major | Ch.2 code | Printed `bisection` returned success on x²+1 (no sign change), failing its own printed test → sign-change guard added, traced |
| V9-003 | major | §10.4 example | Residual ≈10⁻⁸ miscomputed (exact: (0,10⁻¹²)) → rewritten exactly |
| V9-004/005/006 | minor | 3.12; 1.12; §10.3 | f(2) 2.39→3.39; uncertainty 2×10⁻⁶→2×10⁻⁵°; LU pivots "2,−1.5"→2, 5/2, 7/5 |
| V9-007 | major | 3.20 solution | Incoherent/impossible construction → endpoint-root analysis + impossibility note |
| V9-008 | major | Figs 1.2, 6.2, 12.2 | Stable curve constant, extrapolation curves disagree at data, wig misses data → redrawn faithfully |
| V9-009 | minor | Figs 8.1, 11.1, 11.2, 13.2, 14.1, 15.1 | Simpson dashed mismatch; Jacobi/GS point mix; caption collision; invented Rayleigh values; hand-placed GD path + wrong ellipse ratio; tangency dot off line → all redrawn from computed values |
| V9-010 | minor | 5.20, 7.14, 15.13, 12.R1, 6.15 | Drafting artifacts ("wait:", "correction:", "??") and garbled wording → cleaned |
| V9-011 | major (QC) | Author check suites | 7 tautology-counted labels in qc (identical literals/`True`/`2.0==2.0`); ≥5 weak/wrong-object checks in the 85-check suite → hardened/superseded (below) |
| V9-012 | note | Ch.11 excerpt, 14.10 | `residual_norm` shorthand (traced OK with supplied norm); 14.10 premise weak but solution honest → no change |

Author's disclosed production catches (5.G2, 4.13, §8.2 identity) independently confirmed correct as corrected. KKT necessity/sufficiency, conditioning, and proof-status labelling audited throughout — no overclaims found.

## Incident disclosure

Verified 2026-12-09: `git status` shows **no tracked modifications** in Volumes 1–7 (only untracked vol-08/vol-09). Ignored artifacts (`.venv`, `node_modules`, generated HTML) are absent in all of vols 1–7 — consistent with the author's disclosure and rebuildable per each volume's documented steps. No tracked file in another volume changed; no commits/pushes made.

## Hardening

- `qc-mathematics.py`: tautological checks replaced by derivations (1.05, 9.04, 11.04, 12.01, 13.G2, 15.13, 15.16, 16.18, 5.16); dead branch and placeholder removed. Still 375 assertions / 95 labels, now substantive.
- This `verification/` suite supersedes the author's 85-check suite, which contained an always-true check (`6.linear-sqrt`), a multiply-back identity (`x.1.20`), literal arithmetic (`x.8.mid-x2`, `x.15.kkt-mu`), and a bisection run labelled false-position (`x.4.falsepos`). Its stale evidence JSON was removed.
- `QUALITY-CONTROL.md` and `PRODUCTION-STATUS.md` updated with honest coverage, correction log, and final hash.

## Correction log

All V9-001…V9-011 corrections applied 2026-12-09 in this volume only (`chapters/`, `figures.mjs`, `qc-mathematics.py`, `verification/`), followed by `npm run build` (400/400, 0 overflow), author `inspect-pdf.py` clean, reviewer PDF audit 0/0, and re-inspection of every affected page. Post-correction PDF SHA-256 above.
