# Volume 6 verification record

Portable, self-contained evidence for the independent review of Volume 6.
`REVIEW.md` is the human-readable review; this directory holds the executable checks.

| File | Purpose |
|---|---|
| `vol-06-math-checks.py` | Independent recomputation of answers, all normal-table and t-table entries (672 checks) |
| `mathkit.py` | Small exact-check helper imported by the script |
| `check-figures.mjs` | Regression checks of the quantitative diagrams (17 checks) |
| `evidence/vol-06-mathematics-independent.json` | Saved mathematics results |
| `evidence/figures-regression.json` | Saved diagram results |
| `REVIEW.md` | Full review record and correction log |

## Run

```sh
cd foundational-volumes/vol-06-probability-and-statistics
.venv/bin/python verification/vol-06-math-checks.py
node verification/check-figures.mjs
```

Dependencies: Python 3 with SymPy and SciPy (the volume's `.venv` has both; the
normal/t tables are re-derived with `math.erfc` and the incomplete beta function,
not with `scipy.stats` convenience wrappers), and Node 18 or newer for the figure
regression (no npm packages needed). Both scripts rewrite their JSON evidence in
`verification/evidence/`.

## Coverage and limits

- 672 mathematics checks, including every one of the 350 normal-table entries
  and all 17 t critical values at their printed precision, plus 17 diagram
  checks. 201 of the 400 question labels have a computational check in the
  author's suite; this independent suite covers every computable answer it
  could derive and every table entry, and `REVIEW.md` records what is prose-only.
- The diagram regression imports `figures.mjs`, converts the emitted SVG back to
  data coordinates, and checks the invariants that the corrected figures must
  keep (density areas, band labels, binomial alignment, CLT moments, residual
  reference). It fails if a defect from `REVIEW.md` is reintroduced.
