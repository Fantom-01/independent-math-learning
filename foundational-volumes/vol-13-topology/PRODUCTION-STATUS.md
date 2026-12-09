# Production status · Volume 13, Topology

**State:** author draft complete (Worker B). **Ready for cross-check by Worker A and coordinator verification; not approved for release.**

## Model and role record

- Author: **Muse Ember 1.1 Free** (Worker B, delegated author, per DELEGATION-BRIEF.md).
- No paid fallback; no subagents spawned by this author; no commits/pushes.
- Safety: worked only inside `foundational-volumes/vol-13-topology/` (plus read-only template inspection of Vols. 7/9); no `rm -rf` on shared/parent paths; no modifications to Vols. 1–9 or shared files.

## Deliverables (all in this directory)

| Path | Contents |
|---|---|
| `topology.pdf` | 95-page book: cover, front matter, 16 chapters, 400 solutions, quick reference |
| `topology.html` | Rendered HTML for PDF generation |
| `complete-manuscript.md` | Combined manuscript (≈21,946 words) |
| `chapters/01-….md` … `16-….md` | 16 chapters with <!-- SOLUTIONS --> splits |
| `front-matter.md`, `reference.md` | How-to-use/prerequisites/conventions; quick reference + proof-status lists |
| `figures.mjs` | Original SVG generator (23 figures + cover) |
| `build-book.mjs`, `book.css`, `package*.json`, `requirements.txt` | Build framework adapted from Vol. 9/7 templates |
| `inspect-pdf.py`, `review-layout.py`, `qc-mathematics.py` | PDF/layout audits; mathematics QC |
| `verification/` | Portable independent checks + evidence (see `verification/README.md`) |
| `README.md`, `QUALITY-CONTROL.md`, this file | Documentation |

## Verified counts (final run)

- 16 chapters; 400 questions / 400 solutions (25/chapter);
- 95 PDF pages; 835 links; 272 bookmarks;
- 2327 rendered math expressions; 23 figures.

## Checks (all passing, post-fix rebuilds)

1. `npm run build` — DOM audit clean (see QUALITY-CONTROL.md).
2. `.venv/bin/python inspect-pdf.py topology.pdf` — reciprocal destinations valid.
3. `.venv/bin/python qc-mathematics.py` — 230 assertions, failures [].
4. `.venv/bin/python review-layout.py` — 22 diagram pages, no issues.
5. `verification/` math + figure suites — all passing, evidence saved.
6. Author visual spot-checks of rendered pages (defects found/fixed listed in QUALITY-CONTROL.md).

## Decisions

- Chapter sequence follows the delegation scope for Vol. 13 (see front-matter route map).
- Every theorem used without proof is labelled with full hypotheses; diagrams computed from named functions, schematics flagged.
- Vol. 9/7 build/CSS/audit framework adapted; all subject prose, exercises, solutions, figures original.

## Limitations

- Length below nominal target (see QUALITY-CONTROL.md): 95 pp / ≈21,946 words vs ≈110–135 pp / ≈25,000 target.
- Classification of closed surfaces, Heine-Borel in R^n (full), invariance of domain, Jordan curve, Brouwer stated; pi1(S^1)=Z sketched via stated lifting lemma; Van Kampen/Urysohn/Sorgenfrey non-metrisable stated. Most labels are proof/conceptual (structural checks); ~11 labels carry direct numeric assertions (Euler counts, fibres, inclusions).
- Cross-check pending: Worker A to verify question validity, answer correctness, reasoning completeness, diagram truthfulness; corrections to be logged in `production-review/`.

## Handoff

Ready for Worker A cross-check. Corrections confined to this volume; no commits/pushes by this author.
