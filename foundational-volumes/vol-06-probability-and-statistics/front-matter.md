# Probability and Statistics

**Volume 6 · Mathematics for Independent Learners**

## How to use this book

Probability and statistics are often taught as two lists: formulas for coins and recipes for tests. That division hides the subject. Probability builds a model of uncertainty; statistics uses data to choose, check, and qualify such a model. Neither is a collection of answers that can be looked up without judgement.

This volume develops both, slowly enough to keep the logic visible. You will meet data before distributions, distributions before inference, and inference before the larger claims people make from it. Computing appears throughout as a way to simulate a model, not as a substitute for understanding it.

### Prerequisites

Use arithmetic, fractions, decimals, percentages, signed numbers, and elementary algebra from Volumes 1–2; coordinates, graphs, and functions from Volume 3; and the language of sets, functions, proof, and counterexample from Volume 4. In particular, be comfortable with:

- rearranging a simple formula and substituting values;
- reading a graph and identifying its axes and units;
- working with fractions and rounding sensibly;
- using set notation such as \(A\cap B\), \(A\cup B\), and complement;
- distinguishing a statement from its converse, and an example from a proof.

Calculus is **not** required. Continuous distributions are introduced through area and density, with the normal probabilities supplied in a table or computed by a marked numerical routine. Chapters do not require derivatives or integrals. Programming experience is not assumed either: short code fragments explain the model first, and every simulation can be reproduced by hand or with a spreadsheet.

### The route through the book

- **Chapters 1–3:** data, variables, sampling, visual summaries, centre, position, and spread.
- **Chapters 4–5:** counting, probability axioms, conditional probability, independence, and Bayes.
- **Chapters 6–8:** random variables, expectation, variance, and the main discrete models.
- **Chapter 9:** continuous models, density, and the normal distribution without calculus.
- **Chapters 10–12:** sampling distributions, the central limit theorem, estimation, confidence intervals, hypothesis tests, p-values, errors, and power.
- **Chapters 13–14:** comparing groups, categorical association, correlation, regression, and prediction.
- **Chapters 15–16:** experimental design, causal reasoning, responsible inference, simulation, and reproducibility.

The order is progressive: later chapters use earlier vocabulary. A chapter's readiness check names the immediate prerequisites. If a check is difficult, review the referenced material before continuing; the chapter will not quietly repair a missing foundation.

### How to study

Read a worked example with a pencil. Before each step, ask what quantity is being described, what model or assumption licenses the calculation, and what the result would mean in the original units.

For a probability calculation:

1. Define the sample space and the event.
2. State whether outcomes are equally likely, independent, or conditionally related.
3. Compute, then check that the probability lies between 0 and 1.
4. Ask whether the model's conditions actually hold.

For a statistical calculation:

1. Identify the population, parameter, sample, and statistic.
2. Check the study design and the sampling mechanism.
3. State the model and its assumptions.
4. Compute the estimate and its uncertainty.
5. Separate statistical significance from practical importance.
6. Ask what conclusion the design can support, and what it cannot.

An answer without its assumptions is incomplete. A number produced by software is not automatically a measurement of reality.

### Questions, solutions, and navigation

Every chapter has three readiness questions, two guided questions, and twenty independent exercises. That is **400 indexed questions**. A multipart question counts as one label.

- **4.R1** is a readiness check.
- **4.G1** is guided practice.
- **4.12** is Independent Exercise 12 of Chapter 4.

Every question links to a complete solution at the back of the book; every solution links back. The contents gives actual PDF page numbers, and the PDF sidebar contains chapter and section bookmarks.

Try a question before reading its solution. Afterwards, reconstruct the reasoning without copying it. A different correct method is welcome; an unexplained final number is not equivalent to an explanation.

### Conventions

- A **population** is the complete set about which we want to learn; a **sample** is the part we observe. A **parameter** is a population quantity, usually unknown; a **statistic** is computed from a sample.
- Capital letters such as \(X\) denote random variables; lowercase letters such as \(x\) denote observed values. \(\bar x\) is a sample mean and \(\mu\) a population mean.
- Probabilities lie in \([0,1]\). Percentages are probabilities multiplied by 100 and are labelled as percentages.
- A **sample variance** uses denominator \(n-1\):

  \[
  s^2=\frac{1}{n-1}\sum_{i=1}^n (x_i-\bar x)^2.
  \]

  A **population variance** uses denominator \(N\). The denominator is part of the definition, not a cosmetic choice. Chapter 3 explains the reason for the distinction; later chapters state which one is in use.
- **Quartiles.** This book uses the median-of-halves convention. Sort the data and find the median. If \(n\) is odd, exclude the median value from both halves; if \(n\) is even, split the ordered data into two equal halves. \(Q_1\) is the median of the lower half and \(Q_3\) the median of the upper half. Other software uses interpolating definitions and may report slightly different quartiles; always state the convention when it matters. The median itself is the middle value, or the average of the two middle values.
- **Percentiles** other than quartiles use the nearest-rank convention: the \(p\)th percentile is the smallest ordered value whose position is at least \(p\%\) of the way through the list. The convention is named whenever a question depends on it.
- **Standard deviation** is the nonnegative square root of variance and carries the same units as the data. Variance carries squared units.
- **Independent versus mutually exclusive.** Mutually exclusive events cannot occur together: \(P(A\cap B)=0\). Independent events satisfy \(P(A\cap B)=P(A)P(B)\). They are different conditions. With positive probabilities, mutually exclusive events are not independent.
- **Confidence intervals.** A 95% confidence interval is a procedure with approximately 95% coverage over repeated samples. After the data are observed, the interval is fixed; the statement is about the procedure, not a 95% probability that a fixed parameter lies inside this particular interval.
- **P-values.** A p-value is calculated assuming a null hypothesis and a statistical model. It is the probability, in the direction of the alternative, of data at least as extreme as those observed. It is not the probability that the null hypothesis is true.
- Exact fractions are retained where they clarify structure. Decimal answers are rounded and the rounding is indicated. A supplied table value is marked as supplied; it is not derived from calculus in this volume.
- Simulated examples use fixed seeds and state the number of repetitions. Simulation output is an estimate with its own Monte Carlo uncertainty, not a proof.

### Computing and numerical work

Short Python-like fragments use only elementary operations. For example,

```python
import random
random.seed(2026)
count = 0
for _ in range(10_000):
    if random.random() < 0.3:
        count += 1
count / 10_000
```

estimates a Bernoulli probability by repeating a synthetic experiment. The seed makes the run reproducible; it does not make the estimate exact. Increasing the number of repetitions reduces Monte Carlo error, but it cannot repair a wrong model.

Chapter 16 develops the discipline: separate code from data, record versions and seeds, report uncertainty, check assumptions, and never present a selected subset of analyses as if it were the whole plan. The code in this book is for learning. Production analyses need testing, privacy protection, and domain review.

### What this volume does—and does not—promise

This is a substantial first course in probability and statistical reasoning. It develops the standard foundation for later work in statistics, machine learning, economics, biology, social science, and data engineering.

It does **not** claim to be a complete mathematical statistics course. It states some results—such as the central limit theorem, general coverage of large-sample intervals, and the chi-square null distribution—with conditions and explanation rather than full proof. It introduces the normal distribution through supplied probabilities and density areas rather than integration. It does not cover measure theory, martingales, advanced Bayesian computation, or the full theory of optimal estimation.

The aim is independent judgement: know what a calculation means, which conditions justify it, how uncertain the answer is, and what the evidence can and cannot support.
