# Production status · Volume 14, Complex Numbers and Complex Analysis

**State:** author draft complete (Worker B). **Ready for cross-check by Worker A and coordinator verification; not approved for release.**

## Model and role record

- Author: **Muse Ember 1.1 Free** (Worker B, delegated author, per DELEGATION-BRIEF.md).
- No paid fallback; no subagents spawned by this author; no commits/pushes.
- Safety: worked only inside `foundational-volumes/vol-14-complex-numbers-and-complex-analysis/` (plus read-only template inspection of Vols. 7/9); no `rm -rf` on shared/parent paths; no modifications to Vols. 1–9 or shared files.

## Deliverables (all in this directory)

| Path | Contents |
|---|---|
| `complex-analysis.pdf` | 97-page book: cover, front matter, 16 chapters, 400 solutions, quick reference |
| `complex-analysis.html` | Rendered HTML for PDF generation |
| `complete-manuscript.md` | Combined manuscript (≈18,723 words) |
| `chapters/01-….md` … `16-….md` | 16 chapters with <!-- SOLUTIONS --> splits |
| `front-matter.md`, `reference.md` | How-to-use/prerequisites/conventions; quick reference + proof-status lists |
| `figures.mjs` | Original SVG generator (21 figures + cover) |
| `build-book.mjs`, `book.css`, `package*.json`, `requirements.txt` | Build framework adapted from Vol. 9/7 templates |
| `inspect-pdf.py`, `review-layout.py`, `qc-mathematics.py` | PDF/layout audits; mathematics QC |
| `verification/` | Portable independent checks + evidence (see `verification/README.md`) |
| `README.md`, `QUALITY-CONTROL.md`, this file | Documentation |

## Verified counts (final run)

- 16 chapters; 400 questions / 400 solutions (25/chapter);
- 97 PDF pages; 835 links; 273 bookmarks;
- 2723 rendered math expressions; 21 figures.

## Checks (all passing, post-fix rebuilds)

1. `npm run build` — DOM audit clean (see QUALITY-CONTROL.md).
2. `.venv/bin/python inspect-pdf.py complex-analysis.pdf` — reciprocal destinations valid.
3. `.venv/bin/python qc-mathematics.py` — 243 assertions, failures [].
4. `.venv/bin/python review-layout.py` — 20 diagram pages, no issues.
5. `verification/` math + figure suites — all passing, evidence saved.
6. Author visual spot-checks of rendered pages (defects found/fixed listed in QUALITY-CONTROL.md).

## Decisions

- Chapter sequence follows the delegation scope for Vol. 14 (see front-matter route map).
- Every theorem used without proof is labelled with full hypotheses; diagrams computed from named functions, schematics flagged.
- Vol. 9/7 build/CSS/audit framework adapted; all subject prose, exercises, solutions, figures original.

## Limitations

- Length below nominal target (see QUALITY-CONTROL.md): 97 pp / ≈18,723 words vs ≈110–135 pp / ≈25,000 target.
- Goursat general Cauchy, general residue theorem, argument principle, Jordan/keyhole/indentation estimates, identity theorem full proof, classification/Riemann mapping stated/named. Rouché proved from stated argument principle (dependency flagged). ~24 labels carry direct numeric assertions (contour/residue computations).
- Cross-check pending: Worker A to verify question validity, answer correctness, reasoning completeness, diagram truthfulness; corrections to be logged in `production-review/`.

## Handoff

Ready for Worker A cross-check. Corrections confined to this volume; no commits/pushes by this author.
