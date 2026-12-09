# Volume 10 verification record

Portable, self-contained evidence for the review of Volume 10.
`REVIEW.md` is the human-readable record; this directory holds the executable checks.
This is the author-stage verification suite written during production (Worker A),
extended by the independent cross-check pass (Worker B, separate worker/pass,
same model): `crosscheck-vol-10-math-checks.py` and `crosscheck-figures10.mjs`
below, with findings in `production-review/findings/vol-10-review.md`.

| File | Purpose |
|---|---|
| `vol-10-math-checks.py` | Independent recomputation with SymPy (65 checks): symbolic partials, iterated integrals, ODE substitution, eigenvalues, Euler/RK4 recomputed from the question statements |
| `check-figures10.mjs` | Figure regression: all 32 chapter figures render real SVGs; caption-critical labels present (105 checks) |
| `mathkit.py` | Check harness (local copy, shared infrastructure; SymPy only) |
| `crosscheck-vol-10-math-checks.py` | Cross-check recomputation (92 checks, Worker B): targets labels outside author QC plus corrected items 2.20/4.15/13.17/14.20/15.20 |
| `crosscheck-figures10.mjs` | Cross-check figure regression for corrected diagrams (14 checks) |
| `evidence/vol-10-mathematics.json` | Saved mathematics results |
| `evidence/crosscheck-vol-10-mathematics.json` | Saved cross-check mathematics results |
| `evidence/figures-regression.json` | Saved figure results |
| `evidence/crosscheck-figures10.json` | Saved cross-check figure results |
| `REVIEW.md` | Author-stage review record, correction log, and cross-check addendum |

## Run

```sh
cd foundational-volumes/vol-10-multivariable-calculus-and-differential-equations
.venv/bin/python verification/vol-10-math-checks.py
node verification/check-figures10.mjs
.venv/bin/python verification/crosscheck-vol-10-math-checks.py
node verification/crosscheck-figures10.mjs
```

Any Python 3.9+ with SymPy and Node 18+ (no npm packages for the figure checker).
Both scripts rewrite their JSON evidence in `verification/evidence/`.

## Coverage and limits (honest)

- 65 mathematics checks, each deriving its expected value from the question
  statement (symbolic differentiation/integration/substitution or independent
  numerical recomputation). The author's `qc-mathematics.py` separately carries
  363 assertions (211 structural) covering 137 labels computationally.
- The cross-check adds 92 assertions over 85 labels (77 new), for a union of
  **214/400 labels** with at least one direct computational assertion in
  author QC or cross-check (a label counts if a check name begins with it).
  The remaining 186 labels (conceptual, proof-sketch, modelling) were read
  and checked manually by both workers; manual reading is not computational
  verification, and no suite proves prose or general theorems.
- Figure checks confirm rendering and caption-critical labels, not aesthetics
  or geometric truth in every line; geometric truth was verified by the
  cross-checker's full-size inspection of all 22 diagram pages in `review/`
  (see findings file), before and after the diagram corrections.
