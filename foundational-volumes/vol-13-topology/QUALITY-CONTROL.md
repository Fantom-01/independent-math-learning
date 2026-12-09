# Quality-control record · Volume 13, Topology

Author: **Muse Ember 1.1 Free** (Worker B, delegated author role).
Cross-check by worker a pending (coordinator stage). This record describes author checks;
it is not a release approval and not external peer review.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 |
| Word count (complete manuscript) | ≈ 21,946 (below the ~25,000 nominal target — see Limitations) |
| Indexed questions | 400 (25/chapter: 3 readiness + 2 guided + 20 independent A–F) |
| Complete solutions | 400, end-collected, reciprocal links |
| PDF pages | 95 (below the 110–135 nominal target — see Limitations) |
| PDF links / bookmarks | 835 / 272 |
| Rendered math expressions | 2327 |
| Original figures + cover | 23 + cover |
| Diagrams pages audited | 22 |

## Automated checks

1. **Build browser audit** (`npm run build`): 400/400 Q/A, 23 figures, brokenLinks [], duplicateIDs [], mathOverflow 0, rawLatex/rawBold false.
2. **PDF audit** (`inspect-pdf.py`): 95 pages, 400+400 destinations reciprocal-valid, 835 links, 272 bookmarks, no raw markup, no text outside page.
3. **Layout audit** (`review-layout.py`): 22 diagram pages, 23 distinct figure numbers, ink fractions healthy, no issues; 6 contact sheets in `review/`.
4. **Mathematics QC** (`qc-mathematics.py`): 230 assertions (211 structural + 19 computational), failures []. Direct numeric label coverage by label-regex: ~11 labels. Structural assertions verify presence/pairing/order/balance — they do not verify proofs.
5. **Portable verification** (`verification/`): 12 independent math checks + 23 figure-render checks, evidence saved. Stdlib/Node-only.

Author visual spot-checks: cover/contents/chapter pages and selected diagram pages inspected as rendered images (incl. Figs. in Chs. 1–3); automated ink/margin audits cover every diagram page. Full-page visual inspection of every diagram page remains for the cross-checker/coordinator.

## Defects caught and fixed during production

- Author visual review caught overlapping labels in Fig.2.1 (open/closed disks) — shortened/repositioned. QC/build caught a garbled homeomorphism paragraph and duplicate figure ids — rewritten/renamed with aliases.
- Build/QC structural catches (duplicate figure ids, unbalanced math delimiters, display-math blank-line rule, a KaTeX brace typo) were fixed and rebuilt; final audits above are post-fix.

## Limitations (honest)

- **Length:** 95 pages / ≈21,946 words vs nominal targets (≈110–135 pp / ≈25,000 words). Chapters carry the full required apparatus (16 chapters, 400 Q/A with complete solutions, figures, worked examples, boundary-case sections added in an expansion pass), but solutions are terse and prose is economical. Length follows substance; expansion to target is possible in cross-check corrections if the coordinator requires it.
- **Proof coverage:** Classification of closed surfaces, Heine-Borel in R^n (full), invariance of domain, Jordan curve, Brouwer stated; pi1(S^1)=Z sketched via stated lifting lemma; Van Kampen/Urysohn/Sorgenfrey non-metrisable stated. Most labels are proof/conceptual (structural checks); ~11 labels carry direct numeric assertions (Euler counts, fibres, inclusions).
- **Numeric coverage:** most labels in proof-heavy volumes are conceptual/proof items verified structurally and by author reading; neither QC nor verification proves prose or stated theorems.
- **Figures:** render/landmark checks + author spot visual inspection; schematic figures are flagged in captions where drawings cannot be faithful.
- Same-model separate-worker cross-check pending; this is not external peer review.

## Reproducibility

Node v24, Chrome via playwright-core, KaTeX 0.16.x, markdown-it 14.x (`package-lock.json`); Python venv with PyMuPDF + SymPy (`requirements.txt`); verification suite stdlib-only (Python) / no-npm (Node figure checker). `.venv/`, `node_modules/`, generated HTML, `review/`, JSON audits are git-ignored local artifacts.
