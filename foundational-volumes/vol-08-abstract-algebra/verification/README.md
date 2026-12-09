# Volume 8 verification record

Portable, self-contained evidence for the independent review of Volume 8.
`REVIEW.md` is the human-readable review; this directory holds the executable checks.
This suite (193 checks) supersedes the author's original 39-check suite (core sound;
see `REVIEW.md`).

| File | Purpose |
|---|---|
| `vol-08-math-checks.py` | Independent recomputation by brute force (193 checks over 118 labels + whole-class checks) |
| `check-figures08.mjs` | Figure-data regression: SVG content checks (31 checks) |
| `mathkit.py`, `algebrakit.py` | Check harness + finite-structure brute-force helpers (local copies; SymPy only) |
| `evidence/vol-08-mathematics.json` | Saved mathematics results |
| `evidence/figures-regression.json` | Saved figure results |
| `REVIEW.md` | Full review record and correction log |

## Run

```sh
cd foundational-volumes/vol-08-abstract-algebra
.venv/bin/python verification/vol-08-math-checks.py
node verification/check-figures08.mjs
```

Python 3 with SymPy (the volume `.venv` has it — the author's original suite needed only
the standard library; this reviewer suite uses SymPy for polynomial/minimal-polynomial
claims) and Node 18+ (no npm packages for the figure checker).

## Coverage and limits (honest)

- 193 mathematics checks covering **118 of the 400 labels computationally**, plus
  whole-class brute-force verifications (group axioms, A₄ order-6 enumeration, coset
  partitions, Burnside by full colouring orbit enumeration, F₈ field axioms, RSA
  round-trips on all residues); 31 figure-data checks. The other labels were read and
  checked manually in the review — finite checks do not prove general theorems or prose.
- Author's `qc-mathematics.py`: 376 assertions, 113 labels by strict name count
  (6 tautology/weak checks replaced by derivations at review; 211 structural assertions
  are not mathematical verification). Assertion count ≠ solution coverage.
- Deep theorems (Sylow, Aₙ simplicity, finite abelian structure, F_{p^n} existence,
  Gauss's lemma, crystallographic restriction, CFSG shape) remain stated-not-proved
  in the book, exactly as labelled; this suite verifies instances, not those theorems.
