# Volume 7 · independent review

**Volume:** 7 · Calculus
**Reviewer:** SubQ Savant 1.4 Free, separate worker/pass (not a different model family, not external peer review)
**Author worker:** SubQ Savant 1.4 Free (delegated author role)
**Intake date:** 2026-12-06
**Handoff status file:** `foundational-volumes/vol-07-calculus/PRODUCTION-STATUS.md`
**Artifacts reviewed:** PDF, all 16 chapter sources, front matter, reference, figures generator, build/QC scripts, author audits, rendered contact sheets and every figure page.

## Verdict

**Acceptable-with-minor-fixes** after the two content corrections recorded below. The mathematics is substantially sound: 462 independent recomputations passed, all 400 labels were accounted for by a computational check or a manual prose/proof check, and the PDF has no navigation, contents, or layout errors. The author QC record needs to remain honest about its shallow/tautological checks; that is a process finding, not evidence that the book answers are wrong.

## Intake and post-correction hashes

- Intake `calculus.pdf` SHA-256: `71c038762b4913347f6c87e1fcb6541e3fb28a12f087e4751eaa4ce1fb5984e2`
- Intake combined chapter-tree SHA-256 (sorted `chapters/*.md`): `2063d819e058b1727fe155089bdf2a31f2db215cb5a62dd6053ae4f108d8c5d8`
- Post-correction `calculus.pdf` SHA-256: `46ef43257ea9537677bfc1fecdfd58fcf2101754e72a32fba288b4332e90c4e3`
- Post-correction combined chapter-tree SHA-256: `fb46427608dd763453dfd2940c30a112914d059f8d92545644c04c7c2d4ec07c`
- Per-chapter hashes: `foundational-volumes/vol-07-calculus/mathematics-audit.json`

## Reproduced counts

| Quantity | Author claims | Reviewer measured | Method |
|---|---:|---:|---|
| Chapters | 16 | 16 | source tree and source audit |
| Indexed questions | 400 | 400 | source audit, PDF destinations |
| Solutions | 400 | 400 | source audit, PDF destinations |
| Figures | 30 + cover | 30 + cover | figure captions and rendered pages |
| PDF pages | 130 | 130 | `audit_pdf.py` |
| Bookmarks / links | 366 / 835 | 366 / 835 | `audit_pdf.py` |
| Contents rows matched | 35 | 35 / 35 | `audit_pdf.py` |

## Independent mathematical check coverage

- Check script: `production-review/audits/vol-07-math-checks.py`
- Machine-readable results: `production-review/audits/vol-07-mathematics-independent.json`
- **462 checks, 462 passed, 0 failed**, covering **375 distinct labels**.
- The remaining **25 labels** were read and checked manually as prose/proof/interpretation items:
  `1.07, 1.08, 2.17, 3.01, 3.05, 3.06, 3.09, 3.10, 3.11, 3.18, 4.08, 4.09, 4.12, 4.13,
  10.20, 12.10, 12.11, 12.15, 12.19, 13.11, 13.20, 15.10, 15.11, 16.10, 16.11`.
  All answers were mathematically correct; the two content findings below are in checked labels.
- Readiness and guided questions were included. Checks were derived from the question statements, not copied from the printed solutions.
- The author suite was treated as a lead, not as evidence. Its honest 385/400 coverage claim is accurate only in a weak sense: several of those checks are tautological or check the wrong object (see V7-003).

## Findings

| ID | Severity | Location | Expected | Actual | Evidence | Proposed correction |
|---|---|---|---|---|---|---|
| V7-001 | minor | 8.19 solution | Actual error `0.05 - sin(0.05) = 2.0831e-5` | Printed "about `2.07e-5`" | SymPy: `N(0.05 - sin(0.05)) = 2.08307e-5`; the bound is `(0.05)^3/6 = 2.08333e-5` | Change `2.07` to `2.08` |
| V7-002 | minor | 10.14 solution | MVT guarantees instantaneous **velocity** equals average velocity; with positive average, speed is also 60 km/h | "instantaneous speed (or velocity, depending on direction conventions)" is loose | MVT applies to `s(t)`: `s'(c) = (s(2)-s(0))/2 = 60`; `|s'(c)| = 60` because `s'(c) > 0` | Say velocity explicitly and note speed is 60 km/h at that instant |
| V7-003 | major (QC record, not book content) | `qc-mathematics.py` | Checks that actually test the recorded answer | 15 labels had no computational check; several checks were tautological; `11.01` checked `-x^2+6x-5` instead of `x^2-6x+5`; `6.18` checked only `x>0` and missed `x=1` | Source inspection of `qc-mathematics.py`; chapter 11 and 6 solutions are themselves correct | Corrected in the hardening pass (see below) |

Severity: blocker / major / minor / nit. V7-003 is a major problem with the *evidence claim*, not a wrong answer in the book. No blocker was found.

## Assumptions, domains, and proof status

- Domain restrictions were checked where they affect an answer: `1.02`, `3.19`, `6.07`, `6.18`, `8.17`, `13.11`, improper integrals, and inverse-function domains.
- The volume labels deeper results (IVT, EVT, MVT, integrability, inverse function, series tests, Taylor remainder) as used with hypotheses rather than fully proved. No claim of a complete formal proof was found.
- `10.20` is a valid MVT proof of the sine Lipschitz bound, including the `a=b` case.
- `13.20` is honestly an outline using the mean-value theorem for integrals; it says a full epsilon proof would track the estimates.

## Diagrams, layout, contents, and navigation

- `audit_pdf.py`: 0 errors, 0 warnings; 130 pages, 366 bookmarks, 835 links, 400/400 question and solution destinations, 35/35 contents rows matched, no external links, no text outside the page, no sparse pages.
- `render_pdf.py` exported 9 contact sheets and all 30 figure pages. Every figure page was inspected at full size. The diagrams are genuine explanatory vector drawings with consistent scales where comparison is intended; no misleading plotted point, slope, area, or probability shading was found.
- The earlier "Quick reference · Glossary and symbols" vs "Glossary" mismatch was a bug in the review tool's matching, not a book error; after fixing the matcher the contents page and bookmark agree.
- Source audit: 0 errors, 10 warnings, all "terse solution" length heuristics for readiness questions. These are short because the questions are one-line recall items; no incomplete independent solution was found.

## Licensing, author roles, and QC claims

- Author and reviewer are both SubQ Savant 1.4 Free. Independence here is a separate worker and a fresh pass, not a different model family and not external peer review.
- No stale DeepSeek/MiMo authorship claim remains in the vol-07 status; earlier attempts and the absence of paid fallback are recorded honestly.
- The author's 655 assertions and 385/400 label coverage are accurately counted, but assertion count is not solution coverage. The tautological/wrong-object checks in V7-003 should not be quoted as mathematical verification.

## What could not be checked

- Full formal proof of every theorem and every general prose claim; this is a first-course text and the proof-status labels were checked rather than all proofs formalised.
- Pedagogical quality for every learner; chapters were read for prerequisites and sequencing, with no blocker found.
- Aesthetic judgment of diagrams beyond correctness and legibility; all figure pages were inspected visually.

## Hardening pass (coordinator follow-up)

- `11.01` now checks the actual function: `(x^2 - 6x + 5)` at 3 gives -4.
- `6.18` now checks the real domain: inner domain `[0,∞)`, excluded point `x = 1`, final `[0,1) ∪ (1,∞)`.
- An AST scan found 13 checks with identical arguments (or two identical literals). All were replaced by recomputations or derivations: 1.19 (distance/time and the naive mean), 2.08 (right limit of the constant branch), 3.05 (one-sided limits of a Heaviside jump), 3.18 (two continuous functions with the same endpoints and different roots), 6.R2 (derivative), 8.R2 (degree conversion), 11.14 (shadow-length chain rule), 12.R3 (Δx), 13.R3 (2³/3), 12.20 (symbolic Riemann sum), 16.12 (Taylor sum), 16.14 (series of cos), 16.16 (series of ln(1+x)).
- Result: 661 assertions, 385 labels, 0 failures, **0 remaining identical-argument checks**.

## Verification location

The portable suite and its saved evidence are now inside the volume: `foundational-volumes/vol-07-calculus/verification/` (`vol-07-math-checks.py`, `mathkit.py`, `evidence/`, `REVIEW.md`). It does not depend on `production-review/` or on any author folder.

## Correction log

| Finding | Change applied | Files | Re-check evidence | Date |
|---|---|---|---|---|
| V7-001 | Corrected actual error `2.07e-5` → `2.08e-5` | `chapters/08-trigonometric-derivatives.md` | `npm run build`; `qc-mathematics.py` 655 assertions, 0 failures; reviewer `audit_pdf.py` 0 errors/0 warnings; PDF page 114 text extracted as `2.08 × 10−5` and page image inspected | 2026-12-06 |
| V7-002 | Clarified velocity/speed wording | `chapters/10-derivative-geometry-mvt.md` | Same rebuild/audits; PDF page 118 text extracted as "instantaneous velocity equals ... Since that velocity is positive, its speed is also ..." and page image inspected | 2026-12-06 |
| V7-003 | No source change; QC limitation recorded in volume QC/status | `QUALITY-CONTROL.md`, `PRODUCTION-STATUS.md` | Independent suite 462/462; 25 prose labels manually checked; `audits/vol-07-mathematics-independent.json` | 2026-12-06 |
