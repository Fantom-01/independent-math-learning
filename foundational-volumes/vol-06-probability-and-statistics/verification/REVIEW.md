# Volume 6 · independent review

**Volume:** 6 · Probability and Statistics
**Reviewer:** SubQ Savant 1.4 Free, separate worker/pass (not a different model family, not external peer review)
**Author worker:** SubQ Savant 1.4 Free (delegated author role)
**Intake date:** 2026-12-06
**Handoff status file:** `foundational-volumes/vol-06-probability-and-statistics/PRODUCTION-STATUS.md`
**Artifacts reviewed:** PDF (110 pages), all 16 chapter sources, front matter, reference, figure generator, author QC script and audit, rendered contact sheets for every page, substantive diagram pages at full size.

## Verdict

**Fix-major (diagram truthfulness) → acceptable-with-minor-fixes after correction.** The exercise mathematics is sound: 672 independent checks passed after the 11 normal-table digits were corrected (they were genuinely wrong, verified with 50-digit arithmetic). Several teaching diagrams were numerically inconsistent with their own captions; all confirmed ones are corrected below.

## Intake and post-correction hashes

- Intake `probability-and-statistics.pdf` SHA-256: `3dc9ed6d0ae43ca5a1840f27b0921ecbd98ef4b8b8540e4462f0993f98eeba21`
- Post-correction `probability-and-statistics.pdf` SHA-256: `dc8f4f54cdba61b153daac122ee47c5724ac309b1c2c3f0695eca6dce9bf4ebe`
- Post-correction combined chapter-tree SHA-256: `010c6b3f06bcd9fd2dc692e3abcaef7418e9e32517ceab0fcae0f50588cc0b1e`
- Per-chapter hashes: `foundational-volumes/vol-06-probability-and-statistics/mathematics-audit.json` (author) and the reviewer's audit JSON.

## Reproduced counts

| Quantity | Author claims | Reviewer measured | Method |
|---|---:|---:|---|
| Chapters | 16 | 16 | source audit |
| Indexed questions | 400 | 400 | source audit, PDF destinations |
| Solutions | 400 | 400 | source audit, PDF destinations |
| Figures | 38 | 38 (33 pages) | figure blocks, PDF captions |
| PDF pages | 110 | 110 | `audit_pdf.py` |
| Bookmarks / links | 364 / 835 | 364 / 835 | `audit_pdf.py` |
| Contents rows matched | 35 | 35 / 35 | `audit_pdf.py` |

## Independent mathematical check coverage

- Check script: `production-review/audits/vol-06-math-checks.py`
- Machine-readable results: `production-review/audits/vol-06-mathematics-independent.json`
- **672 checks, 661 passed, 11 failed at intake**; every failure was one of the normal-table entries in V6-001. After correction: **672/672 pass**, including all 350 normal-table entries and all 17 t-table values.
- Checks were derived from the question statements, covering readiness and guided questions and all computable independent answers, and every entry of the supplied normal and t tables was re-derived with `math.erfc` and the incomplete beta function (not the author's scipy.stats wrappers).
- The author's suite checks only 201 of 400 labels, with several tautological checks; it is not quoted as coverage.

## Findings

| ID | Severity | Location | Expected | Actual | Evidence | Proposed correction |
|---|---|---|---|---|---|---|
| V6-001 | minor (table accuracy) | `reference.md` normal table, z = 3.17, 3.21, 3.25, 3.26, 3.29, 3.30, 3.31, 3.32, 3.36, 3.37, 3.38 | .9992, .9993, .9994, .9994, .9995, .9995, .9995, .9995, .9996, .9996, .9996 | .9993, .9994, .9995, .9995, .9996, .9996, .9996, .9996, .9997, .9997, .9997 | mpmath at 50 digits (e.g. Φ(3.17) = 0.9992378053…); the author's check used a 1.5e-4 tolerance, which cannot catch a 5e-5 last-digit error | Correct the 11 entries |
| V6-002 | major (diagram) | Figure 9.1 uniform density (page 45) | Height 1/8 = 0.125, total area 1 (as its own caption states) | Bar drawn at height 0.5 on a 0–0.6 axis; visual area 4 | SVG source `figures.mjs` `uniform-density`; page image 45 | Draw height 0.125 with a suitable axis |
| V6-003 | major (diagram) | Figure 9.2 empirical rule (page 45) | 13.5% labels the 1σ–2σ bands | Shaded bands run 1σ–3σ (15.7% each) but are labelled 13.5% | exact normal area Φ(3)−Φ(1) = 0.1573; page image 45 | Split bands 68 / 13.5 / 2.35 or relabel honestly |
| V6-004 | major (diagram) | Figure 9.4 normal approximation (page 47) | Binomial(100, 0.5) bars centred on 50, aligned under the normal curve | 12 bars occupy x = 0–60 while the curve is centred at 50; bar heights sum to 0.27, not 1 | SVG source; page image 47 | Plot the real binomial pmf at k = 35…65 |
| V6-005 | minor (diagram) | Figure 9.0 density area (page 44) | A density integrates to 1 | Drawn sine curve integrates to 4/π ≈ 1.273 | SymPy integral over [1, 9] | Normalise the curve to area 1 |
| V6-006 | minor (diagram) | Figure 10.x CLT sketch (page 50) | The sampling distribution of the mean must be centred at the population mean with SD σ/√n | The narrow curve was N(4.5, 0.55), while the population (a shifted exponential on v≥1 with scale 1.5) had mean 1+1.5 = 2.5 and SD 1.5, so it matched neither μ nor σ/√25 = 0.3 | exponential density: shift changes the mean, not the SD (an unshifted exponential has mean = SD); source and page image | Use an unshifted exponential with mean = SD = 4.5 and N(4.5, 0.9) for n = 25; state the model in the caption |
| V6-007 | minor (diagram) | Figure 14.x residual plot (page 68) | Reference line at residual 0; residuals from a least-squares fit sum to 0 | Dashed line drawn at y = 1.2 on a 0–2.4 axis; all eight residuals positive | SVG source; page image 68 | Re-centre the residuals and the reference line, or relabel |

Severity: blocker / major / minor / nit. No blocker was found in the exercise mathematics.

## Assumptions, domains, and proof status

- Quartile convention (median of halves) is stated in front matter and used consistently, including in 3.06–3.09.
- Sample vs population variance denominators are stated and used correctly.
- Confidence intervals are consistently interpreted as repeated-sample coverage, never as posterior probability; 11.09 and 11.20 make the distinction explicitly.
- p-values are correctly defined and not inverted; 12.11 corrects the posterior misreading.
- CLT, t, chi-square and large-sample conditions are stated as conditions and used without full proof, as the volume says.
- Independence/dependence distinctions (with vs without replacement, 5.16 pairwise vs mutual independence) are correct.

## Diagrams, layout, contents, and navigation

- `audit_pdf.py`: 0 errors, 0 warnings; 110 pages, 364 bookmarks, 835 links, 400/400 question and solution destinations, 35/35 contents rows matched.
- Source audit: 0 errors, 3 warnings (terse readiness solutions).
- Visual pass: all 7 contact sheets inspected; pages 44, 45, 47 and 50 at full size. Layout is consistent; no overflow or blank pages were seen. The diagram problems listed above are mathematical, not geometric.
- 38 figure blocks are defined and used exactly once each in `figures.mjs`; no orphan figure.

## Licensing, author roles, and QC claims

- Author and reviewer are both SubQ Savant 1.4 Free; independence is a separate worker and pass.
- The volume's QC says all normal/t entries were numerically checked. That is true only at a tolerance too loose to detect last-digit rounding errors; the 11 wrong entries passed. The claim should be tightened.

## What could not be checked

- Every prose explanation and every conceptual answer was read rather than machine-proved; no incorrect exercise answer was found.
- The residual-plot and confidence-width sketches are qualitative; V6-007 records the residual issue.

## Hardening pass (coordinator follow-up)

- The author's table checks now compare at the precision printed: normal entries as integer ten-thousandths, t values at their printed number of decimals. The eleven original one-digit errors fail under the tightened check (verified by replaying the old values), and the corrected table passes 350/350.
- Six tautological checks in the author's suite were replaced by real computations (5.06 by enumerating outcomes; 6.03 and 8.R2 by deriving the SD from the variance; 6.16 by the Bernoulli pmf; 9.G1 and 9.01 by the total-area invariant). An AST scan finds no identical-argument checks left.
- `verification/check-figures.mjs` adds 17 regression checks over the corrected diagrams; it re-derives the drawn values in data coordinates and would fail if any recorded defect were reintroduced.
- The independent suite, helper, figure regression, saved evidence and this review are now inside the volume under `verification/`; they do not depend on `production-review/` or on any author folder.

## Correction log

| Finding | Change applied | Files | Re-check evidence | Date |
|---|---|---|---|---|
| V6-001 | 11 normal-table entries corrected | `reference.md` | Independent table check 350/350; author QC re-run (882 assertions) | 2026-12-06 |
| V6-002 | Uniform density drawn at height 1/8 | `figures.mjs` | Rebuild; page 45 inspected | 2026-12-06 |
| V6-003 | Empirical-rule bands split 68 / 13.5 / 2.35 | `figures.mjs` | Rebuild; page 45 inspected | 2026-12-06 |
| V6-004 | Real binomial pmf aligned under the normal curve | `figures.mjs` | Rebuild; page 47 inspected | 2026-12-06 |
| V6-005 | Sine density normalised to area 1 | `figures.mjs` | Rebuild; math checked (area = 1) | 2026-12-06 |
| V6-006 | Sampling distribution centred at the population mean, SE = σ/√n | `figures.mjs` | Rebuild; page 50 inspected | 2026-12-06 |
| V6-007 | Residual plot re-centred on zero with a zero reference line | `figures.mjs` | Rebuild; page 68 inspected | 2026-12-06 |
