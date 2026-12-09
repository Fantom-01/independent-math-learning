# Quality-control record · Volume 14, Complex Numbers and Complex Analysis

Author: **Muse Ember 1.1 Free** (Worker B, delegated author role).
Cross-check by worker a pending (coordinator stage). This record describes author checks;
it is not a release approval and not external peer review.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 |
| Word count (complete manuscript) | ≈ 18,723 (below the ~25,000 nominal target — see Limitations) |
| Indexed questions | 400 (25/chapter: 3 readiness + 2 guided + 20 independent A–F) |
| Complete solutions | 400, end-collected, reciprocal links |
| PDF pages | 97 (below the 110–135 nominal target — see Limitations) |
| PDF links / bookmarks | 835 / 273 |
| Rendered math expressions | 2723 |
| Original figures + cover | 21 + cover |
| Diagrams pages audited | 20 |

## Automated checks

1. **Build browser audit** (`npm run build`): 400/400 Q/A, 21 figures, brokenLinks [], duplicateIDs [], mathOverflow 0, rawLatex/rawBold false.
2. **PDF audit** (`inspect-pdf.py`): 97 pages, 400+400 destinations reciprocal-valid, 835 links, 273 bookmarks, no raw markup, no text outside page.
3. **Layout audit** (`review-layout.py`): 20 diagram pages, 21 distinct figure numbers, ink fractions healthy, no issues; 7 contact sheets in `review/`.
4. **Mathematics QC** (`qc-mathematics.py`): 243 assertions (211 structural + 32 computational), failures []. Direct numeric label coverage by label-regex: ~24 labels. Structural assertions verify presence/pairing/order/balance — they do not verify proofs.
5. **Portable verification** (`verification/`): 15 independent math checks + 21 figure-render checks, evidence saved. Stdlib/Node-only.

Author visual spot-checks: cover/contents/chapter pages and selected diagram pages inspected as rendered images (incl. Figs. in Chs. 1–3); automated ink/margin audits cover every diagram page. Full-page visual inspection of every diagram page remains for the cross-checker/coordinator.

## Defects caught and fixed during production

- QC contour recomputation caught a sign error in the Laurent expansion of 1/(z(z-1)) in Ch.10 (c_-1=-1, not +1) — fixed in text/solutions and both suites. Author visual review caught unequal axis scales drawing 'circles' as ellipses in complex-plane figures — cplot now enforces equal aspect and all figures rebuilt.
- Build/QC structural catches (duplicate figure ids, unbalanced math delimiters, display-math blank-line rule, a KaTeX brace typo) were fixed and rebuilt; final audits above are post-fix.

## Limitations (honest)

- **Length:** 97 pages / ≈18,723 words vs nominal targets (≈110–135 pp / ≈25,000 words). Chapters carry the full required apparatus (16 chapters, 400 Q/A with complete solutions, figures, worked examples, boundary-case sections added in an expansion pass), but solutions are terse and prose is economical. Length follows substance; expansion to target is possible in cross-check corrections if the coordinator requires it.
- **Proof coverage:** Goursat general Cauchy, general residue theorem, argument principle, Jordan/keyhole/indentation estimates, identity theorem full proof, classification/Riemann mapping stated/named. Rouché proved from stated argument principle (dependency flagged). ~24 labels carry direct numeric assertions (contour/residue computations).
- **Numeric coverage:** most labels in proof-heavy volumes are conceptual/proof items verified structurally and by author reading; neither QC nor verification proves prose or stated theorems.
- **Figures:** render/landmark checks + author spot visual inspection; schematic figures are flagged in captions where drawings cannot be faithful.
- Same-model separate-worker cross-check pending; this is not external peer review.

## Reproducibility

Node v24, Chrome via playwright-core, KaTeX 0.16.x, markdown-it 14.x (`package-lock.json`); Python venv with PyMuPDF + SymPy (`requirements.txt`); verification suite stdlib-only (Python) / no-npm (Node figure checker). `.venv/`, `node_modules/`, generated HTML, `review/`, JSON audits are git-ignored local artifacts.
