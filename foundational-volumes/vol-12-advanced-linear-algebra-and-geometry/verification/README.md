# Volume 12 verification record

Portable, self-contained evidence for the review of Volume 12.
`REVIEW.md` is the human-readable record; this directory holds the executable checks.
This is the author-stage verification suite written during production (Worker A),
extended by the independent cross-check pass (Worker B, separate worker/pass,
same model): `crosscheck-vol-12-math-checks.py` and `crosscheck-figures12.mjs`
below, with findings in `production-review/findings/vol-12-review.md`.

| File | Purpose |
|---|---|
| `vol-12-math-checks.py` | Independent recomputation with SymPy (52 checks): coordinate changes both directions, adjoints, least-squares residuals, eigenpairs, Cayley–Hamilton on examples, spectral diagonalisation, tensor coefficients, homogeneous substitution |
| `check-figures12.mjs` | Figure regression: all 32 chapter figures render real SVGs; caption-critical labels present (104 checks) |
| `mathkit.py` | Check harness (local copy, shared infrastructure; SymPy only) |
| `crosscheck-vol-12-math-checks.py` | Cross-check recomputation (107 checks, Worker B): targets labels outside author QC plus corrected items (Ch. 3 formula, 5.14, 8.07, Weyr dims, ellipse axes) |
| `crosscheck-figures12.mjs` | Cross-check figure regression for corrected diagrams (13 checks) |
| `evidence/vol-12-mathematics.json` | Saved mathematics results |
| `evidence/crosscheck-vol-12-mathematics.json` | Saved cross-check mathematics results |
| `evidence/figures-regression.json` | Saved figure results |
| `evidence/crosscheck-figures12.json` | Saved cross-check figure results |
| `REVIEW.md` | Author-stage review record, correction log, and cross-check addendum |

## Run

```sh
cd foundational-volumes/vol-12-advanced-linear-algebra-and-geometry
.venv/bin/python verification/vol-12-math-checks.py
node verification/check-figures12.mjs
.venv/bin/python verification/crosscheck-vol-12-math-checks.py
node verification/crosscheck-figures12.mjs
```

Any Python 3.9+ with SymPy and Node 18+ (no npm packages for the figure checker).
Both scripts rewrite their JSON evidence in `verification/evidence/`.
Note: `charpoly()` introduces its own plain symbol; the suite normalises it via the `cp()` helper (substituting free symbols to the script's `lam`) before comparison — see the helper's comment.

## Coverage and limits (honest)

- 52 mathematics checks deriving expected values from question statements
  (symbolic/exact). The author's `qc-mathematics.py` separately carries 310
  assertions (211 structural) covering 83 labels computationally.
- The cross-check adds 107 assertions over 96 labels (66 new), for a union of
  **149/400 labels** with at least one direct computational assertion in
  author QC or cross-check (a label counts if a check name begins with it).
  Remaining labels (conceptual, proof-sketch, classification statements) rest
  on manual reading by both workers. No suite proves prose, general
  theorems (Cayley–Hamilton general proof, Jordan existence — both labelled
  "stated" in the book), or modelling choices.
- Figure checks confirm rendering/labels; geometric/expository truthfulness
  was verified by the cross-checker's full-size inspection of all 21 diagram
  pages in `review/` (see findings file), before and after corrections.
