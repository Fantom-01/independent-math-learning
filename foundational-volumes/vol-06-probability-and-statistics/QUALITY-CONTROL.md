# Volume 6 — quality-control record

**Probability and Statistics** · First study edition, 2026  
**110 PDF pages · 16 chapters · 38 teaching diagrams · 400 indexed questions**

This edition was produced by delegated free models under the repository's delegation brief: an early draft came from a DeepSeek worker, and the volume was completed, corrected, built, and checked by SubQ Savant 1.4 Free. It has not been independently peer-reviewed, classroom-tested, or reviewed by a separate worker yet. Exact computation, editorial review, and visual checks reduce errors; they do not establish that every printed sentence is infallible.

## Structure and continuity

- Prerequisites are the data/visual material of Volume 3, counting and algebra from Volumes 1–3, and proof language from Volume 4. No calculus or programming experience is assumed.
- Data and sampling precede distributions; probability precedes random variables; discrete and continuous models precede sampling distributions and inference; estimation precedes testing; association precedes design and causation.
- Every chapter has a starting point, destination, readiness check, worked explanations, guided practice, summary, and the six agreed independent-exercise categories.
- **48 readiness questions + 32 guided questions + 320 independent exercises = 400 indexed questions.** Multipart questions count as one label.
- Every question has a matching solution; all solutions appear after the chapters and reference.
- Cover, clickable contents with actual page numbers, study guidance, notation/glossary reference with normal and t tables, bookmarks, and reciprocal question/solution navigation are included.
- All 38 teaching diagrams and the cover artwork are original generated SVG; no external visual assets or licences are required.

## Computational mathematical checks

`npm run check:math` passes **883 assertions**, recorded in `mathematics-audit.json`:

- **243 indexed assertions covering 201 distinct question labels.** These recompute selected means, medians, quartiles, variances, probability rules, conditional and Bayes calculations, urn draws, expectations, variances, binomial/geometric/Poisson/hypergeometric probabilities, z-scores, normal tail areas, standard errors, confidence intervals, test statistics, two-proportion calculations, chi-square values, correlation/regression fits and residuals, and design counts.
- **378 further reference-table assertions** verifying every entry of the supplied standard normal table (350 entries) and the t critical values against independent numerical evaluation at the precision actually printed: normal entries as integer ten-thousandths (the fourth decimal exactly), t values at their printed number of decimals. This check now fails the eleven normal-table entries that were one digit high at z = 3.17, 3.21, 3.25, 3.26, 3.29–3.32 and 3.36–3.38 and that the earlier 1.5e-4 tolerance let through (they were corrected in `reference.md`). Also covers the selected z critical values and empirical-rule percentages.
- **261 structural assertions** covering chapter count and filenames, label matching and uniqueness, chapter membership, exactly 3 readiness/2 guided/20 numeric labels per chapter, required teaching sections, balanced inline and display mathematical delimiters, closed figure blocks, and that every used figure is defined in `figures.mjs`.

These counts refer to assertions, not automatically verified complete solutions. Multiple assertions may concern one question, and the normal/t values are checked numerically while the volume itself treats them as supplied table values. Conceptual answers and prose explanations were reviewed editorially, not by a theorem prover.

SHA-256 hashes of all sixteen chapter files are recorded in the mathematical audit.

## Independent review (separate SubQ worker)

Reviewer: **SubQ Savant 1.4 Free**, separate worker and review pass. Full record: `production-review/findings/vol-06-review.md`.

- **Verdict:** acceptable-with-minor-fixes after correction.
- **Independent mathematics:** 672 checks, every normal-table entry (350) and t-table value re-derived with `math.erfc` and the incomplete beta function, not the author's wrappers. Intake found **11 wrong normal-table entries** (z = 3.17, 3.21, 3.25, 3.26, 3.29–3.32, 3.36–3.38 were each one digit high), confirmed with 50-digit arithmetic. The author's table check used a 1.5e-4 tolerance, too loose to catch a 5e-5 rounding error. After correction: **672/672 pass**.
- **Diagram findings corrected in `figures.mjs`:** uniform density drawn at 4× its stated height; empirical-rule tails shaded 1σ–3σ but labelled 13.5%; normal-approximation bars misaligned under the curve and not a binomial pmf; density curve not normalised to area 1; CLT sketch's sampling distribution off the population mean; residual sketch's reference line not at zero. Pages 44, 45, 47, 50 and 68 were re-rendered and inspected after the corrections.
- **PDF/layout:** the reviewer's `audit_pdf.py` reports 0 errors and 0 warnings: 110 pages, 364 bookmarks, 835 links, 400/400 question and solution destinations, 35/35 contents rows matched.
- **Table and diagram hardening:** the author's table checks were tightened to the printed precision (they now fail the eleven original one-digit errors), six tautological checks were replaced with real computations, and `verification/check-figures.mjs` adds 17 regression checks over the corrected diagrams (density areas, band labels, binomial alignment, CLT moments, residual reference line).
- **V6-006 clarification:** the original population curve was a *shifted* exponential (support \(v\ge1\), scale 1.5), so its mean was \(1+1.5=2.5\) and its SD was \(1.5\); an unshifted exponential has mean equal to SD. The narrow curve was \(N(4.5,0.55)\), matching neither \(\mu=2.5\) nor \(\sigma/\sqrt{25}=0.3\). The corrected figure uses an unshifted exponential with rate \(1/4.5\) (mean = SD = 4.5) and the exact \(N(4.5,0.9)\) for \(n=25\); the caption now states these assumptions explicitly.
- **Source audit:** 0 errors; 3 warnings, all "terse solution" heuristics for one-line readiness items.
- **Scope limit:** this is a separate-worker SubQ review, not external peer review.

## Editorial mathematical review

The review checked especially:

- Cases, variables, and metadata; categorical versus quantitative; nominal versus ordinal; explanatory versus response; sampling frames and the difference between probability and non-probability samples.
- Bar chart versus histogram, bin-width effects, truncated axes, and the difference between a count and a density.
- Mean versus median under skew, quartile conventions (median of halves), sample versus population variance denominators, IQR fences, z-scores, and units under linear transformations.
- Equally likely outcomes versus non-uniform dice, permutations versus combinations, complement and inclusion–exclusion rules, and independence assumed versus dependence from sampling without replacement.
- Conditional probability as restricting the sample space, the multiplication rule, total probability, Bayes' rule, natural frequencies, base-rate effects, and the distinction between mutually exclusive and independent events.
- Random variables as functions, expectation as a weighted long-run mean, linearity without independence, variance as squared spread, variance of sums and differences (adding, not subtracting, variances), covariance, and correlation.
- Bernoulli, binomial, and geometric conditions; fixed n versus waiting time; cumulative versus point probabilities; memorylessness as a model consequence; clustering reducing effective sample size.
- Poisson rate-per-interval, mean equals variance, overdispersion, hypergeometric finite-population correction, negative binomial, multinomial, and model choice by mechanism.
- Density as height and probability as area; exact-point probability zero for continuous variables; uniform and normal models; standardisation and inverse standardisation; continuity correction; QQ-plot interpretation; and normal models assigning mass outside the possible range.
- Sampling distributions as distributions of statistics; standard errors for means and proportions; the central limit theorem as a statement about statistics with independence and finite variance; \(n\ge30\) as a convention, not a theorem; finite-population correction and clustering; bootstrap limitations.
- Estimator versus estimate, unbiasedness, efficiency, mean squared error, t versus z, margin of error, sample-size formulas rounded up, and coverage as a property of the procedure rather than a posterior probability for a fixed parameter.
- Null and alternative hypotheses, test statistics, tail-area p-values, the p-value not being the probability that the null is true, Type I/II errors, power, multiplicity, and the duality between two-sided tests and confidence intervals.
- Risk difference, relative risk, odds ratio, pooled versus unpooled standard errors, chi-square expected counts and degrees of freedom, paired categorical data, ANOVA's omnibus null, Simpson's paradox, and confounding.
- Correlation as linear association, least-squares slope and intercept, residuals, \(R^2\), prediction versus confidence intervals, extrapolation, leverage and influence, lurking variables, and regression to the mean.
- Potential outcomes, random assignment versus random sampling, control/placebo/blinding, blocking/pairing/factorial designs, intention-to-treat, attrition, internal and external validity, and assumptions of natural experiments.
- Monte Carlo error and seeds, exact versus simulated versus empirical evidence, exploratory versus confirmatory analysis, p-hacking, publication and selective reporting, frequentist versus Bayesian interpretations, prior sensitivity, algorithmic bias, privacy, missing-data mechanisms, and causal-claim auditing.

### Explicit proof-status boundaries

- Normal probabilities and critical values are supplied table values. Their derivation by integration is deferred to Volume 7; the table entries themselves are numerically checked.
- The central limit theorem is stated and used, not proved.
- Large-sample approximations for proportions, chi-square, and the t interval are stated with their conditions and used without full derivations.
- Simulation results are demonstrations under stated models, not proofs of theorems or evidence that a model describes reality.
- Numerical computations are done in floating point; exact fractions are retained where they clarify structure.

The volume does not claim to be a graduate mathematical statistics treatment, a complete measure-theoretic probability course, or a formal proof certification.

## Build and PDF checks

`npm run build` passes:

- **400 question labels and 400 solution labels**.
- **1,588 rendered mathematical expressions** and **38 figures**.
- No broken HTML fragment links, duplicate IDs, detected display-math overflow, raw fraction commands, or leftover bold markup.
- Contents pagination stabilises before the final PDF is accepted.

`inspect-pdf.py` passes on the final PDF:

- **110 pages · 835 links · 364 bookmarks**.
- Every question and solution has a valid named destination containing the expected label.
- For each question, an outbound solution link exists on its actual PDF page; a corresponding return link exists on the solution page.
- No detected raw figure markup, replacement characters, or text spans outside page boundaries.

The link audit checks PDF annotations and destinations. It is not a simulation of every PDF reader.

## Visual review

- Contact sheets of the complete book were reviewed for pagination, unexpected blank pages, formula/table layout, and solution continuity.
- Selected full-size pages were reviewed, including chapter openings, diagram pages, and reference-table pages.
- All diagram pages are exported by `review-layout.py` for further inspection.
- Diagrams use consistent scales within each chart type; schematic diagrams are explicitly framed as schematic by their captions. The reviewer still found and corrected six quantitatively misleading diagrams (see the independent-review section); the lesson is that geometry checks do not establish diagram truthfulness.
- Layout corrections included inserting guided-practice sections in every chapter, fixing a figure-block fence, and repairing math text damaged by escaped Python string literals.
- Chapters and chapter-specific answer groups begin on fresh pages. Their final pages may intentionally contain white space.
- No teaching material was deleted to force a target page count.

## Reproducibility and files

Editable chapter sources, the combined manuscript, HTML companion, SVG generator, stylesheet, build scripts, package lock, Python requirements, JSON audits, and visual-review exports are retained locally. See `README.md` for commands.

No additional agents were spawned by the author, and no commits or pushes were made. Later volumes and the root roadmap were not edited. The separate reviewer owned `production-review/` and documented the corrections above; its audit is in that directory.
