# Quality-control record · Volume 12, Advanced Linear Algebra and Geometry

Author: **Muse Ember 1.1 Free** (delegated author role, Worker A). Independent cross-check by Worker B (separate worker/pass, same model; not external peer review) is complete with documented corrections applied — see §6 below and `production-review/findings/vol-12-review.md`. This record is not a release approval; coordinator verification is still pending.

## Artifact inventory

| Artifact | Result |
|---|---|
| Chapters | 16 (`chapters/01-…` … `16-…`) |
| Word count (complete manuscript) | ≈ 21,100 (21,060 by whitespace split, after cross-check corrections) |
| Indexed questions | 400 (25 per chapter: 3 readiness, 2 guided, 20 independent in categories A–F) |
| Complete solutions | 400, collected at the end, reciprocal links |
| PDF pages | 109 |
| PDF links | 835 |
| PDF bookmarks | 303 |
| Rendered math expressions | 3,228 (after corrections; author draft 3,174) |
| Original figures + cover art | 32 + cover |

Typography note: body text is set at 11pt/1.62 (adapted from the Volume 7/9 template's 10.5pt/1.55, matching Volume 10's choice) for readability.

Honest length note: ≈21,100 words / 109 pages sits just below the nominal target (about 25,000 words / 110–130 pages). Solutions are concise by design (complete reasoning, short form); no padding was added to chase the target. Cross-check judgement: content is complete enough for a first study edition (all mandated topics present with worked examples and labelled proof status); chapter-level thin spots (Ch. 13–14 stated-theorem exposition, Ch. 16 classification statements) are listed concretely in the findings file for the coordinator.

## Automated checks

### 1. Build-time browser audit (`npm run build`)

400/400 questions/solutions, 32 figures, 3,174 math expressions, no broken links, duplicate IDs, math overflow, or raw markup. Contents page numbers use real PDF numbers (3-pass stabilisation, inherited protocol).

### 2. PDF audit (`inspect-pdf.py`)

109 pages, 835 links, 303 bookmarks, all reciprocal question↔solution destinations valid, no raw markup, no text outside pages.

### 3. Diagram audit (`review-layout.py`)

21 diagram pages, 32 distinct figure numbers, ink 0.060–0.119 (after cross-check redraws), all inside margins, vector content present, 7 contact sheets; issues: none. Author visually inspected Chapters 1 and 16 diagram pages at full size plus automated audits of all 21 pages. Cross-checker subsequently inspected **all 21 diagram pages full-size** (§6); several figures remain schematic (isometry icons, tensor grids, affine/projective band diagram) with captions carrying the precise claims, now worded to match what is drawn.

### 4. Mathematical checks (`qc-mathematics.py`)

310 assertions (211 structural, 99 computational), `failures: []`. Computational coverage uses exact SymPy arithmetic: coordinate solves, similarity products (both directions exercised), dual-basis evaluations, quadratic-form identities, Fourier coefficient, adjoint conjugation, least-squares normal-equation data, characteristic polynomials, Cayley–Hamilton on examples (labelled verification, not proof), orthogonal diagonalisation, Jordan/shear powers, tensor coefficient matrices and the Kronecker-determinant numeric check, homogeneous substitution, rotation centre solve. 83 of 400 labels have direct computational assertions; the rest are structural/conceptual and rest on manual review. The suite does not verify prose.

### 5. Author-stage portable suite (`verification/`)

52 independent checks (expected values derived from question statements) + 104 figure checks, all passing, evidence in `verification/evidence/`. Caught no additional book errors beyond QC's catches (1.R1, §4 similarity direction — the latter found by re-derivation during drafting and then locked by QC product checks in both directions).

## Manual findings fixed during production

- 1.R1 solution \((2,3)\to(2,1)\) (QC solve caught it; re-verified by substitution).
- Chapter 4 similarity formula direction corrected with full recomputation (see `verification/REVIEW.md`).
- Chapter 12 Schur/triangularisation induction rewritten (restriction vs compression).
- Unclosed math delimiter (Ch. 6 heading) and unclosed `\boxed{` (4.R1) fixed; display-math blank lines applied globally pre-build.
- Several questions rewritten where the premise was flawed (7.17-style traps removed; 13.19, 14.R3, 16.18 cleaned).

## Reproducibility and environment

- Node v24.18.0; Chrome via `playwright-core`; KaTeX 0.16.x, markdown-it 14.x (`package-lock.json`).
- Python venv (`.venv`, ignored locally, currently a symlink to the shared build venv in this workspace) with SymPy/PyMuPDF (`requirements.txt`); recreate for a clean checkout.
- `.venv/`, `node_modules/`, `advanced-linear-algebra.html`, `review/`, JSON audits ignored by `.gitignore`.

### 6. Independent cross-check (Worker B, separate pass)

Reviewer recomputed answers from the question statements (107 assertions, 96 distinct labels of which 66 were not in the author QC set; portable copy `verification/crosscheck-vol-12-math-checks.py`, evidence `verification/evidence/crosscheck-vol-12-mathematics.json`; reviewer copy `production-review/audits/vol-12-math-checks.py`), inspected all 21 diagram pages full-size, and re-ran the author suites after corrections. Union coverage (a label counts if any author-QC or cross-check check name begins with it): **149/400 labels** with at least one direct computational assertion; the remaining 251 are conceptual/proof/classification items read by both workers. Corrections applied and logged in `production-review/findings/vol-12-review.md`: Ch. 3 transition formula, Exercises 4.08/5.14/8.07/14.17/15.20/16.18, §8.1 existence formula, §16.2–16.3 classifications, and diagram redraws Figs. 3.1, 6.1, 6.2, 7.1, 8.2, 9.1, 11.1, 13.1, 13.2, 15.1–15.2, 16.1–16.2. PDF rebuilt (109 pages, 835 links, 303 bookmarks; independent PDF audit 0 errors).

## Known limitations

- Labelled without proof (hypotheses stated): Steinitz exchange details, rank–nullity extension step, Sylvester uniqueness details, Cayley–Hamilton (general), squarefree-minimal \(\iff\) diagonalisable direction, normal spectral theorem, Jordan theorem, rational canonical form, tensor existence/basis-independence details, conic/quadric/isometry classifications, SVD existence.
- Computational coverage: author QC 83/400 labels, verification 52 checks, cross-check 107 checks; union 149/400 (see §6 for the counting method). Manual reading by both workers covers the rest; no suite proves prose or general theorems.
- Length below nominal target (see inventory note).
- Visual review: author selected pages + full automated diagram audit; cross-checker all 21 diagram pages full-size before and after corrections.
- Same-model, separate-worker review (Worker A author, Worker B cross-check), not external peer review. Release pending coordinator decision.
