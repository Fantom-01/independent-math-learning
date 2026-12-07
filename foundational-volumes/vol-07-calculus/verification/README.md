# Volume 7 verification record

Portable, self-contained evidence for the independent review of Volume 7.
`REVIEW.md` is the human-readable review; this directory holds the executable checks.

| File | Purpose |
|---|---|
| `vol-07-math-checks.py` | Independent recomputation of the recorded answers (462 checks over 375 labels) |
| `mathkit.py` | Small exact-check helper imported by the script (no external dependency) |
| `evidence/vol-07-mathematics-independent.json` | Saved machine-readable results |
| `REVIEW.md` | Full review record and correction log |

## Run

```sh
cd foundational-volumes/vol-07-calculus
.venv/bin/python verification/vol-07-math-checks.py
```

Any Python 3 with SymPy works; the volume's `.venv` already has it. The script
writes fresh evidence to `verification/evidence/` and prints a one-line summary.
It runs every check (failures are recorded, not aborted) so the JSON shows the
complete picture.

## Coverage and limits

- 462 checks across 375 of the 400 question labels. The other 25 labels are
  prose/proof/interpretation items and were checked by hand; they are listed in
  `REVIEW.md`.
- The checks derive each expected value from the question statement and compare
  it with the value printed in the book. This is a substantial sample plus the
  full reference tables, not a prose verifier and not a formal proof checker.
