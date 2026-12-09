# Quality-control record · Volume 11, Real Analysis

Author: **Muse Ember 1.1 Free** (Worker B, delegated author role).
Cross-check by worker a pending (coordinator stage). This record describes author checks;
it is not a release approval and not external peer review.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 |
| Word count (complete manuscript) | ≈ 21,414 (below the ~25,000 nominal target — see Limitations) |
| Indexed questions | 400 (25/chapter: 3 readiness + 2 guided + 20 independent A–F) |
| Complete solutions | 400, end-collected, reciprocal links |
| PDF pages | 98 (below the 110–135 nominal target — see Limitations) |
| PDF links / bookmarks | 835 / 274 |
| Rendered math expressions | 3659 |
| Original figures + cover | 26 + cover |
| Diagrams pages audited | 25 |

## Automated checks

1. **Build browser audit** (`npm run build`): 400/400 Q/A, 26 figures, brokenLinks [], duplicateIDs [], mathOverflow 0, rawLatex/rawBold false.
2. **PDF audit** (`inspect-pdf.py`): 98 pages, 400+400 destinations reciprocal-valid, 835 links, 274 bookmarks, no raw markup, no text outside page.
3. **Layout audit** (`review-layout.py`): 25 diagram pages, 26 distinct figure numbers, ink fractions healthy, no issues; 7 contact sheets in `review/`.
4. **Mathematics QC** (`qc-mathematics.py`): 236 assertions (211 structural + 25 computational), failures []. Direct numeric label coverage by label-regex: ~20 labels. Structural assertions verify presence/pairing/order/balance — they do not verify proofs.
5. **Portable verification** (`verification/`): 16 independent math checks + 26 figure-render checks, evidence saved. Stdlib/Node-only.

Author visual spot-checks: cover/contents/chapter pages and selected diagram pages inspected as rendered images (incl. Figs. in Chs. 1–3); automated ink/margin audits cover every diagram page. Full-page visual inspection of every diagram page remains for the cross-checker/coordinator.

## Defects caught and fixed during production

- QC caught a wrong sqrt2 nested-interval bracket (Ch.2 Ex.2.17 + Fig.2.1 intervals) — recomputed by bisection and fixed in text, figure, and both check suites.
- Build/QC structural catches (duplicate figure ids, unbalanced math delimiters, display-math blank-line rule, a KaTeX brace typo) were fixed and rebuilt; final audits above are post-fix.

## Limitations (honest)

- **Length:** 98 pages / ≈21,414 words vs nominal targets (≈110–135 pp / ≈25,000 words). Chapters carry the full required apparatus (16 chapters, 400 Q/A with complete solutions, figures, worked examples, boundary-case sections added in an expansion pass), but solutions are terse and prose is economical. Length follows substance; expansion to target is possible in cross-check corrections if the coordinator requires it.
- **Proof coverage:** Heine-Borel sketched; Bolzano-Weierstrass sketched; L'Hopital, Darboux property, Dini, Lebesgue criterion, Baire stated; Weierstrass nowhere-differentiable existence stated. Proof-heavy labels (most of 400) are verified structurally + by author prose review; only ~20 labels carry direct numeric assertions in qc (25 computational assertions).
- **Numeric coverage:** most labels in proof-heavy volumes are conceptual/proof items verified structurally and by author reading; neither QC nor verification proves prose or stated theorems.
- **Figures:** render/landmark checks + author spot visual inspection; schematic figures are flagged in captions where drawings cannot be faithful.
- Same-model separate-worker cross-check pending; this is not external peer review.

## Reproducibility

Node v24, Chrome via playwright-core, KaTeX 0.16.x, markdown-it 14.x (`package-lock.json`); Python venv with PyMuPDF + SymPy (`requirements.txt`); verification suite stdlib-only (Python) / no-npm (Node figure checker). `.venv/`, `node_modules/`, generated HTML, `review/`, JSON audits are git-ignored local artifacts.
