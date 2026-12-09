# Volume 12 — author-stage verification record (Worker A)

Author: **Muse Ember 1.1 Free** (delegated author role). This record covers the
author's own verification during production. The cross-worker review by Worker B
(planned in the delegation brief) has **not** yet taken place; findings there
belong in `production-review/`. This pass is a same-model author check, not
external peer review.

## What was checked

- `qc-mathematics.py`: 310 assertions (211 structural; 99 computational),
  83 labels with direct computational checks, `failures: []`.
- `verification/vol-12-math-checks.py`: 52 independent SymPy checks, all passing
  (derived from question statements, including both similarity directions and
  least-squares residual orthogonality).
- `verification/check-figures12.mjs`: 104 checks (32 figures render, none is
  the missing-figure fallback, caption-critical labels present), all passing.
- Build audit: 400/400, 32 figures, 3,174 math expressions, no broken links/
  duplicate IDs/overflow/raw markup.
- PDF audit: 109 pages, 835 links, 303 bookmarks, reciprocal destinations valid.
- Layout audit: 21 diagram pages, 32 distinct figure numbers, ink 0.060–0.116,
  no issues; sheets/pages in `review/`.

## Defects found and fixed during production (author/QC pass)

- **1.R1 (book error, caught by QC solve):** printed solution \((2,3)\) for
  \(2x+y=5,\ x-y=1\); correct is \((2,1)\) (check \(4+1=5,\ 2-1=1\)). Fixed in
  text and QC expected value.
- **Chapter 4 similarity direction:** an early draft stated
  \([T]_{\mathcal{B}'}=P^{-1}[T]_{\mathcal{B}}P\) with \(P=P_{\mathcal{B}'\leftarrow\mathcal{B}}\)
  (wrong direction, masked numerically because that example's \(P\) satisfies
  \(P^{-1}=2P\)). Corrected to \(P[T]_{\mathcal{B}}P^{-1}\) with derivation,
  worked example recomputed (same final matrix), and solutions 4.08/4.12/4.17/4.20
  rewritten with explicit naming. QC checks both products numerically.
- **Chapter 12 Schur paragraph:** initial induction hedged incorrectly between
  restriction and compression. Rewritten: plain triangularisation by quotient
  induction; Schur by compression induction (labelled sketched).
- **Unclosed inline math in Chapter 6 heading** (\(A$): fixed (delimiter count
  206/205 → balanced); build would have failed or leaked markup otherwise.
- **Unclosed `\boxed{` in 4.R1** caused a KaTeX parse error at build;
  located by scanning all math segments, fixed.
- Display-math blank-line formatting applied globally before first build
  (lesson carried from Volume 10 production).
- Verification charpoly symbol-assumption mismatch (real vs plain `lam`)
  normalised via substitution helper; no book content affected.

## Coverage limits

- Computational label coverage: QC 83/400; verification suite 52 checks.
  Remaining labels rest on manual reading. Neither suite proves prose or the
  labelled theorems (Cayley–Hamilton general case, Jordan/rational existence,
  Sylvester uniqueness details, tensor existence details).
- Figure checks verify rendering/labels; full geometric truthfulness of every
  drawn curve (e.g. completing-square hyperbolas, Weyr staircase) is for the
  cross-checker.
- 20,700 words / 109 pages is just below the nominal target range
  (about 25,000 words / 110–130 pages); solutions are concise by design.
  No padding was added; recorded honestly here and in QUALITY-CONTROL.md.

## Status

Author draft complete and verified as above. **Ready for cross-check by
Worker B**, not yet approved for release.

## Cross-check addendum (Worker B, separate pass, same model)

Completed after handoff; full record in
`production-review/findings/vol-12-review.md` (verdict:
acceptable-with-minor-fixes, fixes applied). The cross-checker read all
16 chapters, recomputed 107 assertions independently
(`crosscheck-vol-12-math-checks.py`, 107/107 passing; union with author QC
**149/400 labels**), inspected all 21 diagram pages full-size, and rebuilt
the PDF (109 pages, 3,228 math expressions). Corrections applied beyond the
author log above: Ch. 3 preview transition formula (codomain factor must
not be inverted; now matches Ch. 4), Exercise 4.08 statement convention,
Exercise 5.14 rewritten (evaluations in \(V^{**}\)), §8.1 adjoint-existence
formula completed, 8.07 concrete non-orthonormal counterexample (basis
\(\{(1,0),(1,1)\}\), \(T=\operatorname{diag}(2,3)\)), Exercise 14.17 trace
proof completed, Exercise 15.20 rewritten as the chart map, §16.2 quadric
classification (signature + constant sign) and §16.3 Chasles list
(rotatory reflections added), and diagram redraws (Figs. 3.1, 6.1, 6.2,
7.1, 8.2, 9.1, 11.1, 13.1, 13.2, 15.2, 16.1–16.2). Not external peer review;
release approval remains with the coordinator.
