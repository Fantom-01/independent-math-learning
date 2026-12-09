# Volume 10 — author-stage verification record (Worker A)

Author: **Muse Ember 1.1 Free** (delegated author role). This record covers the
author's own verification during production. The cross-worker review by Worker B
(planned in the delegation brief) has **not** yet taken place; findings there
should be appended/recorded in `production-review/` by the coordinator process.
This pass is a same-model author check, not external peer review.

## What was checked

- `qc-mathematics.py`: 363 assertions (211 structural: 16 chapters × 25 labels,
  ordered question/solution equality, headings, balanced delimiters, figure
  blocks; 152 computational), 137 labels with direct computational checks.
- `verification/vol-10-math-checks.py`: 65 independent SymPy/numeric checks,
  all passing. Expected values derived from question statements (symbolic
  partials/integrals, ODE substitution residuals = 0, RK4/Euler recomputed).
- `verification/check-figures10.mjs`: 105 checks (32 figures render, none is
  the missing-figure fallback, caption-critical labels present), all passing.
- Build audit: 400/400 questions/solutions, 32 figures, 3,645 math
  expressions, no broken links/duplicate IDs/math overflow/raw markup.
- PDF audit: 110 pages, 835 links, 307 bookmarks, all reciprocal
  question↔solution destinations valid, no text outside pages.
- Layout audit: 21 diagram pages, 32 distinct figure numbers, ink
  0.059–0.123, no issues; contact sheets and diagram pages in `review/`.

## Defects found and fixed during production (author pass)

- Readiness sections missing in Chapters 4 and 9 (solutions existed without
  questions): sections inserted to match the prepared solutions.
- Display equations lacked the blank-line separation the build's
  display-math rule requires: one rendered literally (`\frac` visible);
  fixed globally with a formatting pass, then one genuinely overwide
  reference display (Green + div/curl on one line) was split in two.
- RK4 stability exhibit: solution 16.10 quoted \(R(-10)\approx2925\); exact
  substitution gives \(291\). Corrected in text and QC (`16.stab:rk4z-10`).
- Chapter 11 was initially written to the wrong volume directory
  (Worker B's `vol-11-…`); the single named file was moved to Volume 10
  undeleted-under-error (a move, not a copy), and no other file was touched.
  Worker B's own Chapter 11 file was unaffected (verified by listing).
- Several solutions/questions contained drafting artefacts (self-corrections,
  wrong-object premises in 5.14, 7.17, 15.20): rewritten cleanly; the
  underlying mathematics re-verified (e.g. 15.20 now uses the radial system
  with \(\frac{d}{dt}r^2=2r^4\)).
- Figure 1.1 geometry: initial projection figure coincided with the tip of
  \(\mathbf{v}\) (degenerate); redrawn for \(\mathbf{u}=(2,1),\mathbf{v}=(1,2)\)
  with interior foot \((0.8,1.6)\), caption recomputed (\(4/5\), \(\approx36.9^\circ\)).

## Coverage limits

- Computational label coverage: QC 137/400, verification suite 65 checks
  (overlapping in part). Remaining labels rest on manual reading during
  drafting. Neither suite proves prose, general theorems, or modelling choices.
- Figure checks verify rendering/labels; geometric truthfulness of every
  drawn curve is for the cross-checker (diagram pages in `review/`).
- Theorems used without proof are labelled in the text (see reference.md
  proof-status list); the suites do not close those gaps.

## Status

Author draft complete and verified as above. **Ready for cross-check by
Worker B** (question validity, answer correctness, reasoning completeness,
diagram truthfulness), not yet approved for release.

## Cross-check addendum (Worker B, separate pass, same model)

Completed after handoff; full record in
`production-review/findings/vol-10-review.md` (verdict:
acceptable-with-minor-fixes, fixes applied). The cross-checker read all
16 chapters, recomputed 92 assertions independently
(`crosscheck-vol-10-math-checks.py`, 92/92 passing; union with author QC
**214/400 labels**), inspected all 22 diagram pages full-size, and rebuilt
the PDF (111 pages, 3,669 math expressions). Corrections applied beyond the
author log above: solution 2.20 (\(r(0)=(-1,0)\); origin passes at \(t=\pm1\)
with distinct tangents), 4.15 expansion (\(2hk\) term), 13.17 completion
(\(\tfrac12(\sin t-\cos t+e^{-t})\)), 14.20 beats limit (\((t/2)\sin t\) for
cos forcing), 15.11 (\(\dot r^2\) derivative \(2r^4\)), question 1.12 wording,
readiness 9.R2–9.R3, and diagram redraws (Figs. 2.1, 7.2, 8.1, 8.2, 9.2,
11.1, 12.1, 13.2, 15.1). Author-stage counts above (110 pages/21 diagram
pages/3,645 expressions in the original author pass) are superseded by the
final figures in `PRODUCTION-STATUS.md`. Not external peer review; release
approval remains with the coordinator.
