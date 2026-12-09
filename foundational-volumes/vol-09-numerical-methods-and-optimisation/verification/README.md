# Volume 9 verification record

Portable, self-contained evidence for the independent review of Volume 9.
`REVIEW.md` is the human-readable review; this directory holds the executable checks.
This suite (262 checks) supersedes the author's original 85-check stdlib suite —
see `REVIEW.md` § Hardening for the tautologies found there and in `qc-mathematics.py`.

| File | Purpose |
|---|---|
| `vol-09-math-checks.py` | Independent recomputation (262 checks over 129 labels + worked/excerpt checks), printed excerpts extracted and executed |
| `check-figures09.mjs` | Figure-data regression: SVG → data coordinates (43 checks over 9 corrected figures) |
| `mathkit.py`, `numerkit.py` | Check harness + convergence-order/quadrature helpers (local copies; SymPy only) |
| `evidence/vol-09-mathematics.json` | Saved mathematics results |
| `evidence/figures-regression.json` | Saved figure results |
| `REVIEW.md` | Full review record and correction log |

## Run

```sh
cd foundational-volumes/vol-09-numerical-methods-and-optimisation
.venv/bin/python verification/vol-09-math-checks.py
node verification/check-figures09.mjs
```

Any Python 3.9+ with SymPy (the volume `.venv` has it) and Node 18+ (no npm packages
for the figure checker). Both scripts rewrite their JSON evidence in `verification/evidence/`
and record failures rather than aborting where applicable.

## Coverage and limits (honest)

- 262 mathematics checks covering **129 of the 400 labels computationally**, plus
  worked-example/table/excerpt/failure-exhibit checks; 43 figure-data checks.
  The other **271 labels were read and checked manually** (prose/proof/conceptual) —
  all 400 labels are accounted for in `REVIEW.md`, but manual reading is not
  computational verification and neither suite proves prose or general theorems.
- Author's own `qc-mathematics.py`: 375 assertions, 95 labels counted. Pre-hardening,
  7 of those labels rested on tautological checks (now replaced by derivations);
  211 assertions are structural and are not mathematical verification.
- Convergence orders are measured empirically (iteration sequences and h-refinement
  sequences estimated appropriately, above the binary64 roundoff floor); Gauss weights
  are re-derived exactly. Finite-precision runs are evidence, never proof.
