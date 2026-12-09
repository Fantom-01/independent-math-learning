# Volume 14 verification record

Portable, self-contained checks for Volume 14 (Complex Numbers and Complex Analysis).
Author-run independent recomputation (separate code paths from
`qc-mathematics.py`); cross-check by Worker A is pending at coordinator
stage — this directory is NOT an independent review record.

| File | Purpose |
|---|---|
| `vol-14-math-checks.py` | Independent recomputation (15 checks, stdlib only) |
| `check-figures14.mjs` | Figure regression: every used id renders substantive SVG (21 figures) |
| `evidence/vol-14-mathematics.json` | Saved mathematics results |
| `evidence/figures-regression.json` | Saved figure results |

## Run

```sh
cd foundational-volumes/vol-14-complex-numbers-and-complex-analysis
.venv/bin/python verification/vol-14-math-checks.py
node verification/check-figures14.mjs
```

Python 3 standard library only for the math checker; Node 18+ with no
npm packages for the figure checker. Both rewrite JSON evidence in
`verification/evidence/`.

## Coverage and limits (honest)

- The math checker recomputes numeric claims by independent code paths;
  proof/conceptual labels rest on structural checks in
  `qc-mathematics.py` plus author prose review. Neither suite proves
  prose or general theorems stated without proof in the text.
- Figure checker confirms rendering, landmark labels, and absence of
  missing-figure placeholders; geometric faithfulness was additionally
  spot-checked visually by the author (see QUALITY-CONTROL.md).


## Cross-check addendum (Worker A, separate-worker pass)

`vol-14-crosscheck.py` (43 independent checks, SymPy where the
volume is symbolic) was added by the cross-checker; evidence in
`evidence/vol-14-crosscheck.json`. Corrective edits it accompanied
are logged in `production-review/findings/vol-14-review.md`. The author's original
suite above is unchanged in intent; coverage claims in `../QUALITY-CONTROL.md` now
include these checks. See the findings file for the correction log and residual limits.

