# Volume 6 · Probability and Statistics

Sixth foundation volume in **Mathematics for Independent Learners**.

## Reading files

- `probability-and-statistics.pdf` — primary reading edition with clickable contents and reciprocal question/solution links.
- `probability-and-statistics.html` — linked HTML companion, generated locally by the build and not committed.
- `complete-manuscript.md` — combined editable manuscript, with all solutions at the end.
- `chapters/` — authoritative chapter sources; each contains a `<!-- SOLUTIONS -->` separator for production.
- `QUALITY-CONTROL.md` — checking record and limitations.

Prerequisites: data handling and visual summaries from Volume 3, counting, functions and elementary algebra from Volumes 1–3, and the proof language of Volume 4. Neither calculus nor programming experience is required. Continuous probability is developed through density and area, with normal probabilities supplied in a table; the calculus derivation is Volume 7's subject.

## Chapter sequence

1. Data, Variables, and Sampling
2. Distributions and Visual Summaries
3. Centre, Position, and Spread
4. Counting and Probability Foundations
5. Conditional Probability, Independence, and Bayes
6. Random Variables, Expectation, and Variance
7. Bernoulli, Binomial, and Geometric Models
8. Poisson, Hypergeometric, and Other Discrete Models
9. Continuous Models and the Normal Distribution
10. Sampling Distributions and the Central Limit Theorem
11. Estimation and Confidence Intervals
12. Hypothesis Tests, p-values, and Errors
13. Comparing Groups and Categorical Association
14. Correlation, Regression, and Prediction
15. Experimental Design and Causal Inference
16. Responsible Inference and Statistical Computing

Each chapter has three readiness questions, two guided questions, and twenty independent exercises: **400 indexed questions total**. Multipart questions count as one label.

Independent categories are fluency, understanding, error analysis, applications, transfer/review, and optional challenge. Answers are collected only in the final part of the built book.

The normal probabilities and critical values used are supplied table values, not derived by integration in this volume. Simulations are marked as simulations and use stated seeds and repetition counts; they illustrate a model rather than prove it true.

## Rebuild

Requirements: Node.js, Python 3, and Google Chrome.

```sh
npm ci
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
npm run check:math
npm run build
.venv/bin/python inspect-pdf.py probability-and-statistics.pdf
.venv/bin/python review-layout.py
```

`CHROME_PATH` selects another compatible Chrome executable. `PYTHON` selects an alternative Python with PyMuPDF.

- `build-book.mjs`: Markdown/KaTeX/SVG rendering, linked labels, stable PDF contents pagination, and HTML audit.
- `figures.mjs`: original explanatory diagrams and cover artwork.
- `qc-mathematics.py`: structure checks, selected exact answers, probability calculations, and normal/t reference-table values verified numerically.
- `inspect-pdf.py`: actual PDF destinations, links from the expected source pages, bookmarks, and text bounds.
- `review-layout.py`: contact sheets and full-size diagram pages for visual inspection.

Historical scaffold-creation tooling is omitted from this publication and is not needed for rebuilding.

All visual assets were generated locally. This volume was produced by delegated free models under the repository's delegation brief: an early draft was written by a DeepSeek worker, and the volume was completed, corrected, built, and checked by SubQ Savant 1.4 Free. It has not been independently reviewed yet; a separate SubQ Savant reviewer pass is the next stage.

## Licensing

Book content and original diagrams: **CC BY 4.0**. Production/checking code and stylesheets: **MIT**. See the repository's [licensing guide](../../LICENSE.md).
