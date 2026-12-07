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


---

# 1. Data, Variables, and Sampling

**Starting point:** Arithmetic, percentages, simple tables, and the idea of a set.

**Destination:** Describe a data set precisely, classify variables, distinguish a population from a sample, and recognise how a sampling method can distort a conclusion.

## Readiness check

- **1.R1:** Is “number of pets in a household” a categorical or quantitative variable? Is it discrete or continuous?
- **1.R2:** A researcher measures the mean height of 40 randomly selected students to estimate the mean height of all 3,000 students. Identify the population, sample, parameter, and statistic.
- **1.R3:** Calculate the mean of \(4,6,8,10\).

Review percentages, averages, and set notation if these are unfamiliar.

## 1.1 Cases, variables, and a data table

A data set is not just a pile of numbers. It records **cases** (also called units, individuals, or observations) and **variables** measured on those cases.

In a table, each row usually represents one case and each column one variable. A row might be a person, a school, a day, or a single computer session. The case definition matters: “average waiting time” computed per customer is not the same quantity as average waiting time computed per day.

:::figure data-table
A rectangular data table stores cases in rows and variables in columns. The column headings are part of the data definition, not decoration.
:::

A value such as `34` has no meaning until its variable, unit, and coding are known. Is 34 an age in years, a count of employees, or a code for a category? **Metadata**—variable names, units, allowed values, missing-value codes, and collection method—is part of the data. A table without metadata can be arithmetically valid and scientifically useless.

Two common data shapes deserve names:

- **Wide data:** one row per case, one column per variable. This is the usual table for a cross-sectional study.
- **Long data:** one row per case-and-measurement, with columns identifying the case, the variable, and the value. Repeated measurements are often stored this way.

The shape affects computation. Counting rows in wide data counts cases; counting rows in long data counts measurements.

## 1.2 Types of variables

A **categorical** variable records labels or groups. A **quantitative** variable records a numerical amount for which arithmetic is meaningful.

Categorical variables split into:

- **Nominal:** categories with no natural order, such as blood type, city, or treatment group.
- **Ordinal:** categories with a meaningful order but not necessarily equal spacing, such as a pain rating of mild, moderate, severe.

Quantitative variables split into:

- **Discrete:** separate values, usually counts, such as the number of children or the number of failures.
- **Continuous:** values on a continuum, at least in principle, such as height, time, or temperature.

These labels describe the variable in context, not the way it happens to be stored. A hospital record may store sex as 0/1, but the variable is categorical. A rating stored as 1–5 may be ordinal, and treating it as continuous requires an additional modelling assumption.

:::figure variable-types
Categorical and quantitative describe the values; explanatory and response describe the role in a question. The two classifications answer different questions.
:::

A variable can also play a **role** in a study:

- The **explanatory variable** is proposed as a possible input, cause, or predictor.
- The **response variable** is the outcome being studied.
- A **confounding variable** is related to both and can distort the apparent relationship.
- A **lurking variable** is an unobserved variable that may explain part of an association.

Roles are not permanent properties. Age can be explanatory in a study of blood pressure and a response in a study of diet. A well-posed question states the roles before the analysis.

### Worked example: classify before calculating

A clinic records four variables for each patient:

1. age in completed years;
2. blood type (A, B, AB, O);
3. pain score from 1 to 5;
4. number of previous visits.

Age is quantitative continuous in principle, though recorded in whole years. Blood type is nominal categorical. Pain score is ordinal categorical unless a model justifies treating the spacing as equal. Previous visits is quantitative discrete.

If the clinic asks whether older patients report higher pain scores, age is explanatory and pain score is response. The classification does not tell us whether age causes pain; it only organises the measurement.

## 1.3 Populations, samples, parameters, and statistics

The **population** is the complete set about which we want to learn. It may be concrete (all 3,000 students at a college) or hypothetical (all future runs of a manufacturing process). The **sample** is the subset we actually observe.

A **parameter** is a numerical summary of the population: the population mean \(\mu\), the population proportion \(p\), or the population standard deviation \(\sigma\). Parameters are usually unknown. A **statistic** is a numerical summary of a sample: the sample mean \(\bar x\), the sample proportion \(\hat p\), or the sample standard deviation \(s\).

The Greek/Latin convention is a useful reminder, not a law. Some books use different symbols. What matters is whether the quantity describes the whole population or only the observed sample.

A **census** attempts to measure every member of the population. It can still contain measurement error, nonresponse, and coverage problems. A sample is not automatically worse: a well-designed sample can be more accurate than a badly conducted census.

### Sampling variability

If two different random samples are drawn from the same population, their statistics usually differ. This is **sampling variability**, not necessarily a mistake. Statistical inference begins with the question: how much would a statistic vary under repeated sampling?

A **sampling distribution** is the probability distribution of a statistic over repeated samples. It is the bridge from a single observed sample to a statement with uncertainty. Chapters 10–12 develop it.

## 1.4 How samples are selected

A **simple random sample (SRS)** of size \(n\) gives every set of \(n\) distinct population members the same chance of selection. It requires a sampling frame: a list of population members from which to draw.

A **stratified sample** divides the population into groups (strata) and samples within each stratum, often in proportion to stratum size. It can guarantee representation of each group and reduce variability when strata are internally similar.

A **cluster sample** divides the population into groups (clusters), randomly selects clusters, and then observes members within selected clusters. It is useful when a complete list of individuals is unavailable but a list of groups exists. Cluster sampling usually loses precision relative to an SRS of the same size because members of a cluster may be similar.

A **systematic sample** selects every \(k\)th member from a list after a random start. It is simple to operate but can fail badly if the list has a periodic pattern matching \(k\).

:::figure sampling-methods
Simple random, stratified, and cluster samples all use randomness, but they choose different units. The label alone does not guarantee freedom from bias.
:::

A **convenience sample** selects whoever is easy to reach. A **voluntary response sample** relies on people choosing to participate. Both can produce large samples with severe bias, because the selection mechanism is related to the variables being studied.

The mode of selection matters more than the sample size for representativeness. A million self-selected responses can be less informative about a population than a carefully drawn sample of a thousand.

## 1.5 Bias in the data-collection process

**Bias** is a systematic tendency for a statistic to differ from the population quantity in a particular direction. Random variability shrinks with sample size; bias does not necessarily shrink.

Common sources:

- **Undercoverage:** some population members have no chance of selection. A telephone survey that excludes people without telephones undercovers them.
- **Nonresponse:** selected people do not respond, and responders differ from nonresponders. A 20% response rate is not automatically fatal, but it demands evidence about who is missing.
- **Voluntary response:** participation is self-selected, often attracting strongly opinionated people.
- **Response bias:** questions, interviewers, or social pressure distort answers. People may underreport sensitive behaviour.
- **Wording effects:** leading or ambiguous questions change responses.
- **Measurement bias:** the instrument systematically reads high or low.
- **Recall bias:** people remember past events selectively.

A **sampling frame** is the operational list from which the sample is drawn. The difference between the target population and the frame is a coverage error. If the frame is a list of landline numbers, the population reachable by the frame is not the whole city.

### Worked example: three failures in one survey

A city wants to estimate the proportion of residents who support a new bike lane. It posts a poll on a social-media page, offers a small discount to respondents, and reports results from 4,000 replies.

The frame is social-media users who see the post, not all residents. Participation is voluntary, so enthusiastic cyclists and opponents may be overrepresented. The discount may attract people with particular shopping habits. A large count does not repair these selection problems. A probability sample of 800 residents, with follow-up for nonresponse, would provide a more defensible estimate.

## 1.6 Observational studies and experiments

In an **observational study**, the researcher observes without assigning the explanatory variable. In an **experiment**, the researcher assigns a treatment or intervention.

Observational studies can reveal associations, but association alone does not establish causation. A randomised experiment, when ethical and feasible, supports causal claims more directly because randomisation tends to balance unobserved confounding variables across groups.

This distinction is developed in Chapter 15. For now, keep three questions separate:

1. **Who was studied?** The population and sample determine the scope of generalisation.
2. **How were they selected?** The sampling method determines selection bias and the meaning of “random.”
3. **Who received which condition?** Assignment determines whether a causal interpretation is credible.

A study can have excellent random sampling but no random assignment. It can then describe the population well while remaining unable to prove causation. Conversely, a randomised experiment in a narrow volunteer group can support a causal claim for that group while generalising poorly.

## 1.7 Data provenance and responsible description

Before calculating, write down:

- the case definition, population, and time period;
- how the sample was selected and how large it was;
- the exact wording of questions and the units of measurements;
- missingness, exclusions, and data cleaning;
- who collected the data, for what purpose, and with what consent;
- known limitations and conflicts of interest.

These are not administrative details. Changing the exclusion rule or the population definition can change the conclusion. A transparent data description lets another person reproduce the reasoning.

Data can also be personal. Aggregation is not automatically anonymisation; small groups and linked data sets can reveal individuals. Chapter 16 returns to privacy and algorithmic fairness.

### Guided practice

- **1.G1:** Classify age, blood type, pain score (1–5), and number of siblings. In a study of whether age predicts blood pressure, identify the explanatory and response variables.
- **1.G2:** A college has 1,200 students. Describe how to draw (a) a simple random sample, (b) a stratified sample by year, and (c) a cluster sample by tutorial group. State one advantage of each.

## Chapter summary

Cases are rows; variables are columns. Classify variables by type and by role. A parameter describes a population, a statistic describes a sample, and sampling variability is the variation of a statistic across samples. Random selection—simple, stratified, cluster, or systematic—is different from convenience or self-selection. Undercoverage, nonresponse, wording, and measurement can bias results in ways that a larger sample does not fix. Keep sampling, assignment, and scope distinct when interpreting a study.

## Independent exercises

### A. Fluency

- **1.01:** Classify “city of residence” as nominal, ordinal, discrete quantitative, or continuous quantitative.
- **1.02:** A satisfaction question offers “very dissatisfied, dissatisfied, neutral, satisfied, very satisfied.” Classify the variable.
- **1.03:** Classify “height in centimetres” and give its units.
- **1.04:** Classify “number of children in a household.”

### B. Understanding

- **1.05:** A table has columns `ID`, `age`, `treatment`, `outcome`. How many variables are there, and what is a case?
- **1.06:** Identify each as a parameter or a statistic: (a) the true proportion of all voters supporting a candidate is 0.62; (b) a sample of 500 voters gives 0.58.
- **1.07:** What property makes a sample a simple random sample? How does it differ from a stratified sample?

### C. Error analysis

- **1.08:** A researcher samples every 10th name on an alphabetical list. Name one way this could go wrong.
- **1.09:** A reporter surveys shoppers in a mall at noon and calls the result “representative of the city.” What is the main problem?
- **1.10:** An online poll receives 20,000 self-selected responses. Why is the large size not a cure for bias?

### D. Applications

- **1.11:** A telephone survey uses only landline numbers. What kind of coverage problem is likely?
- **1.12:** A mailed health survey has a 20% response rate. Why might the estimate be biased even if the sample was initially random?
- **1.13:** Explain how the question “Do you support the reckless new tax?” could bias responses.
- **1.14:** A researcher applies fertiliser to plots and compares growth with untreated plots. Is this an observational study or an experiment?

### E. Transfer and review

- **1.15:** Find the sample mean of \(2,4,4,9\).
- **1.16:** Find the median of \(2,4,4,9\).
- **1.17:** Design a study to compare two teaching methods for 60 volunteers. State the assignment, a comparison, and one way to reduce bias.

### F. Optional challenge

- **1.18:** A sample is selected by randomly choosing 10 classrooms and testing every student in them. Name the design, one advantage, and one reason its precision may be lower than an SRS of the same number of students.
- **1.19:** A company reports that “95% of surveyed users are satisfied,” based on responses from 300 users who clicked a pop-up after a purchase. List three distinct reasons the 95% may not estimate satisfaction for all users.
- **1.20:** A data table stores `sex = 0/1`. Explain why the storage format does not make sex a quantitative variable.



---

# 2. Distributions and Visual Summaries

**Starting point:** Tables, fractions, percentages, and coordinate axes.

**Destination:** Build and read frequency tables, histograms, bar charts, dot plots, time-series plots, and scatterplots; describe shape; and recognise a display that hides or exaggerates variation.

## Readiness check

- **2.R1:** In the list \(2,3,3,4,4,4,5\), how many times does 3 occur?
- **2.R2:** Find the range of \(3,8,5\).
- **2.R3:** Why is a bar chart usually a poor choice for the distribution of a continuous variable?

If frequency tables or axes are unfamiliar, review the relevant sections of Volume 3.

## 2.1 A distribution records values and frequencies

The **distribution** of a variable describes which values occur and how often. For a categorical variable, the natural summary is a count or proportion for each category. For a quantitative variable, the distribution also has a shape, a centre, and a spread.

A **frequency table** lists values or intervals and their counts. A **relative frequency** is a count divided by the total; a **cumulative frequency** adds counts up to a point.

### Worked example: a small frequency table

The observations

\[
2,\ 3,\ 3,\ 4,\ 4,\ 4,\ 5
\]

give the following table.

| Value | Frequency | Relative frequency | Cumulative frequency |
|---:|---:|---:|---:|
| 2 | 1 | \(1/7\approx0.143\) | 1 |
| 3 | 2 | \(2/7\approx0.286\) | 3 |
| 4 | 3 | \(3/7\approx0.429\) | 6 |
| 5 | 1 | \(1/7\approx0.143\) | 7 |

Relative frequencies should sum to 1 apart from rounding. Cumulative frequencies should end at the sample size. These are quick arithmetic checks, not proofs that the data are correct.

For a continuous variable, exact values may repeat rarely. We group them into **bins** or **class intervals**. A bin such as \(10\le x<20\) includes 10 but not 20. Consistent boundaries prevent double counting. The **bin width** is the distance between consecutive lower boundaries; for boundaries 10, 20, 30, the width is 10.

## 2.2 Bar charts and histograms are different tools

A **bar chart** displays counts or proportions for categories. The bars are separated because the categories are distinct; the order of bars may be arbitrary, unless the categories are ordinal.

A **histogram** displays a quantitative distribution. Its bars touch, because adjacent bins represent neighbouring intervals on a number line. The horizontal axis has a numerical scale and a consistent bin width. Reordering the bins would change the meaning.

:::figure bar-vs-histogram
Bar charts compare separate categories; histograms show how a quantitative variable is distributed across adjacent intervals.
:::

A **dot plot** places one dot per observation above its value. It preserves individual values and works well for small samples. A **stem-and-leaf plot** separates each value into a leading stem and a trailing digit; it is a dot plot with the original digits retained.

A **boxplot** (Chapter 3) summarises quartiles and possible outliers, but it hides gaps and multiple peaks. A **density plot** or smooth curve can show shape, but smoothing choices can create apparent features that are not in the data.

The choice of display should answer the question. To compare categories, use a bar chart. To see the shape of a quantitative distribution, use a histogram, dot plot, or stem plot. To show change over time, use a time-series plot. To show the relationship between two quantitative variables, use a scatterplot.

## 2.3 Shape: symmetry, skew, peaks, and outliers

A distribution is **symmetric** if the left and right sides are approximately mirror images. It is **skewed right** (positively skewed) if the long tail extends to the right; it is **skewed left** if the long tail extends to the left.

A **unimodal** distribution has one main peak; **bimodal** has two; **multimodal** has more than two. A **uniform** distribution has roughly equal frequencies across its range.

:::figure histogram-shapes
Shape describes the overall pattern. A single extreme value is an outlier or a feature to investigate, not by itself a “skewed distribution.”
:::

Shape affects summaries. In a right-skewed distribution, a few large values pull the mean upward, while the median stays near the middle of the bulk. In a symmetric distribution, mean and median are often close. Neither is universally “better”: the mean uses all values and has convenient algebra; the median resists extreme values.

**Outliers** are values unusually far from the bulk. They may be data errors, rare but real events, or members of a different population. Do not delete an outlier merely because it is inconvenient. Investigate its provenance, and report analyses with and without it when the choice matters.

### Worked example: reading a histogram

Suppose age at first employment has bins \(15\)–\(19\), \(20\)–\(24\), \(25\)–\(29\), \(30\)–\(34\), \(35\)–\(39\), with counts \(8,22,15,6,2\). The distribution is right-skewed: most people start in their early twenties, with a tail of older starters. The modal bin is \(20\)–\(24\).

The histogram does not tell us the exact ages. A person aged 20 and a person aged 24 are in the same bin. Reporting “the average age is 23.4” from binned data requires an assumption about where values lie inside each bin; the raw mean may differ.

## 2.4 Bin width changes the picture

There is no universal best bin width. A histogram with too few bins hides gaps, peaks, and outliers. A histogram with too many bins looks noisy and can suggest patterns that are just sampling variation.

Always report the bin width and the sample size. Two histograms with the same shape but different bin widths are not directly comparable by eye. If bins have unequal widths, the height of a bar should represent **density** (count divided by bin width), not raw count; otherwise a wide bin looks more populous simply because it is wide.

A useful routine is to try two or three reasonable bin widths. If a conclusion changes dramatically, the conclusion is fragile. If the main shape persists, it is more credible.

## 2.5 Time series and scatterplots

A **time-series plot** puts time on the horizontal axis and the measured variable on the vertical axis. Consecutive points are connected to show order. This is appropriate when the order matters; a histogram would destroy the temporal pattern.

:::figure time-series
A time series preserves order. Trends, cycles, and abrupt changes are visible; a histogram of the same values would not show when they occurred.
:::

A **scatterplot** displays two quantitative variables for each case, one on each axis. It shows direction (positive or negative), strength, form (linear or curved), and unusual points.

:::figure scatter-direction
In a positive association, larger x tends to accompany larger y. In a negative association, larger x tends to accompany smaller y. Association is not yet causation.
:::

A **categorical** variable can be added to a scatterplot by using different markers or colours. This often reveals that a single overall pattern is a mixture of groups—an early warning about confounding or Simpson's paradox (Chapter 14).

## 2.6 Graphs can mislead

A graph is an argument in visual form. Common distortions:

- **Truncated vertical axis.** Starting a bar chart at 90 rather than 0 makes a change from 91 to 94 look enormous. For bars, length encodes the value, so the baseline should normally be zero.
- **Inconsistent scales.** Comparing panels with different axis ranges exaggerates one panel.
- **Area or volume encoding.** Doubling every dimension of a picture quadruples area and multiplies volume by eight; the visual impression outruns the data.
- **Missing labels or units.** A number without a unit is not a measurement.
- **Cherry-picked time window.** A short window can make a random fluctuation look like a trend.
- **Overplotting.** Many points drawn on top of one another hide density; use transparency, jitter, or binning.
- **Dual axes.** Two vertical axes can be aligned to manufacture an apparent relationship.
- **3-D effects.** Perspective distorts lengths and areas without adding information.

A good graph states the population, sample size, units, and any transformations. It does not rely on colour alone, and it remains readable in greyscale or for a reader with colour-vision deficiency.

## 2.7 Cleaning data without inventing it

Data cleaning is part of analysis. Typical steps include checking types, removing exact duplicate records, resolving inconsistent category labels, handling missing values, and checking impossible values.

Each step needs a rule and a record. If “N/A,” “unknown,” and blank all mean missing, standardise them. If a height of 170 cm is stored as 1700 mm in one row, correct it only if the unit is known. Do not silently replace a suspicious value with the mean; that invents information and shrinks variability.

Missingness can be **missing completely at random**, **missing at random conditional on observed variables**, or **missing not at random**. The labels are technical, but the practical point is simple: deleting incomplete rows can bias a result if the missingness is related to the outcome.

### Guided practice

- **2.G1:** Build a frequency and relative-frequency table for \(2,3,3,4,4,4,5\).
- **2.G2:** For \(1,2,2,3,4,5,5,6,7,8,9,9,10,12,14,15,20\), count observations in bins \(1\)–\(4\), \(5\)–\(8\), \(9\)–\(12\), \(13\)–\(16\), \(17\)–\(20\) and describe the shape.

## Chapter summary

A distribution describes values and frequencies. Frequency tables, bar charts, histograms, dot plots, stem plots, time-series plots, and scatterplots answer different questions. Shape, centre, spread, and outliers are separate features. Bin width and axis choices change appearance; a graph should be read with its construction in mind. Cleaning is a documented modelling decision, not a cosmetic step.

## Independent exercises

### A. Fluency

- **2.01:** In \(3,7,7,8,7,9,7,6\), how many times does 7 occur?
- **2.02:** A survey has 15 “yes” responses out of 60. Find the relative frequency of “yes.”
- **2.03:** A frequency table has counts 4, 6, 5, 2 for values 1, 2, 3, 4. Find the cumulative frequency through value 3.
- **2.04:** Bins are labelled \(10\)–\(19\), \(20\)–\(29\), \(30\)–\(39\). What is the bin width?

### B. Understanding

- **2.05:** State two visual differences between a bar chart and a histogram.
- **2.06:** What happens to a histogram's appearance if the bin width is too large? Too small?
- **2.07:** Counts across increasing bins are \(18,12,7,4,2,1\). Describe the shape.
- **2.08:** In a right-skewed distribution, which is usually larger: the mean or the median? Explain briefly.

### C. Error analysis

- **2.09:** A histogram uses bins of width 5, 5, 10, 20 but plots raw counts as bar heights. Why is this misleading?
- **2.10:** A bar chart's vertical axis starts at 90. A bar of height 94 sits beside a bar of height 91. What impression is created?
- **2.11:** A bar chart has no zero baseline but the bars are drawn as rectangles from the bottom of the plot. What should the designer do?

### D. Applications

- **2.12:** Monthly sales are \(20,25,22,30,28,35\) for months 1–6. What display shows the trend, and what is the direction?
- **2.13:** Points \((1,5),(2,4),(3,3),(4,2),(5,1)\) show what kind of association?
- **2.14:** Which display is most appropriate for counts of five blood types: bar chart, histogram, or scatterplot?
- **2.15:** Which display is most appropriate for the distribution of 200 reaction times: histogram, bar chart, or pie chart?

### E. Transfer and review

- **2.16:** Reconstruct the data from the stem plot: `1 | 2 4`, `2 | 0 3 3 7`, `3 | 1 5`.
- **2.17:** A frequency table has values 0, 1, 2 with counts 2, 5, 3. Find the mean.
- **2.18:** For the same table, find the cumulative relative frequency through value 2.

### F. Optional challenge

- **2.19:** A table contains two rows with the same ID and identical values. What should you check before deleting one?
- **2.20:** A graph shows a dramatic rise because the vertical axis begins at 50 and the data range from 52 to 55. Rewrite the caption to describe the change honestly.



---

# 3. Centre, Position, and Spread

**Starting point:** Averages, ordered lists, subtraction, and square roots.

**Destination:** Compute and interpret means, medians, modes, quartiles, ranges, variances, and standard deviations; choose summaries that match the shape of the data; and state the denominator and quantile convention in use.

## Readiness check

- **3.R1:** Find the mean of \(2,4,9\).
- **3.R2:** Find the median of \(1,3,8,10\).
- **3.R3:** Find the range of \(4,9,1\).

Review fractions and square roots if needed.

## 3.1 The mean is a balance point

For observations \(x_1,\dots,x_n\), the sample mean is

\[
\bar x=\frac{1}{n}\sum_{i=1}^n x_i.
\]

It is the value that balances the signed deviations: \(\sum_i(x_i-\bar x)=0\). This identity is a useful check and the basis of least-squares fitting in Chapter 14.

The mean uses every observation. Changing one value changes the mean, and an extreme value can pull it far. That sensitivity is a feature when the total matters—average claim cost, total rainfall per region—and a liability when a few extreme values are unrepresentative.

A **weighted mean** assigns weights \(w_i\):

\[
\bar x_w=\frac{\sum_i w_i x_i}{\sum_i w_i}.
\]

Course grades, survey adjustments, and pooled estimates use weighted means. The weights must have a defensible meaning; choosing weights after seeing the result is a form of tuning.

The **mode** is the most frequent value or category. A distribution can have one mode, several, or none (if every value is unique). The mode is the only centre that makes sense for nominal categories.

## 3.2 The median is a positional summary

Sort the data. If \(n\) is odd, the **median** is the middle value. If \(n\) is even, it is the average of the two middle values. The median has at least half the observations at or below it and at least half at or above it.

The median is resistant to extreme values: moving the largest observation from 100 to 1,000 does not change the median, although it changes the mean substantially. For income, house prices, and survival times—distributions with long tails—the median often describes a typical case better than the mean.

The mean and median answer different questions:

- Mean: what is the total divided by the count?
- Median: what value splits the ordered data in half?

Neither is “the average” in every context. Report which one and why.

:::figure mean-median-skew
In a right-skewed distribution, the mean is pulled toward the long tail while the median remains near the bulk of the data.
:::

### Worked example: mean and median together

For \(2,4,4,4,5,7\),

\[
\bar x=\frac{26}{6}=\frac{13}{3}\approx4.33,\qquad
\text{median}=\frac{4+4}{2}=4.
\]

The mean exceeds the median slightly because the value 7 pulls it upward. The difference is small here; in a strongly skewed distribution it can be large. Reporting both is often more informative than reporting either alone.

## 3.3 Quantiles and quartiles

A **quantile** divides ordered data. The \(p\)th percentile is a value below which approximately \(p\%\) of the data fall. Quartiles are the 25th, 50th, and 75th percentiles: \(Q_1\), the median \(Q_2\), and \(Q_3\).

There is no single universal formula. Software packages differ in how they interpolate between order statistics. This book uses the **median-of-halves** convention:

1. Sort the data and find the median.
2. If \(n\) is odd, exclude the median value from both halves. If \(n\) is even, split the ordered list into two equal halves.
3. \(Q_1\) is the median of the lower half; \(Q_3\) is the median of the upper half.

For \(1,2,3,4,5,6,7,8\), the median is \(4.5\). The lower half is \(1,2,3,4\) with median \(2.5\); the upper half is \(5,6,7,8\) with median \(6.5\). Thus \(Q_1=2.5\), \(Q_3=6.5\), and the **interquartile range** is

\[
\mathrm{IQR}=Q_3-Q_1=4.
\]

Other conventions can give different quartiles for the same data. That is not an error in arithmetic; it is a definitional choice. When a conclusion depends on the choice, say so.

The **five-number summary** is

\[
\text{minimum},\ Q_1,\ \text{median},\ Q_3,\ \text{maximum}.
\]

It gives a compact description of centre, spread, and range without assuming symmetry.

## 3.4 Boxplots and outlier fences

A **boxplot** draws a box from \(Q_1\) to \(Q_3\), a line at the median, and whiskers to the most extreme values that are not flagged as outliers. A common rule flags a value as a **potential outlier** if it lies below

\[
Q_1-1.5\,\mathrm{IQR}
\]

or above

\[
Q_3+1.5\,\mathrm{IQR}.
\]

:::figure boxplot
The box contains the middle half of the data. Whiskers extend to non-outlier values. The 1.5-IQR rule is a convention for flagging, not a proof that a point is erroneous.
:::

The fence rule is deliberately simple. It can flag genuine rare events, and it can miss outliers in small samples. Always investigate flagged values rather than deleting them automatically.

## 3.5 Variance and standard deviation

Spread matters as much as centre. Two treatments can have the same average effect while one is far more variable.

The **sample variance** is

\[
s^2=\frac{1}{n-1}\sum_{i=1}^n (x_i-\bar x)^2.
\]

The **sample standard deviation** is \(s=\sqrt{s^2}\). It has the same units as the data; variance has squared units.

The **population variance**, when the whole population of size \(N\) is available, is

\[
\sigma^2=\frac{1}{N}\sum_{i=1}^N (x_i-\mu)^2.
\]

The denominator \(n-1\) is not arbitrary. The deviations are measured from the sample mean \(\bar x\), which is itself estimated from the same data. The \(n\) deviations satisfy one linear constraint, \(\sum(x_i-\bar x)=0\), so only \(n-1\) independent pieces of information remain. Dividing by \(n-1\) makes the sample variance an **unbiased** estimator of the population variance: across repeated samples, its average equals \(\sigma^2\). Dividing by \(n\) would systematically underestimate \(\sigma^2\). Chapter 11 develops estimation language; here the practical rule is:

- describing the variability of an observed sample with \(s^2\): use \(n-1\);
- computing the variance of a complete finite population: use \(N\);
- reading software output: check which denominator it uses.

The difference is small for large \(n\) but can matter for small samples.

### Worked example: variance by hand

For \(2,4,4,4,5,7\), the mean is \(13/3\). The squared deviations are

\[
\frac{49}{9},\frac19,\frac19,\frac19,\frac49,\frac{64}{9},
\]

which sum to \(120/9=40/3\). Therefore

\[
s^2=\frac{40/3}{5}=\frac83\approx2.667,\qquad
s=\sqrt{\frac83}\approx1.633.
\]

A common error is to divide by \(n=6\), obtaining \(40/18\approx2.222\). That is the population-style variance of this finite list, not the sample variance with \(n-1\).

## 3.6 Linear transformations, z-scores, and units

If every observation is transformed as \(y_i=a+bx_i\), then

\[
\bar y=a+b\bar x,\qquad s_y=|b|s_x.
\]

Adding a constant shifts the centre but does not change spread. Multiplying by a constant scales the centre and multiplies the standard deviation by the absolute value of the constant. Variance scales by \(b^2\).

A **z-score** measures position in standard-deviation units:

\[
z=\frac{x-\bar x}{s}.
\]

It says how many sample standard deviations a value lies above or below the mean. Z-scores are dimensionless, so they allow rough comparison of variables measured on different scales. They do not make skewed data symmetric, and a z-score computed with a non-representative sample is not a universal standard.

The **coefficient of variation** is

\[
\mathrm{CV}=\frac{s}{\bar x}
\]

when \(\bar x\ne0\) and the variable has a meaningful zero. It expresses spread relative to the mean. It is not meaningful for temperatures on the Celsius scale, because 0 °C is arbitrary, and it can be misleading when the mean is near zero.

## 3.7 Choosing a summary

There is no context-free best summary. Consider:

- **Shape:** for strongly skewed data, report the median and IQR alongside the mean and SD, or explain why the mean is still the target.
- **Outliers:** investigate them. If they are errors, correct or exclude with a documented rule. If they are real, report sensitivity.
- **Units and zero:** SD is easier to interpret than variance because it matches the data's units. CV requires a meaningful zero.
- **Purpose:** a policy total may need the mean; a “typical household” may need the median.
- **Sample size:** quartiles from 8 observations are unstable; do not overinterpret small differences.

A summary is a model of the data, not a complete description. Always pair a centre with a spread and state the sample size.

### Guided practice

- **3.G1:** For \(2,4,4,4,5,7\), find the mean, median, and sample SD.
- **3.G2:** For \(1,2,3,4,5,6,7,8\), find \(Q_1\), \(Q_3\), the IQR, and the five-number summary using the median-of-halves convention.

## Chapter summary

The mean is a balance point; the median is positional and resistant; the mode describes frequency. Quartiles depend on a stated convention. The IQR and five-number summary describe spread and position; boxplot fences flag potential outliers. Sample variance uses \(n-1\), population variance uses \(N\), and SD returns to the original units. Linear transformations shift and scale summaries predictably. Choose summaries that match shape, purpose, and data quality.

## Independent exercises

### A. Fluency

- **3.01:** Find the mean of \(3,5,7,9,11\).
- **3.02:** A student earns grade 3.0 in a 2-credit course, 4.0 in a 3-credit course, and 2.0 in a 4-credit course. Find the credit-weighted mean.
- **3.03:** Find the median of \(2,7,1,9,4\).
- **3.04:** Find the median of \(10,12,14,16,18,20\).
- **3.05:** Find the mode of \(2,3,3,4,5,3\).

### B. Understanding

- **3.06:** For \(2,4,4,5,7,9,10,12\), find \(Q_1\) and \(Q_3\) using the median-of-halves convention.
- **3.07:** Find the IQR for the data in 3.06.
- **3.08:** Give the five-number summary for the data in 3.06.
- **3.09:** Using the 1.5-IQR fences, is 20 a potential outlier in the data of 3.06?

### C. Error analysis

- **3.10:** Find the sample variance of \(1,2,3,4\).
- **3.11:** Find the population variance of the same four values.
- **3.12:** A learner computes the SD of \(2,4,4,4,5,7\) as \(\sqrt{40/18}\). Identify the mistake.

### D. Applications

- **3.13:** Each value in a data set is increased by 10. What happens to the mean and SD?
- **3.14:** Each value is multiplied by \(-2\). What happens to the mean and SD?
- **3.15:** Find the z-score of \(x=70\) when the sample mean is 60 and the sample SD is 5.
- **3.16:** Data set A has mean 50 and SD 5; B has mean 100 and SD 8. Which has greater relative variation by CV?

### E. Transfer and review

- **3.17:** Which summaries—mean and SD, or median and IQR—are more resistant to one extreme outlier? Explain.
- **3.18:** For a right-skewed income distribution, is the mean typically above or below the median?
- **3.19:** What are the units of variance and SD if the data are measured in kilograms?

### F. Optional challenge

- **3.20:** A report gives mean income and SD but not the median. The distribution is strongly right-skewed. What additional summaries would you request, and why?



---

# 4. Counting and Probability Foundations

**Starting point:** Fractions, set notation, and the complement of an event.

**Destination:** Build a sample space, count outcomes systematically, apply the probability axioms, use complement and addition rules, and recognise when “equally likely” is an assumption rather than a fact.

## Readiness check

- **4.R1:** Calculate \(3!\).
- **4.R2:** A fair six-sided die is rolled once. Find the probability of an even result.
- **4.R3:** If \(P(A)=0.3\), find \(P(A^c)\).

Review set notation and factorial notation if needed.

## 4.1 Sample spaces and events

A **random experiment** is a procedure whose outcome is not known in advance. The **sample space** \(\Omega\) is the set of all possible outcomes. An **event** is a subset of \(\Omega\).

For one roll of a six-sided die,

\[
\Omega=\{1,2,3,4,5,6\}.
\]

The event “the roll is even” is \(A=\{2,4,6\}\). The event “the roll is at most 2” is \(B=\{1,2\}\). Their intersection is \(A\cap B=\{2\}\), their union is \(A\cup B=\{1,2,4,6\}\), and the complement of \(A\) is \(A^c=\{1,3,5\}\).

A sample space should be:

- **exhaustive:** every possible outcome is included;
- **mutually exclusive at the outcome level:** exactly one outcome occurs per trial;
- **detailed enough** to answer the question.

For two coin tosses, writing \(\Omega=\{HH,HT,TH,TT\}\) treats order as part of the outcome. Writing \(\{0,1,2\}\) for the number of heads collapses outcomes and is fine only if the question concerns the count. Collapsing can destroy the information needed to compute probabilities if the collapsed outcomes are not equally likely.

## 4.2 The axioms and their consequences

A probability assignment \(P\) satisfies:

1. \(P(A)\ge0\) for every event \(A\);
2. \(P(\Omega)=1\);
3. if \(A\) and \(B\) are mutually exclusive, then \(P(A\cup B)=P(A)+P(B)\).

The third axiom extends to any finite collection of pairwise disjoint events. From these rules:

\[
P(A^c)=1-P(A),\qquad P(\varnothing)=0.
\]

For any two events, the **general addition rule** is

\[
P(A\cup B)=P(A)+P(B)-P(A\cap B).
\]

The subtraction corrects for double counting the overlap. If \(A\) and \(B\) are mutually exclusive, \(P(A\cap B)=0\) and the formula reduces to the third axiom.

:::figure venn
The union counts both regions; the intersection is counted twice unless it is subtracted once. “Mutually exclusive” and “independent” are different conditions.
:::

Do not confuse the following:

- **Mutually exclusive:** \(A\cap B=\varnothing\), so both cannot happen.
- **Independent:** \(P(A\cap B)=P(A)P(B)\), so knowing one occurred does not change the probability of the other.

If \(P(A)>0\) and \(P(B)>0\), mutually exclusive events cannot be independent: if \(A\) occurs, \(B\) is impossible, which changes its probability from positive to zero.

## 4.3 Equally likely outcomes

If \(\Omega\) has \(N\) equally likely outcomes and event \(A\) contains \(k\) of them, then

\[
P(A)=\frac{k}{N}.
\]

This formula is a consequence of the axioms plus the equal-likelihood assumption. It is not a definition of probability. A loaded die, a biased coin, or a non-random sample can have outcomes that are not equally likely.

For two fair dice, there are \(36\) ordered pairs. The sum 7 occurs for

\[
(1,6),(2,5),(3,4),(4,3),(5,2),(6,1),
\]

so the probability is \(6/36=1/6\). Counting unordered pairs \(\{1,6\},\{2,5\},\{3,4\}\) would give three outcomes, but those unordered pairs are not equally likely: \(\{3,4\}\) can occur in two orders while \(\{1,6\}\) also occurs in two orders, but the pair \(\{3,4\}\) is not twice as likely as a single ordered pair. The safe route is to count equally likely ordered outcomes, or to weight unordered outcomes by their multiplicities.

## 4.4 The multiplication principle

If a task has \(m\) choices for the first stage and, regardless of the first choice, \(n\) choices for the second, then there are \(mn\) ordered pairs.

Three shirts and four pairs of trousers give \(3\cdot4=12\) outfits. Two coin tosses give \(2\cdot2=4\) ordered outcomes. A four-digit code with digits 0–9 repeated freely has \(10^4\) possibilities.

The phrase “regardless of the first choice” matters. If the number of second choices depends on the first, split into cases or draw a tree.

:::figure counting-tree
A tree lists stages and branches. Multiply the branch counts along a path; add the counts across mutually exclusive paths.
:::

## 4.5 Permutations and combinations

A **permutation** is an ordered arrangement. The number of ways to arrange \(n\) distinct objects in order is

\[
n!=n(n-1)\cdots1.
\]

The number of ways to choose and order \(r\) objects from \(n\) distinct objects is

\[
{}_nP_r=\frac{n!}{(n-r)!}.
\]

A **combination** is an unordered selection:

\[
\binom nr={}_nC_r=\frac{n!}{r!(n-r)!}.
\]

For example, choosing a president and secretary from 5 people gives \(5\cdot4=20\) ordered pairs. Choosing a committee of 2 from 5 gives \(\binom52=10\) unordered pairs.

When some objects repeat, divide by the factorials of the repeated counts. The letters of STAT are four symbols with two T's:

\[
\frac{4!}{2!}=12
\]

distinct arrangements.

## 4.6 Sampling with and without replacement

An urn contains 5 red and 3 blue balls, so 8 in total.

**Without replacement:** the first draw is red with probability \(5/8\). Given that, 4 red and 3 blue remain, so the second is red with probability \(4/7\). Both red:

\[
\frac58\cdot\frac47=\frac{20}{56}=\frac{5}{14}.
\]

Equivalently, \(\binom52/\binom82=10/28=5/14\).

**With replacement:** the composition is restored after each draw, so both red:

\[
\frac58\cdot\frac58=\frac{25}{64}.
\]

Without replacement, the draws are dependent: the first result changes the second probability. With replacement, they are independent. This is a model distinction, not a wording trick.

## 4.7 Complement and “at least one”

“At least one” is often easiest through the complement:

\[
P(\text{at least one})=1-P(\text{none}).
\]

For two fair coins, \(P(\text{at least one head})=1-P(TT)=1-1/4=3/4\). For three independent trials each with success probability \(0.1\),

\[
P(\text{at least one success})=1-(0.9)^3=1-0.729=0.271.
\]

The independence is essential. If the trials are dependent, \((0.9)^3\) is not the no-success probability.

## 4.8 Odds

**Odds in favour** of an event with probability \(p\) are \(p:(1-p)\). **Odds against** are \((1-p):p\). Probability \(0.3\) corresponds to odds \(0.3:0.7=3:7\) in favour.

Odds are common in gambling and medical reporting. They are not probabilities: odds can exceed 1, while probabilities cannot. Chapter 13 uses odds ratios to compare groups.

## 4.9 When the model is wrong

A probability answer is only as good as its sample space and assumptions. A coin may be biased; a die may be loaded; a “random” selection may be biased; a server may process requests in bursts rather than independently.

If outcomes are not equally likely, estimate probabilities from long-run relative frequencies or build a model with stated parameters. A simulation can explore a model, but it cannot establish that the model matches reality. The next chapter formalises conditional probability, which is where many apparent paradoxes arise.

### Guided practice

- **4.G1:** Two fair dice are rolled. Find the probability that the sum is 7.
- **4.G2:** How many committees of 3 can be chosen from 6 people?

## Chapter summary

A sample space lists outcomes; events are subsets. Probabilities obey nonnegativity, total probability 1, and addition for disjoint events. The complement and general addition rules follow. Equally likely outcomes require an assumption. Multiplication, permutations, and combinations count ordered and unordered selections. With replacement gives independence; without replacement creates dependence. “At least one” is usually a complement calculation.

## Independent exercises

### A. Fluency

- **4.01:** List the sample space for two tosses of a fair coin and give its size.
- **4.02:** How many outfits can be made from 3 shirts and 4 pairs of trousers?
- **4.03:** Calculate \({}_5P_2\).
- **4.04:** Calculate \(\binom73\).
- **4.05:** An urn has 5 red and 3 blue balls. Two are drawn without replacement. Find the probability both are red.

### B. Understanding

- **4.06:** For the same urn, find the probability both draws are red with replacement.
- **4.07:** Two fair coins are tossed. Find the probability of at least one head.
- **4.08:** A machine has defective rate 0.04. Find the probability a randomly chosen item is not defective.
- **4.09:** If \(A\) and \(B\) are mutually exclusive with \(P(A)=0.2\) and \(P(B)=0.5\), find \(P(A\cup B)\).

### C. Error analysis

- **4.10:** \(P(A)=0.5\), \(P(B)=0.4\), and \(P(A\cap B)=0.2\). Find \(P(A\cup B)\).
- **4.11:** \(P(A)=0.4\), \(P(B)=0.3\), \(P(C)=0.2\); each pair intersection is 0.1 and the triple intersection is 0.05. Find \(P(A\cup B\cup C)\).
- **4.12:** A distribution assigns probabilities \(0.2,0.3,0.4,0.2\) to four outcomes. What is wrong, and what should one value become if the others are kept?

### D. Applications

- **4.13:** In a group of 100, 40 are male and 50 prefer product A; 30 are male and prefer A. Find the probability a random person is male or prefers A.
- **4.14:** Convert probability \(0.3\) to odds in favour.
- **4.15:** Three people are chosen at random. Find the probability that at least two share a birthday, ignoring leap years. (Use the complement.)
- **4.16:** How many distinct arrangements does the word STAT have?

### E. Transfer and review

- **4.17:** From 5 people (3 women, 2 men), choose a committee of 2 with at least one woman. Count the committees.
- **4.18:** An urn has 5 red and 3 blue balls. Find \(P(\text{red then blue})\) without replacement.

### F. Optional challenge

- **4.19:** Three independent trials each have success probability 0.1. Find the probability of at least one success.
- **4.20:** A die is loaded so that 6 is twice as likely as each other face. Explain why the ordinary “6 equally likely outcomes” calculation is invalid, and describe how to assign probabilities.



---

# 5. Conditional Probability, Independence, and Bayes

**Starting point:** Basic probability, two-way tables, and fractions.

**Destination:** Compute conditional probabilities, use multiplication and total-probability rules, test independence, and update a probability with Bayes' rule in both formula and natural-frequency form.

## Readiness check

- **5.R1:** If \(P(A\cap B)=0.2\) and \(P(B)=0.5\), find \(P(A\mid B)\).
- **5.R2:** If \(A\) and \(B\) are independent with \(P(A)=0.3\) and \(P(B)=0.4\), find \(P(A\cap B)\).
- **5.R3:** If \(A\) and \(B\) are mutually exclusive, find \(P(A\cap B)\).

Review the multiplication of fractions and two-way tables.

## 5.1 Conditioning restricts the sample space

For events \(A\) and \(B\) with \(P(B)>0\), the **conditional probability** of \(A\) given \(B\) is

\[
P(A\mid B)=\frac{P(A\cap B)}{P(B)}.
\]

Conditioning on \(B\) restricts attention to the part of the sample space where \(B\) occurs. The numerator is the part of \(A\) inside that restricted world; the denominator rescales so probabilities again sum to 1.

Equivalently,

\[
P(A\cap B)=P(B)P(A\mid B)=P(A)P(B\mid A).
\]

This **multiplication rule** is the basis for tree diagrams and for Bayes' rule.

A two-way table makes conditional probability concrete. If 60 of 100 people are female and 30 of those 60 like a product, then

\[
P(\text{likes}\mid\text{female})=\frac{30/100}{60/100}=\frac{30}{60}=0.5.
\]

The denominator is the row total, not the grand total. Reversing the conditioning generally changes the answer:

\[
P(\text{female}\mid\text{likes})=\frac{30}{40}=0.75
\]

if 40 people in total like the product. \(P(A\mid B)\) and \(P(B\mid A)\) are different quantities.

## 5.2 Independence

Events \(A\) and \(B\) are **independent** if

\[
P(A\cap B)=P(A)P(B).
\]

When \(P(B)>0\), this is equivalent to \(P(A\mid B)=P(A)\): knowing \(B\) occurred does not change the probability of \(A\). Independence is symmetric.

Independence is a modelling claim, not a default. Coin tosses are often modelled as independent; draws without replacement are not. Two events can be independent in one population and dependent in another.

### Mutually exclusive versus independent

These concepts are frequently confused.

- **Mutually exclusive:** \(A\cap B=\varnothing\). Both cannot happen.
- **Independent:** \(P(A\cap B)=P(A)P(B)\). One event carries no information about the other.

If \(P(A)>0\) and \(P(B)>0\), mutually exclusive events are **not** independent. Indeed, \(P(A\mid B)=0\ne P(A)\). The events “rain today” and “no rain today” are mutually exclusive; they are not independent.

A common error is to see \(P(A\cap B)=0\) and call the events independent because the product is zero. The product is zero only if at least one marginal probability is zero. With positive marginals, an intersection of zero signals mutual exclusivity, not independence.

## 5.3 Total probability

If \(B_1,\dots,B_k\) partition the sample space—exactly one occurs—then

\[
P(A)=\sum_{i=1}^k P(B_i)P(A\mid B_i).
\]

For two complementary cases,

\[
P(A)=P(B)P(A\mid B)+P(B^c)P(A\mid B^c).
\]

This is the **law of total probability**. It is often drawn as a tree: first branch on the partition, then branch on the event.

:::figure conditional-tree
A tree multiplies along paths and adds across mutually exclusive paths. The first branches are a partition; the second branches are conditional probabilities.
:::

### Worked example: two suppliers

A factory buys 60% of a component from supplier A and 40% from supplier B. The defect rates are 2% and 5%, respectively. The overall defect probability is

\[
0.6(0.02)+0.4(0.05)=0.012+0.020=0.032.
\]

If a defective component is found, what is the probability it came from A?

\[
P(A\mid D)=\frac{P(A\cap D)}{P(D)}
=\frac{0.012}{0.032}=0.375.
\]

Supplier A supplies the majority of components but only 37.5% of the defective ones, because its defect rate is lower.

## 5.4 Bayes' rule

For a partition \(B_i\),

\[
P(B_j\mid A)=
\frac{P(B_j)P(A\mid B_j)}
{\sum_i P(B_i)P(A\mid B_i)}.
\]

The numerator is the probability of the path “\(B_j\) and \(A\).” The denominator is the total probability of \(A\), summing over all paths. Bayes' rule is therefore just conditional probability applied after a total-probability calculation.

The terms have names:

- \(P(B_j)\) is the **prior** probability, before seeing \(A\).
- \(P(A\mid B_j)\) is the **likelihood** of the evidence under \(B_j\).
- \(P(B_j\mid A)\) is the **posterior** probability, after seeing \(A\).

The prior is not an opinion that can be ignored. A screening test with high sensitivity and specificity can still yield a low posterior probability of disease when the disease is rare. This is the **base-rate** phenomenon.

## 5.5 Screening and natural frequencies

Suppose a disease affects 1% of a population. A test is positive in 99% of diseased people (sensitivity) and negative in 95% of healthy people (specificity). Thus 5% of healthy people test positive (false positives).

Using a hypothetical 10,000 people:

- 100 have the disease; 99 test positive.
- 9,900 are healthy; 5% of them, or 495, test positive.
- Total positives: \(99+495=594\).
- Of the positives, \(99/594\approx0.167\) have the disease.

So \(P(\text{disease}\mid+)\approx16.7\%\), despite a “99% accurate” test. The test is good at detecting disease among the diseased, but most positives come from the much larger healthy group.

:::figure bayes-frequency
Natural frequencies make the denominator visible. The relevant question is “among all positives, how many are true positives?” not “among diseased people, how many test positive?”
:::

This is not a paradox. It is a consequence of two different conditional probabilities:

\[
P(+\mid D)=0.99
\quad\text{but}\quad
P(D\mid +)\approx0.167.
\]

Confusing them is the **inverse fallacy**. A related error, the **prosecutor's fallacy**, treats the probability of a random match as the probability of innocence. If a DNA profile occurs in 1 in a million people, a city of five million may contain several matches; the evidence must be combined with other information and a prior, not inverted by itself.

## 5.6 Conditional probability is not causation

\(P(\text{disease}\mid\text{symptom})\) describes co-occurrence in a population. It does not by itself say that the symptom causes the disease or that the disease causes the symptom. Conditional probabilities are ingredients in causal reasoning, but causal claims need design assumptions (Chapter 15).

Similarly, a high \(P(A\mid B)\) does not imply a high \(P(B\mid A)\). The two are linked by Bayes' rule and the priors. Always ask which conditional the question actually asks for.

## 5.7 Independence in sequences

With replacement, draws from an urn are independent: the composition is restored. Without replacement, they are dependent. In the 5-red, 3-blue urn,

\[
P(R_2\mid R_1)=\frac47,\qquad P(R_2\mid B_1)=\frac57.
\]

Interestingly, the marginal probability of a red on the second draw is still

\[
P(R_2)=\frac58\cdot\frac47+\frac38\cdot\frac57=\frac{5}{8}.
\]

Equal marginal probabilities do not imply independence. The conditional probabilities differ even though the unconditional one matches. Independence is about the conditional distribution, not just one marginal coincidence.

## 5.8 Checking a conditional calculation

1. Identify the conditioning event; it goes in the denominator.
2. Write the joint probability in the numerator.
3. Check that the result lies in \([0,1]\).
4. Compare \(P(A\mid B)\) with \(P(A)\); if they differ, the events are dependent in this population.
5. For Bayes, check that the posterior-weighted paths sum to 1 and that the answer is plausible given the base rate.

A table, a tree, and a formula should agree. If they do not, the error is usually in the denominator or in which branch represents the event.

### Guided practice

- **5.G1:** In a group of 200 students, 120 pass. Of the 120 who pass, 70 studied; of the 80 who fail, 30 studied. Find \(P(\text{studied}\mid\text{pass})\).
- **5.G2:** A disease has prevalence 1%, sensitivity 99%, and specificity 95%. Find \(P(\text{disease}\mid+)\) using natural frequencies.

## Chapter summary

Conditional probability restricts the sample space. Multiplication gives joint probabilities; total probability sums over a partition; Bayes reverses the conditioning. Independence is \(P(A\cap B)=P(A)P(B)\), not emptiness of the intersection. Mutually exclusive events with positive probabilities are dependent. Screening illustrates the base-rate effect: sensitivity is not the same as the probability of disease given a positive test. Always identify which conditional is being asked.

## Independent exercises

### A. Fluency

- **5.01:** In a group of 200 students, 120 pass. Of the 120 who pass, 70 studied; of the 80 who fail, 30 studied. Find \(P(\text{studied}\mid\text{pass})\).
- **5.02:** \(P(A)=0.6\) and \(P(B\mid A)=0.5\). Find \(P(A\cap B)\).
- **5.03:** Supplier A provides 60% of parts with defect rate 0.02; B provides 40% with defect rate 0.05. Find the overall defect probability.
- **5.04:** \(P(A)=0.4\), \(P(B)=0.5\), \(P(A\cap B)=0.2\). Are A and B independent?

### B. Understanding

- **5.05:** \(P(A)=0.3\), \(P(B)=0.4\). Find \(P(A\cap B)\) if (a) A and B are mutually exclusive; (b) A and B are independent. Can both hold?
- **5.06:** A family has two children. Given that at least one is a boy, find the probability both are boys. Assume independent sexes with equal probability.
- **5.07:** \(P(\text{rain})=0.2\), \(P(\text{umbrella}\mid\text{rain})=0.9\), \(P(\text{umbrella}\mid\text{no rain})=0.1\). Find \(P(\text{rain}\mid\text{umbrella})\).
- **5.08:** If A and B are independent with \(P(A)=0.3\), \(P(B)=0.4\), find \(P(A^c\cap B^c)\).

### C. Error analysis

- **5.09:** An urn has 5 red and 3 blue balls. Find \(P(R_2\mid R_1)\) and compare it with \(P(R_2)\) to show the draws are dependent.
- **5.10:** From the same urn, find \(P(R_1\cap B_2\cap R_3)\) without replacement.
- **5.11:** Machine A makes 60% of items with 2% defects; machine B makes 40% with 5% defects. Given a defective item, find \(P(A\mid D)\).

### D. Applications

- **5.12:** Prevalence 2%, sensitivity 90%, specificity 90%. Find \(P(D\mid+)\).
- **5.13:** In 10,000 people with prevalence 1%, sensitivity 99%, specificity 95%, construct the natural-frequency table and find \(P(D\mid+)\).
- **5.14:** Explain the difference between \(P(A\mid B)\) and \(P(A\cap B)\), using a concrete example.
- **5.15:** A DNA profile has a random-match probability of 1 in 1,000,000. A city has 5,000,000 people. Why is “the probability the defendant is guilty is 1 in 1,000,000” wrong?

### E. Transfer and review

- **5.16:** Two fair coins are tossed. Let A = first is heads, B = second is heads, C = both coins match. Show that A and B are independent, but A, B, C are not mutually independent.
- **5.17:** \(P(A)=0.5\), \(P(B\mid A)=0.4\), \(P(B\mid A^c)=0.2\). Find \(P(A\mid B)\).
- **5.18:** A simulation repeats 10,000 times: draw X uniformly from \(\{1,2,3\}\), then accept if a second uniform draw is less than X/3. What does the accepted proportion estimate, and why is it not exact?

### F. Optional challenge

- **5.19:** With 5 red and 3 blue balls, show that \(P(R_2)=5/8\) both with and without replacement, yet the draws are dependent without replacement.
- **5.20:** A screening programme tests a rare disease with a highly sensitive test. Write a short policy paragraph explaining why a positive result should be followed by a confirmatory test, using base rates and false positives.



---

# 6. Random Variables, Expectation, and Variance

**Starting point:** Probability rules, weighted averages, and squared deviations.

**Destination:** Represent a numerical random outcome as a random variable, compute its expectation and variance, transform it linearly, and combine independent random variables without confusing means with variances.

## Readiness check

- **6.R1:** Find the mean of \(1,2,3\).
- **6.R2:** Do \(0.2,0.3,0.5\) form a probability distribution?
- **6.R3:** If \(E[X]=2\) and \(E[X^2]=5\), find \(\operatorname{Var}(X)\).

Review weighted averages and the sample variance formula from Chapter 3.

## 6.1 Random variables assign numbers to outcomes

A **random variable** is a numerical function on a sample space. For two coin tosses, let \(X\) be the number of heads. The outcomes \(TT,HT,TH,HH\) give \(X=0,1,1,2\).

A random variable is **discrete** if its possible values are separated—counts, categories coded numerically, or finite lists. It is **continuous** if its possible values form an interval; Chapter 9 treats continuous models.

The **probability distribution** of a discrete random variable lists its possible values and their probabilities:

\[
P(X=x_i)=p_i,\qquad p_i\ge0,\qquad \sum_i p_i=1.
\]

The **cumulative distribution function** is \(F(x)=P(X\le x)\). It is nondecreasing, starts at 0 and ends at 1.

:::figure rvar-bars
A discrete distribution can be drawn as bars whose heights are probabilities. The bars must sum to 1; the mean is their balance point.
:::

A random variable is not the same as its observed value. \(X\) is the rule or quantity before the experiment; \(x\) is a realised number after it. The distinction matters when we discuss sampling distributions in Chapter 10.

## 6.2 Expectation is a probability-weighted mean

The **expected value** of a discrete random variable is

\[
E[X]=\sum_i x_iP(X=x_i).
\]

It is the long-run average if the same random experiment were repeated independently under the same model. It need not be a possible value: a fair die has expected value 3.5, which is not a face.

For a function \(g\),

\[
E[g(X)]=\sum_i g(x_i)P(X=x_i).
\]

This is the **law of the unconscious statistician**: to average a transformed value, apply the transformation to each outcome and weight by its probability.

Expectation is **linear**:

\[
E[aX+bY+c]=aE[X]+bE[Y]+c
\]

for constants \(a,b,c\). Linearity does not require independence. This is one of the most useful facts in probability, and one of the most commonly overextended: it applies to expectations, not to variances or standard deviations.

### Worked example: a three-point distribution

Let \(X\) take values 0, 1, 2 with probabilities 0.2, 0.5, 0.3. Then

\[
E[X]=0(0.2)+1(0.5)+2(0.3)=1.1.
\]

The expected value is not the most likely value (1) and not a value that must occur. It is the weighted balance point.

## 6.3 Variance measures squared spread

The **variance** of \(X\) is

\[
\operatorname{Var}(X)=E[(X-E[X])^2].
\]

For a discrete distribution,

\[
\operatorname{Var}(X)=\sum_i (x_i-\mu)^2p_i,
\qquad \mu=E[X].
\]

The **standard deviation** is \(\sigma_X=\sqrt{\operatorname{Var}(X)}\). Variance has squared units; SD returns to the original units.

A convenient computing formula is

\[
\operatorname{Var}(X)=E[X^2]-(E[X])^2.
\]

For the three-point example,

\[
E[X^2]=0^2(0.2)+1^2(0.5)+2^2(0.3)=1.7,
\]

so

\[
\operatorname{Var}(X)=1.7-(1.1)^2=1.7-1.21=0.49,
\qquad \sigma_X=0.7.
\]

The variance is not the average absolute deviation. Squaring gives more weight to large deviations and makes the algebra of independent sums tractable.

## 6.4 Linear transformations

If \(Y=aX+b\), then

\[
E[Y]=aE[X]+b,\qquad
\operatorname{Var}(Y)=a^2\operatorname{Var}(X),\qquad
\sigma_Y=|a|\sigma_X.
\]

Adding a constant shifts every value and the mean but does not change spread. Multiplying by \(a\) scales deviations by \(a\); squaring in the variance produces \(a^2\). A negative \(a\) reverses the order but does not make the SD negative.

For the example, \(Y=3X+2\) has mean \(3(1.1)+2=5.3\) and SD \(3(0.7)=2.1\). Its variance is \(9(0.49)=4.41\).

## 6.5 Sums of random variables

For any two random variables,

\[
E[X+Y]=E[X]+E[Y].
\]

For variance,

\[
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y),
\]

where

\[
\operatorname{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])]
=E[XY]-E[X]E[Y].
\]

If \(X\) and \(Y\) are independent, \(\operatorname{Cov}(X,Y)=0\), so

\[
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y).
\]

The same addition applies to a difference of independent variables:

\[
\operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y).
\]

The variances **add**, even for a difference, because both variables contribute uncertainty. Subtracting the means is not subtracting the variances. A common error is to write \(\operatorname{Var}(X-Y)=\operatorname{Var}(X)-\operatorname{Var}(Y)\), which can even produce a negative value.

For a sum of independent variables,

\[
\operatorname{Var}\left(\sum_i X_i\right)=\sum_i\operatorname{Var}(X_i).
\]

This is why variability of an average shrinks as the sample size grows, a fact developed in Chapter 10.

### Correlation

The **correlation** between \(X\) and \(Y\) is

\[
\rho=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}.
\]

It is a dimensionless measure between \(-1\) and \(1\). Correlation describes linear association in the population model. A correlation of zero does not imply independence; it implies no linear covariance. Independent variables have zero covariance, but zero covariance does not generally imply independence.

## 6.6 Units and interpretation

If \(X\) is measured in metres, \(E[X]\) is in metres, \(\operatorname{Var}(X)\) is in square metres, and \(\sigma_X\) is in metres. Covariance has the product of units; correlation is unitless.

The expected value of a monetary payoff is not the same as its desirability. A gamble with positive expected value can be ruinous if the variance is large and losses cannot be absorbed. Expected value summarises the long-run average, not the risk of a single outcome.

## 6.7 Checking a random-variable calculation

- Do the probabilities sum to 1?
- Is every probability nonnegative?
- Are the units of the mean and SD correct?
- Did you use \(E[X^2]-(E[X])^2\), not \(E[X^2]-E[X]\)?
- Did you add variances only under independence, or include covariance?
- Is the expected value being interpreted as a long-run average rather than a guaranteed result?

### Guided practice

- **6.G1:** For \(X=0,1,2\) with probabilities \(0.2,0.5,0.3\), find \(E[X]\), \(\operatorname{Var}(X)\), and the SD.
- **6.G2:** For the same \(X\), find the mean and SD of \(Y=3X+2\).

## Chapter summary

A random variable assigns numbers to outcomes. Its distribution lists values and probabilities. Expectation is a probability-weighted mean and is linear without independence. Variance is expected squared deviation; SD is its square root. Linear transformations shift the mean and scale the SD by the absolute multiplier. Variances of independent sums add, including for differences. Covariance and correlation describe joint variation; independence implies zero covariance but not conversely.

## Independent exercises

### A. Fluency

- **6.01:** Find the expected value of a fair six-sided die.
- **6.02:** A loaded die has \(P(1)=\cdots=P(5)=1/8\) and \(P(6)=3/8\). Find its expected value.
- **6.03:** Find the variance and SD of a fair six-sided die.
- **6.04:** If \(E[X]=3\), find \(E[2X+5]\).
- **6.05:** If \(\operatorname{Var}(X)=9\), find \(\operatorname{Var}(2X+5)\).

### B. Understanding

- **6.06:** If \(E[X]=2\) and \(E[Y]=3\), find \(E[X+Y]\) without assuming independence.
- **6.07:** If \(X,Y\) are independent with variances 4 and 9, find \(\operatorname{Var}(X+Y)\).
- **6.08:** Under the same assumptions, find \(\operatorname{Var}(X-Y)\).
- **6.09:** If \(\operatorname{Var}(X)=4\), \(\operatorname{Var}(Y)=9\), and \(\operatorname{Cov}(X,Y)=2\), find \(\operatorname{Var}(X+Y)\).

### C. Error analysis

- **6.10:** \(E[X]=2\), \(E[Y]=3\), \(E[XY]=8\). Find \(\operatorname{Cov}(X,Y)\).
- **6.11:** With \(\operatorname{Cov}(X,Y)=2\), \(\sigma_X=2\), \(\sigma_Y=5\), find the correlation.
- **6.12:** \(E[X]=2\) and \(\operatorname{Var}(X)=3\). Find \(E[X^2]\).

### D. Applications

- **6.13:** A raffle ticket costs 5. It wins 100 with probability 0.01 and nothing otherwise. Find the expected net gain.
- **6.14:** An insurer pays 10,000 with probability 0.02 and charges a premium of 250. Find the expected payout and expected underwriting profit before costs.
- **6.15:** A length has variance \(16\ \text{cm}^2\). Give the SD with units and the variance units.

### E. Transfer and review

- **6.16:** For a Bernoulli variable with success probability 0.3, find the mean and variance.
- **6.17:** Ten independent Bernoulli variables each have \(p=0.3\). Find the mean and variance of their sum.

### F. Optional challenge

- **6.18:** For \(X=0,1,2\) with probabilities \(0.2,0.5,0.3\), compute \(E[(X-1)^2]\).
- **6.19:** A simulation draws 10,000 independent values from a distribution with mean 4 and SD 2 and reports the sample mean. What is the approximate SD of the sample mean, and what does it describe?
- **6.20:** Investment A has expected return 8% and SD 4%; investment B has expected return 10% and SD 12%. Give one reason a risk-averse investor might choose A.



---

# 7. Bernoulli, Binomial, and Geometric Models

**Starting point:** Counting combinations, independent trials, and expectation.

**Destination:** Recognise Bernoulli trials, compute binomial and geometric probabilities, use their means and standard deviations, and check whether the model's conditions actually hold.

## Readiness check

- **7.R1:** Calculate \(\binom52\).
- **7.R2:** Calculate \(0.2^2\).
- **7.R3:** If each trial succeeds with probability 0.2, how many trials do you expect until the first success?

Review combinations from Chapter 4 and expectation from Chapter 6.

## 7.1 Bernoulli trials

A **Bernoulli trial** is a single experiment with two possible outcomes, usually called success and failure. Let \(X=1\) for success and \(X=0\) for failure, with

\[
P(X=1)=p,\qquad P(X=0)=1-p.
\]

Then

\[
E[X]=p,\qquad \operatorname{Var}(X)=p(1-p).
\]

The labels “success” and “failure” are conventional. A defective item, a recovered patient, and a missed deadline can each be coded as success if the model is consistent.

A **Bernoulli process** is a sequence of Bernoulli trials with:

1. a fixed number of trials, or a clear stopping rule;
2. two outcomes per trial;
3. constant success probability \(p\);
4. independent trials.

The conditions are a package. If the probability changes after each trial, or trials are clustered, the simple formulas may fail.

## 7.2 The binomial distribution

If \(X\) is the number of successes in \(n\) independent Bernoulli trials with success probability \(p\), then

\[
P(X=k)=\binom nk p^k(1-p)^{n-k},\qquad k=0,1,\dots,n.
\]

The binomial coefficient counts which \(k\) of the \(n\) positions are successes. The factor \(p^k(1-p)^{n-k}\) is the probability of any one specific arrangement with \(k\) successes. The arrangements are disjoint, so their probabilities add.

:::figure binomial-bars
For \(n=10\) and \(p=0.3\), the binomial distribution is centred near 3. Its bars sum to 1.
:::

The mean and variance are

\[
E[X]=np,\qquad \operatorname{Var}(X)=np(1-p),
\qquad \sigma_X=\sqrt{np(1-p)}.
\]

These formulas follow from writing \(X\) as a sum of independent Bernoulli variables and using the addition rules from Chapter 6.

### Worked example: exactly two successes

For \(n=5\) and \(p=0.2\),

\[
P(X=2)=\binom52(0.2)^2(0.8)^3
=10(0.04)(0.512)=0.2048.
\]

The probability of at most two successes is

\[
P(X=0)+P(X=1)+P(X=2).
\]

Computing a cumulative probability means adding the nonnegative probabilities for all included values. A common error is to compute \(P(X=2)\) and call it “at most 2,” or to omit \(k=0\).

## 7.3 Checking binomial conditions

The formula is exact only under the model. Ask:

- **Fixed \(n\)?** Was the number of trials decided in advance, or did observation stop when a result appeared? A stopping rule can change the distribution.
- **Independent trials?** Sampling without replacement from a small population creates dependence. Sampling a small fraction of a large population may be approximately independent.
- **Constant \(p\)?** If different items have different defect rates, a single \(p\) is a simplification.
- **Two outcomes?** If an item can be defective in several distinct ways, “defective or not” collapses them, which may be adequate for one question and inadequate for another.

When items are clustered—students in classes, patients in clinics—the effective number of independent trials may be smaller than the raw count. The binomial SD will then understate uncertainty.

## 7.4 The geometric distribution

The **geometric distribution** models the number of trials until the first success. For \(t=1,2,\dots\),

\[
P(T=t)=(1-p)^{t-1}p.
\]

The first \(t-1\) trials must fail and the \(t\)th must succeed. The probabilities form a geometric series and sum to 1.

The mean is

\[
E[T]=\frac1p,
\]

and the variance is \((1-p)/p^2\). If success probability is 0.2, the expected waiting time is 5 trials.

:::figure geometric-bars
Geometric probabilities decline by the factor \(1-p\) after each failure. The distribution has a long right tail: unlucky runs are possible.
:::

The geometric distribution is **memoryless**:

\[
P(T>s+t\mid T>s)=P(T>t).
\]

Given that no success has occurred in the first \(s\) trials, the probability of waiting at least \(t\) more is the same as starting fresh. This follows from independence and constant \(p\). It is not a claim that real-world processes are always memoryless; it is a consequence of the model.

## 7.5 Binomial versus geometric

The binomial fixes \(n\) and counts successes. The geometric fixes the success event and counts trials.

- “Roll a die 20 times; count sixes” is binomial.
- “Roll until the first six; count rolls” is geometric.
- “Roll 20 times; count rolls until the third six” is negative binomial, a later extension.

These are different random variables with different sample spaces. Choosing the wrong one changes both the formula and the interpretation.

## 7.6 Normal approximation preview

For large \(n\), a binomial distribution can be approximated by a normal distribution with the same mean and SD. A common guideline is that both \(np\) and \(n(1-p)\) should be reasonably large—often at least 5 or 10, depending on the desired accuracy. The guideline is not a theorem with a universal cutoff.

The approximation is developed in Chapters 9–10. For now, note that it is an approximation to a discrete distribution, so a **continuity correction** may improve accuracy: replace \(P(X\le k)\) by an area up to \(k+0.5\), and \(P(X\ge k)\) by an area from \(k-0.5\).

## 7.7 Simulation

A simulation of a binomial experiment repeats \(n\) independent Bernoulli trials and records the count. Repeating the whole experiment \(B\) times estimates the distribution. For example:

```python
import random
random.seed(2026)
counts = []
for _ in range(10_000):
    successes = sum(random.random() < 0.3 for _ in range(10))
    counts.append(successes)
```

The average of `counts` estimates \(np=3\), and their SD estimates \(\sqrt{np(1-p)}\approx1.45\). The estimate is not exact: it has Monte Carlo error, which shrinks roughly like \(1/\sqrt{B}\). A different seed gives a different estimate from the same model.

### Guided practice

- **7.G1:** For \(X\sim\text{Binomial}(5,0.2)\), find \(P(X=2)\).
- **7.G2:** For a geometric variable with \(p=0.2\), find \(P(T=3)\) and the mean waiting time.

## Chapter summary

A Bernoulli trial has two outcomes and one parameter \(p\). A binomial variable counts successes in \(n\) independent trials with constant \(p\); its mean is \(np\) and variance \(np(1-p)\). A geometric variable counts trials until the first success; its mean is \(1/p\) and it is memoryless under the model. Cumulative probabilities require adding all included cases. Check fixed \(n\), independence, constant \(p\), and clustering before using the formulas.

## Independent exercises

### A. Fluency

- **7.01:** A Bernoulli variable has \(p=0.4\). Find its variance.
- **7.02:** For \(X\sim\text{Binomial}(4,0.5)\), find \(P(X=2)\).
- **7.03:** For \(n=3\), \(p=0.1\), find \(P(X\ge1)\).
- **7.04:** For \(n=5\), \(p=0.2\), find \(P(X=0)\).
- **7.05:** For \(n=100\), \(p=0.3\), find the mean and SD of \(X\).

### B. Understanding

- **7.06:** Show that \(\binom52=\binom53\).
- **7.07:** List the four conditions of a binomial model.
- **7.08:** For \(n=5\), \(p=0.2\), find \(P(X\le1)\).
- **7.09:** For a geometric variable with \(p=0.2\), find \(P(T=4)\).

### C. Error analysis

- **7.10:** Find the mean of a geometric variable with \(p=0.25\).
- **7.11:** For a geometric variable with \(p=0.2\), find \(P(T>3\mid T>1)\).
- **7.12:** Explain the difference between a binomial count and a geometric waiting time.

### D. Applications

- **7.13:** A box has 3 defective and 7 good items. Four are drawn without replacement. Explain why the number of defectives is not exactly binomial.
- **7.14:** A simulation repeats 10,000 binomial experiments with \(n=20\), \(p=0.3\). What mean and SD should the simulated counts have approximately?
- **7.15:** For which case is the normal approximation to the binomial more reasonable: \(n=100,p=0.5\) or \(n=10,p=0.1\)? Use \(np\) and \(n(1-p)\).

### E. Transfer and review

- **7.16:** Explain why an exact binomial probability and a normal approximation can differ, even when the approximation is good.
- **7.17:** A survey of 200 independent customers has satisfaction probability 0.35. Find the expected number satisfied.

### F. Optional challenge

- **7.18:** A production lot has 10 items, each defective independently with probability 0.05. Find the probability the lot has no defective item.
- **7.19:** A warranty covers 1,000 items; each fails with probability 0.02, independently. Replacement costs 80 per failure. Find the expected replacement cost.
- **7.20:** A clinic treats patients in groups, and patients within a group share a therapist. Explain why a binomial model with the raw patient count may overstate precision.



---

# 8. Poisson, Hypergeometric, and Other Discrete Models

**Starting point:** Binomial and geometric models, combinations, and exponential notation.

**Destination:** Use the Poisson model for counts in an interval, the hypergeometric model for sampling without replacement, and simple extensions for waiting times, categories, and finite uniform outcomes; choose a model from the sampling mechanism rather than from the shape of the formula.

## Readiness check

- **8.R1:** Evaluate \(e^0\).
- **8.R2:** If a Poisson variable has \(\lambda=3\), what are its mean, variance, and SD?
- **8.R3:** Calculate \(\binom{10}{2}\).

Review the binomial and geometric formulas from Chapter 7.

## 8.1 The Poisson model for counts

A **Poisson process** models events occurring in continuous time or space with:

1. a constant average rate \(\lambda\) per unit interval;
2. independent counts in disjoint intervals;
3. events occurring one at a time, with no simultaneous bursts;
4. the rate not changing abruptly within the interval.

If \(X\) is the count in an interval with mean \(\lambda\), then

\[
P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!},\qquad k=0,1,2,\dots
\]

The parameter \(\lambda>0\) is both the mean and the variance:

\[
E[X]=\lambda,\qquad \operatorname{Var}(X)=\lambda,\qquad \sigma_X=\sqrt{\lambda}.
\]

The equality of mean and variance is a strong feature of the model. Real count data often have variance greater than the mean (**overdispersion**), which signals clustering, heterogeneity, or a changing rate.

:::figure poisson-bars
A Poisson distribution with \(\lambda=2\). The probabilities are highest near 2, but counts well above the mean are possible.
:::

### Units matter

If calls arrive at 6 per hour, then the mean count in 30 minutes is \(\lambda=3\), and in 2 hours it is \(\lambda=12\). The rate is a property of the process; \(\lambda\) depends on the interval length.

A Poisson probability is not a statement that events are “random” in a philosophical sense. It is a consequence of the stated process assumptions. Bursty arrivals violate independence or constant rate and can produce a variance much larger than the mean.

## 8.2 Poisson as a limit of binomial

When \(n\) is large, \(p\) is small, and \(np=\lambda\) is moderate, the binomial probability

\[
\binom nk p^k(1-p)^{n-k}
\]

is approximately

\[
\frac{e^{-\lambda}\lambda^k}{k!}.
\]

This is why the Poisson model describes rare events in many trials: defects per batch, accidents per day, typos per page. The approximation is useful when \(n\) is large and \(p\) small; it is not a licence to use Poisson for any count.

### Worked example: no events

If \(\lambda=2\),

\[
P(X=0)=e^{-2}\approx0.1353.
\]

If \(\lambda=4\), \(P(X=0)=e^{-4}\approx0.0183\). Doubling the expected count reduces the chance of zero by a factor of about \(e^2\approx7.39\), not by a factor of 2. Count models are not linear in the rate.

## 8.3 Hypergeometric sampling without replacement

A box contains \(N\) items, of which \(K\) have a property. Draw \(n\) items **without replacement**. The number \(X\) with the property has the **hypergeometric** distribution:

\[
P(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn},
\]

for feasible \(k\). The numerator chooses \(k\) special items and \(n-k\) ordinary items; the denominator chooses any \(n\) items.

The mean is

\[
E[X]=n\frac KN.
\]

The variance is

\[
\operatorname{Var}(X)
=n\frac KN\left(1-\frac KN\right)\frac{N-n}{N-1}.
\]

The final factor is the **finite population correction**. When \(n\) is small relative to \(N\), it is close to 1 and the binomial approximation with \(p=K/N\) is reasonable. When a large fraction of the population is sampled, the correction matters.

:::figure urn
Sampling without replacement changes the composition after each draw. The hypergeometric distribution accounts for that dependence exactly.
:::

### Worked example: one defective in two draws

With 3 defective and 7 good items, draw 2 without replacement:

\[
P(X=1)=\frac{\binom31\binom71}{\binom{10}2}
=\frac{21}{45}=\frac{7}{15}.
\]

The binomial with \(n=2,p=0.3\) would give \(2(0.3)(0.7)=0.42\), which differs from \(7/15\approx0.467\). The difference is the dependence created by sampling without replacement.

## 8.4 Waiting times and negative binomial

The **negative binomial** distribution models the number of trials until the \(r\)th success:

\[
P(Y=y)=\binom{y-1}{r-1}p^r(1-p)^{y-r},
\qquad y=r,r+1,\dots
\]

For the second success with \(p=0.5\), the probability that it occurs on trial 3 is

\[
\binom21(0.5)^2(0.5)=2(0.125)=0.25.
\]

The geometric distribution is the special case \(r=1\). The negative binomial also arises as a model for overdispersed counts, but that use requires a different parameterisation and should not be confused with the waiting-time interpretation.

## 8.5 Multinomial and discrete uniform models

If each trial falls into one of \(m\) categories with probabilities \(p_1,\dots,p_m\), the counts \((X_1,\dots,X_m)\) in \(n\) independent trials have a **multinomial** distribution:

\[
P(X_1=x_1,\dots,X_m=x_m)
=\frac{n!}{x_1!\cdots x_m!}
p_1^{x_1}\cdots p_m^{x_m},
\]

where the counts sum to \(n\). For example, with probabilities \(0.2,0.3,0.5\) and \(n=5\), the probability of counts \((1,1,3)\) is

\[
\frac{5!}{1!1!3!}(0.2)(0.3)(0.5)^3
=20(0.2)(0.3)(0.125)=0.15.
\]

A **discrete uniform** variable on \(\{1,\dots,m\}\) gives each value probability \(1/m\). Its mean is \((m+1)/2\), and its variance is \((m^2-1)/12\). A fair die is the case \(m=6\).

## 8.6 Choosing a discrete model

Start from the mechanism:

- Fixed number of independent two-outcome trials: **binomial**.
- Trials until first success: **geometric**.
- Trials until \(r\)th success: **negative binomial**.
- Counts in a fixed interval with constant rate and independent increments: **Poisson**.
- Sample without replacement from a finite population: **hypergeometric**.
- Several categories in a fixed number of trials: **multinomial**.
- Equally likely values in a finite range: **discrete uniform**.

Then check:

- Are trials independent, or clustered?
- Is the rate constant over the interval?
- Is sampling with or without replacement, and what fraction of the population is sampled?
- Is the variance approximately equal to the mean for counts, or is there overdispersion?
- Are there more zeros than the model predicts?

A model can fit the mean and still fail on the variance, the tails, or the zeros. Chapter 16 treats model checking as part of responsible inference.

## 8.7 Simulation and model criticism

A Poisson simulation draws counts with the stated rate; a hypergeometric simulation draws without replacement from a finite population. Simulating from a model shows what the model implies, not whether the model is true.

A useful diagnostic is the **index of dispersion**, variance divided by mean, for count data. A value near 1 is consistent with Poisson; much larger values suggest clustering or heterogeneity. The diagnostic is not a formal test by itself, and it depends on how the sample was collected.

### Guided practice

- **8.G1:** For a Poisson variable with \(\lambda=2\), find \(P(X=0)\) and \(P(X=1)\).
- **8.G2:** A box has 3 defective and 7 good items. Two are drawn without replacement. Find \(P(X=1)\).

## Chapter summary

Poisson counts have mean and variance \(\lambda\), with rate interpreted per interval. The model requires constant rate and independent increments. Hypergeometric sampling is without replacement and includes a finite-population correction. Negative binomial extends geometric waiting times; multinomial handles several categories; discrete uniform handles equally likely finite values. Choose by mechanism, then check independence, constant rate, overdispersion, and zeros.

## Independent exercises

### A. Fluency

- **8.01:** For Poisson \(\lambda=4\), find \(P(X=0)\).
- **8.02:** For Poisson \(\lambda=4\), find \(P(X=1)\).
- **8.03:** For Poisson \(\lambda=2\), find \(P(X\le1)\).
- **8.04:** For Poisson \(\lambda=9\), find the mean, variance, and SD.
- **8.05:** Events occur at 6 per hour. Find \(\lambda\) for a 30-minute interval and for a 2-hour interval.

### B. Understanding

- **8.06:** Under what conditions is a binomial distribution approximated by a Poisson distribution?
- **8.07:** A population has 10 items, 3 special; draw 5 without replacement. Find the expected number special.
- **8.08:** For the same population and sample, find the hypergeometric variance.
- **8.09:** For a negative binomial waiting time to the second success with \(p=0.5\), find \(P(Y=3)\).

### C. Error analysis

- **8.10:** In 5 independent trials with category probabilities \(0.2,0.3,0.5\), find the probability of counts \((1,1,3)\).
- **8.11:** Find the mean and variance of a discrete uniform variable on \(1,\dots,6\).
- **8.12:** A call centre receives bursts of calls when a radio show ends. Is a constant-rate Poisson model likely to be adequate? Explain.

### D. Applications

- **8.13:** Under a Poisson model, are counts in two disjoint time intervals independent? What does this imply about a model with a daily rush hour?
- **8.14:** A count data set has mean 3 and variance 12. What does this suggest about the Poisson model?
- **8.15:** A binomial has \(n=1000\), \(p=0.002\). Would a Poisson approximation with \(\lambda=2\) be reasonable? Why?

### E. Transfer and review

- **8.16:** A rare disease occurs at 5 cases per 100,000 people. For a town of 20,000, find the Poisson mean and the probability of zero cases.
- **8.17:** Calls arrive at 3 per 10 minutes. Find the probability of at least one call in 10 minutes.

### F. Optional challenge

- **8.18:** A batch has 0.5 defects on average. Under a Poisson model, find the probability of no defects.
- **8.19:** A simulation draws 10,000 Poisson values with \(\lambda=3\). What mean and variance should the simulated values have approximately? What would a much larger simulated variance suggest?
- **8.20:** Patients arrive in clusters because a clinic shuttle brings several at once. Explain why a Poisson arrival model may understate variability.



---

# 9. Continuous Models and the Normal Distribution

**Starting point:** Histograms, area, standard deviation, and z-scores.

**Destination:** Read a density as height with probability as area, use the uniform and normal models, standardise and un-standardise values, and judge when a normal model is inappropriate.

## Readiness check

- **9.R1:** Find the z-score of 70 when the mean is 60 and the SD is 5.
- **9.R2:** What is the total area under a probability density curve?
- **9.R3:** In a normal model, approximately what percentage of values lie within one SD of the mean?

Review percentages and the normal curve's shape from Volume 3 if needed.

## 9.1 Density is not probability

A continuous random variable can take values in an interval. The probability of any exact value is zero; probabilities are assigned to intervals. A **probability density function** \(f(x)\) is a nonnegative function whose area over an interval gives probability:

\[
P(a<X<b)=\text{area under }f\text{ from }a\text{ to }b.
\]

The total area is 1. This is the continuous analogue of summing probabilities, but the mechanics are area rather than a finite sum.

:::figure density-area
The shaded area is a probability. The height of the density is not itself a probability, and a density can exceed 1 over a short interval.
:::

Because exact-point probabilities are zero, \(P(a<X<b)=P(a\le X\le b)\) for continuous variables. This is not true for discrete variables.

The **cumulative distribution function** is \(F(x)=P(X\le x)\), the area to the left of \(x\). It increases from 0 to 1.

## 9.2 The continuous uniform model

A continuous uniform variable on \([a,b]\) has constant density

\[
f(x)=\frac{1}{b-a},\qquad a\le x\le b.
\]

The rectangle has area \((b-a)\cdot 1/(b-a)=1\). For \(a\le c<d\le b\),

\[
P(c<X<d)=\frac{d-c}{b-a}.
\]

The mean is \((a+b)/2\), and the variance is \((b-a)^2/12\); the SD is \((b-a)/\sqrt{12}\).

:::figure uniform-density
A uniform density on 2 to 10 has height \(1/8\). The probability of an interval is its length divided by 8.
:::

A uniform model says every subinterval of the same length has the same probability. It is a model, not a default for “we know nothing.” Real waiting times are often not uniform: short waits may be more likely than long ones, or arrivals may cluster.

## 9.3 The normal model

A **normal** random variable with mean \(\mu\) and SD \(\sigma\) has a symmetric bell-shaped density. The parameters are the centre and the spread. The total area is 1, and the curve extends indefinitely in both directions, approaching zero in the tails.

The **empirical rule** for a normal model is:

- about 68% of values lie within \(\mu\pm\sigma\);
- about 95% within \(\mu\pm2\sigma\);
- about 99.7% within \(\mu\pm3\sigma\).

These are approximations to the normal distribution, not universal facts about every data set.

:::figure normal-empirical
The 68–95–99.7 rule describes areas under a normal curve. It is not a claim that all data are normal.
:::

### Standardisation

If \(X\sim N(\mu,\sigma^2)\), then

\[
Z=\frac{X-\mu}{\sigma}
\]

has a **standard normal** distribution with mean 0 and SD 1. Standardisation converts a value to “how many SDs from the mean.”

Conversely, a z-score maps back to the original scale:

\[
x=\mu+z\sigma.
\]

This inverse mapping is used for percentiles and cut-offs. Units are preserved: if \(X\) is in centimetres, \(x\) is in centimetres, while \(z\) is unitless.

## 9.4 Using a supplied normal table

This book supplies standard normal probabilities rather than deriving them by integration. A table typically gives \(\Phi(z)=P(Z\le z)\) for \(z\ge0\). By symmetry,

\[
P(Z<-z)=P(Z>z)=1-\Phi(z).
\]

For example, from a standard table:

\[
\Phi(1.5)=0.9332,\qquad
\Phi(1.1)=0.8643,\qquad
\Phi(2)=0.9772.
\]

Then

\[
P(Z>1.5)=1-0.9332=0.0668,
\]

\[
P(-1<Z<2)=\Phi(2)-\Phi(-1)=0.9772-0.1587=0.8185.
\]

:::figure z-curve
A tail area is a normal probability. The table value is supplied; the calculation is subtraction and symmetry, not calculus.
:::

### Worked example: adult heights

Suppose adult heights are modelled as normal with mean 170 cm and SD 8 cm. The probability a randomly chosen adult is shorter than 178 cm is

\[
P(X<178)=P\left(Z<\frac{178-170}{8}\right)
=P(Z<1)=0.8413.
\]

The probability of being taller than 186 cm is

\[
P(Z>2)=1-0.9772=0.0228.
\]

These are model-based probabilities. If the height distribution is skewed or contains distinct subpopulations, the normal model can be poor in the tails even if it fits near the centre.

## 9.5 Inverse normal calculations

To find the value with a given left-tail probability, find the corresponding z from the table and convert back:

\[
x=\mu+z\sigma.
\]

For a 90th percentile, the supplied standard normal value is \(z\approx1.2816\). With \(\mu=70\) and \(\sigma=8\),

\[
x=70+1.2816(8)=80.25.
\]

So about 90% of values lie below 80.25 under the model. The result is a model-based quantile, not a guarantee about any particular sample.

## 9.6 Normal approximation to the binomial

For large \(n\), a binomial count \(X\sim\text{Binomial}(n,p)\) is approximately normal with

\[
\mu=np,\qquad \sigma=\sqrt{np(1-p)}.
\]

Because the binomial is discrete, a **continuity correction** improves the approximation. For \(P(45\le X\le55)\) with \(n=100,p=0.5\), use the interval from 44.5 to 55.5:

\[
z_1=\frac{44.5-50}{5}=-1.1,\qquad
z_2=\frac{55.5-50}{5}=1.1.
\]

The approximate probability is \(\Phi(1.1)-\Phi(-1.1)=0.8643-0.1357=0.7286\).

:::figure normal-approx
The normal curve approximates the binomial bars. The continuity correction accounts for the fact that a bar for integer \(k\) occupies an interval around \(k\).
:::

The approximation is reasonable when \(np\) and \(n(1-p)\) are not too small. A common guideline is at least 5 or 10 for each, but the appropriate cutoff depends on the tail probability being estimated.

## 9.7 Checking normality

A **histogram** or **density plot** shows gross departures: skew, multiple peaks, gaps, and outliers. A **normal quantile–quantile plot** (QQ plot) compares ordered data with normal quantiles. Points close to a straight line suggest approximate normality; systematic curvature suggests skew or heavy tails.

A normal model can be:

- reasonable for measurement errors and sums of many small independent influences;
- poor for incomes, waiting times, and counts, which are nonnegative and often skewed;
- especially unreliable in the tails, where small model errors produce large probability differences;
- inappropriate when the variable is bounded or discrete.

Do not decide normality from a single histogram or a single test. Use plots and context, and ask whether the normal model is being used for a mean (where the central limit theorem may help) or for individual predictions (where distributional shape matters more).

## 9.8 Limitations and honest use

A normal model assigns positive probability to negative values, even when the variable cannot be negative. For a mean far from zero relative to the SD, this tail probability may be negligible; for a mean near zero, it can be substantial and the model is suspect.

The normal distribution is also not a law of nature. “Assume normality” is a modelling decision with consequences. When a transformation or a different model is more appropriate, say so and check the result's sensitivity.

### Guided practice

- **9.G1:** For a uniform variable on \([0,10]\), find \(P(2<X<5)\) and the mean.
- **9.G2:** For a normal model with \(\mu=100\), \(\sigma=15\), find \(P(X<115)\) and \(P(85<X<115)\) using supplied table values.

## Chapter summary

For continuous variables, probability is area under a density. The uniform model has constant density; the normal model is symmetric with parameters \(\mu,\sigma\). Standardise with \(z=(x-\mu)/\sigma\) and invert with \(x=\mu+z\sigma\). The empirical rule and normal table give probabilities without calculus. The normal approximation to the binomial needs large enough expected counts and a continuity correction. Check shape, tails, bounds, and context before trusting a normal model.

## Independent exercises

### A. Fluency

- **9.01:** A uniform density on \([0,8]\) has what constant height?
- **9.02:** For a uniform variable on \([0,10]\), find \(P(X>6)\).
- **9.03:** Find the SD of a uniform variable on \([0,10]\).
- **9.04:** Find the z-score of 85 when \(\mu=70\) and \(\sigma=10\).
- **9.05:** Use the supplied table to find \(P(Z<1.5)\).

### B. Understanding

- **9.06:** Find \(P(Z>-0.5)\).
- **9.07:** Find \(P(-1<Z<2)\).
- **9.08:** What standard normal z-value has left-tail probability about 0.90? (Use the supplied value \(1.2816\).)
- **9.09:** For a normal model with \(\mu=70\), \(\sigma=8\), find the 90th percentile.

### C. Error analysis

- **9.10:** For \(\mu=100\), \(\sigma=15\), find \(P(X>130)\).
- **9.11:** Find \(P(|Z|>2)\).
- **9.12:** A normal model has \(\mu=50\), \(\sigma=5\). What percentage of values lies between 40 and 60 by the empirical rule?

### D. Applications

- **9.13:** For \(X\sim\text{Binomial}(100,0.5)\), approximate \(P(45\le X\le55)\) with a continuity correction.
- **9.14:** Why does a continuity correction use 44.5 and 55.5 rather than 45 and 55?
- **9.15:** A normal QQ plot curves upward at the right. What does this suggest about the data?

### E. Transfer and review

- **9.16:** Why is a normal model often inappropriate for household income?
- **9.17:** State \(P(Z<0)\) and \(P(Z<1)\) from the supplied standard normal table.

### F. Optional challenge

- **9.18:** A length is modelled as normal with mean 170 cm and SD 8 cm. Convert the mean and SD to metres.
- **9.19:** Explain how a density can exceed 1. Give an example.
- **9.20:** A normal model for a positive quantity has mean 2 and SD 3. What practical problem does this create?



---

# 10. Sampling Distributions and the Central Limit Theorem

**Starting point:** Random variables, expectation, variance, and the normal model.

**Destination:** Describe how a statistic varies across repeated samples, compute standard errors for means and proportions, state the central limit theorem with its qualifications, and distinguish the distribution of data from the distribution of a statistic.

## Readiness check

- **10.R1:** Calculate \(\sqrt{25}\).
- **10.R2:** If \(\sigma=10\) and \(n=4\), find \(\sigma/\sqrt n\).
- **10.R3:** Find the mean of \(2,4,6\).

Review the variance of a sum of independent variables from Chapter 6.

## 10.1 Statistics vary from sample to sample

A **statistic** is computed from a sample. If we repeatedly draw samples of size \(n\) from the same population and compute the statistic each time, the values form a distribution. This is the **sampling distribution** of the statistic.

The sampling distribution is not the distribution of the population. It is the distribution of a summary over repeated samples. A population can be strongly skewed while the sampling distribution of the mean is approximately symmetric for large \(n\).

The **standard error (SE)** is the SD of a sampling distribution. It measures how much a statistic typically varies under repeated sampling. It is not the SD of the individual observations.

## 10.2 The sampling distribution of a mean

Let \(X_1,\dots,X_n\) be independent observations from a population with mean \(\mu\) and SD \(\sigma\). The sample mean

\[
\bar X=\frac1n\sum_{i=1}^n X_i
\]

has

\[
E[\bar X]=\mu,\qquad
\operatorname{Var}(\bar X)=\frac{\sigma^2}{n},\qquad
\operatorname{SE}(\bar X)=\frac{\sigma}{\sqrt n}.
\]

The mean is unbiased: its long-run average equals \(\mu\). The spread shrinks like \(1/\sqrt n\). To halve the standard error, quadruple the sample size. This square-root law is why precision has diminishing returns.

When \(\sigma\) is unknown, it is estimated by the sample SD \(s\), giving the **estimated standard error** \(s/\sqrt n\). This is an estimate, with its own uncertainty, especially in small samples.

:::figure se-shrink
The standard error falls as \(1/\sqrt n\). Increasing n from 4 to 16 halves it; increasing from 4 to 100 divides it by 5.
:::

## 10.3 The sampling distribution of a proportion

For \(n\) independent Bernoulli trials with success probability \(p\), the sample proportion \(\hat p=X/n\) has

\[
E[\hat p]=p,\qquad
\operatorname{Var}(\hat p)=\frac{p(1-p)}{n},\qquad
\operatorname{SE}(\hat p)=\sqrt{\frac{p(1-p)}{n}}.
\]

The count \(X\) has mean \(np\) and variance \(np(1-p)\). The proportion divides both by \(n\): the mean by \(n\), the variance by \(n^2\).

For planning, \(p\) may be unknown. The standard error is largest when \(p=0.5\), so using \(p=0.5\) gives a conservative sample-size calculation.

## 10.4 The central limit theorem

The **central limit theorem (CLT)** says, informally:

> Under suitable conditions, the sampling distribution of a sum or mean of many independent, identically distributed random variables is approximately normal, with the mean and variance given by the formulas above, when the sample size is large.

More precisely, for i.i.d. variables with finite mean and variance,

\[
\frac{\bar X-\mu}{\sigma/\sqrt n}
\ \xrightarrow{\text{in distribution}}\ N(0,1)
\]

as \(n\to\infty\).

Three qualifications matter:

1. **The CLT describes the statistic, not the raw data.** A skewed population does not become normal; the distribution of the sample mean becomes closer to normal.
2. **“Large enough” depends on the population.** A symmetric, light-tailed population may need only a small \(n\); a strongly skewed or heavy-tailed population may need much larger \(n\).
3. **Independence or a suitable dependence structure is required.** Clustered or serially correlated data can invalidate the usual \(\sigma/\sqrt n\) formula.

:::figure clt-skew
A skewed exponential population (mean = SD = 4.5) and the approximate sampling distribution of its mean at \(n=25\): normal, centred at \(4.5\), with standard error \(4.5/\sqrt{25}=0.9\). This is a schematic model, not a simulation; the approximation concerns the mean, not individual observations.
:::

The common “\(n\ge30\)” rule is a rough convention, not a theorem. For a population with extreme skew or outliers, 30 observations may be far from enough. For a nearly normal population, even small samples can be approximately normal.

## 10.5 Law of large numbers versus CLT

The **law of large numbers** says that the sample mean converges to the population mean as \(n\) grows. It describes where the sampling distribution centres and that its spread goes to zero.

The **CLT** describes the shape of the fluctuations around that centre at a given large \(n\), after rescaling by \(\sqrt n\). The two statements are compatible: the mean gets close to \(\mu\), and the remaining rescaled error is approximately normal.

The law of large numbers does not say that a small sample will resemble the population, and it does not repair bias. If the sampling mechanism is biased, a larger sample converges to the wrong target.

## 10.6 Finite populations and dependence

When sampling without replacement from a finite population of size \(N\), the standard error of the mean is multiplied by the **finite population correction**:

\[
\sqrt{\frac{N-n}{N-1}}.
\]

If \(n\) is a small fraction of \(N\), the factor is close to 1. If the sample is a large fraction, the correction reduces the SE because there is less unknown variation left.

Clustered sampling is different: observations within a cluster are positively related, so the effective sample size is smaller than the raw count. The usual \(\sigma/\sqrt n\) can be far too small. Design-based or model-based corrections are needed; this volume only flags the issue.

## 10.7 The bootstrap idea

The **bootstrap** estimates a sampling distribution by resampling the observed data with replacement. Each bootstrap sample has the same size as the original, and the statistic is recomputed many times. The spread of the bootstrap statistics approximates the standard error.

The bootstrap is not magic. It treats the observed sample as a stand-in for the population, so it can fail when the sample is tiny, highly dependent, or unrepresentative. It is most trustworthy when the data are approximately independent and the statistic is not dominated by a few extreme values.

## 10.8 Simulation and interpretation

A simulation can illustrate a sampling distribution:

```python
import random, statistics
random.seed(2026)
means = []
for _ in range(10_000):
    sample = [random.gauss(50, 12) for _ in range(36)]
    means.append(statistics.mean(sample))
```

The simulated means should centre near 50 and have SD near \(12/\sqrt{36}=2\). The simulation does not prove the CLT; it demonstrates the theorem's consequences under a specified model. A different population shape would require a different simulation.

### Guided practice

- **10.G1:** For \(p=0.4\) and \(n=100\), find the SE of the sample proportion.
- **10.G2:** For a population with \(\mu=50\), \(\sigma=10\), and a sample of size 25, use the CLT to approximate \(P(\bar X>54)\).

## Chapter summary

A sampling distribution is the distribution of a statistic over repeated samples. The sample mean has mean \(\mu\) and SE \(\sigma/\sqrt n\); the sample proportion has mean \(p\) and SE \(\sqrt{p(1-p)/n}\). The CLT makes the sampling distribution approximately normal under independence, finite variance, and sufficient sample size. The CLT is about statistics, not raw data; the \(n\ge30\) guideline is not universal. Finite populations and clustering change the standard error.

## Independent exercises

### A. Fluency

- **10.01:** Define “sampling distribution of the sample mean.”
- **10.02:** If \(\sigma=12\) and \(n=36\), find the SE of the sample mean.
- **10.03:** By what factor must \(n\) increase to halve the SE of a mean?
- **10.04:** If \(p=0.2\) and \(n=400\), find the SE of the sample proportion.
- **10.05:** State the central limit theorem informally for a sample mean.

### B. Understanding

- **10.06:** Does the CLT imply that the raw population becomes normal as \(n\) grows? Explain.
- **10.07:** Why is “\(n\ge30\)” not a universal guarantee of normality for the sample mean?
- **10.08:** A population is strongly right-skewed. What happens to the shape of the sampling distribution of the mean as \(n\) increases from 2 to 100?
- **10.09:** A finite population has \(N=1000\), and a sample has \(n=100\). Find the finite population correction factor.

### C. Error analysis

- **10.10:** A student says the law of large numbers guarantees that a sample of size 100 is representative of any population. What is wrong?
- **10.11:** Is the sample mean unbiased for the population mean? What does that mean?
- **10.12:** Is the sample proportion unbiased for the population proportion? What is its variance?

### D. Applications

- **10.13:** Explain the bootstrap in one or two sentences.
- **10.14:** Distinguish the SD of individual observations from the SE of the sample mean.
- **10.15:** For a binomial count with \(n=200\), \(p=0.4\), find the SE of the count and the SE of the proportion.

### E. Transfer and review

- **10.16:** What is the sampling distribution of the sample mean when \(n=1\)?
- **10.17:** If the population distribution is symmetric, is the sampling distribution of the mean necessarily symmetric? Explain briefly.

### F. Optional challenge

- **10.18:** A simulation draws 10,000 samples of size 36 from a population with mean 50 and SD 12. What mean and SD should the simulated sample means have approximately?
- **10.19:** A researcher wants the SE of a mean to be 2, with population SD 20. What sample size is needed?
- **10.20:** A survey samples 20 patients from each of 50 clinics and treats all 1,000 as independent. Why can the reported SE be too small?



---

# 11. Estimation and Confidence Intervals

**Starting point:** Sampling distributions, standard errors, and the normal model.

**Destination:** Distinguish an estimator from an estimate, compute and interpret confidence intervals for means and proportions, plan sample sizes, and explain coverage without turning it into a posterior probability.

## Readiness check

- **11.R1:** Compute \(0.5\pm1.96(0.05)\).
- **11.R2:** If \(n=100\), \(\bar x=20\), and \(s=5\), find the estimated standard error of the mean.
- **11.R3:** What does a 95% confidence level describe?

Review standard errors from Chapter 10.

## 11.1 Estimators and estimates

An **estimator** is a rule for using sample data to approximate a population parameter. An **estimate** is the numerical value produced by that rule in one sample.

For a population mean \(\mu\), the sample mean \(\bar X\) is an estimator; \(\bar x=4.7\) is an estimate. For a population proportion \(p\), \(\hat p=X/n\) is an estimator; \(\hat p=0.42\) is an estimate.

An estimator is **unbiased** if its sampling distribution has mean equal to the parameter. Unbiasedness is a long-run property, not a guarantee for one sample. An estimator can be unbiased and still highly variable.

**Efficiency** compares variability among unbiased estimators. A more efficient estimator has a smaller variance for the same sample size. **Mean squared error** combines variance and bias:

\[
\operatorname{MSE}(\hat\theta)
=\operatorname{Var}(\hat\theta)
+\left(\operatorname{Bias}(\hat\theta)\right)^2.
\]

A slightly biased estimator with much lower variance can have lower MSE. Bias is not the only virtue; relevance and robustness matter too.

## 11.2 Standard errors

The standard error is the SD of an estimator's sampling distribution. For a mean with known population SD,

\[
\operatorname{SE}(\bar X)=\frac{\sigma}{\sqrt n}.
\]

When \(\sigma\) is unknown, estimate it with the sample SD:

\[
\widehat{\operatorname{SE}}(\bar X)=\frac{s}{\sqrt n}.
\]

For a proportion,

\[
\operatorname{SE}(\hat p)=\sqrt{\frac{p(1-p)}{n}}.
\]

In practice \(p\) is unknown. A confidence interval uses \(\hat p\) in the standard error, or a conservative value such as 0.5 for planning.

The standard error is not the SD of the data. It describes the variability of the estimate, and it shrinks with sample size.

## 11.3 Confidence intervals

A **confidence interval** is an interval of plausible values produced by a procedure with a stated long-run coverage.

For a mean with known \(\sigma\), an approximate 95% interval is

\[
\bar x\pm1.96\frac{\sigma}{\sqrt n}.
\]

The multiplier 1.96 comes from the standard normal distribution: \(P(-1.96<Z<1.96)\approx0.95\). For other confidence levels, use the corresponding supplied normal critical value.

When \(\sigma\) is unknown and the sample is small, replace 1.96 by a **t critical value** with \(n-1\) degrees of freedom. This book supplies t values in the reference section. The t distribution has heavier tails than the normal, so the interval is wider, reflecting the extra uncertainty in estimating \(\sigma\).

For a proportion, the usual large-sample interval is

\[
\hat p\pm z\sqrt{\frac{\hat p(1-\hat p)}{n}}.
\]

It requires enough successes and failures for the normal approximation to be reasonable. With very few successes or failures, exact or adjusted methods are preferable; this volume flags the issue rather than developing them fully.

### Worked example: a proportion

In a sample of 300 people, 120 support a policy. Then \(\hat p=0.4\), and

\[
\widehat{\operatorname{SE}}=\sqrt{\frac{0.4(0.6)}{300}}
=\sqrt{0.0008}\approx0.0283.
\]

A 95% interval is

\[
0.4\pm1.96(0.0283)
=0.4\pm0.0554
\approx(0.345,\ 0.455).
\]

The estimate is 40%, with a margin of error of about 5.5 percentage points.

### Worked example: a small mean

For \(n=16\), \(\bar x=50\), \(s=8\), the estimated SE is \(8/4=2\). The supplied \(t_{15,0.975}\approx2.131\), so the 95% interval is

\[
50\pm2.131(2)
=50\pm4.262
\approx(45.74,\ 54.26).
\]

Using 1.96 would give a narrower interval and understate uncertainty from estimating \(\sigma\) with only 16 observations.

## 11.4 What coverage means

A 95% confidence interval procedure has approximately 95% **coverage**: if we repeated the sampling and interval construction many times, about 95% of the intervals would contain the fixed parameter.

:::figure ci-coverage
Each horizontal line is an interval from a simulated sample. Most contain the fixed \(\mu\); some miss. Coverage is a property of the procedure over repeated samples.
:::

After the data are observed, the interval is fixed. The parameter is also fixed (though unknown). It is therefore not literally true that “there is a 95% probability that \(\mu\) lies in this particular interval” under the frequentist interpretation. The probability statement refers to the procedure before the data are seen.

A **Bayesian credible interval** can support a posterior probability statement such as “given the model and prior, there is a 95% posterior probability that \(\mu\) lies in this interval.” That is a different quantity, based on different assumptions. A confidence interval and a credible interval can coincide numerically in some models, but their interpretations are not interchangeable.

## 11.5 Margin of error and sample size

The **margin of error** is the half-width of a symmetric interval. For a mean,

\[
m=z\frac{\sigma}{\sqrt n}.
\]

Solving for \(n\),

\[
n=\left(\frac{z\sigma}{m}\right)^2.
\]

For a proportion with planning value \(p\),

\[
n=\frac{z^2p(1-p)}{m^2}.
\]

Always round up. If \(p\) is unknown, use \(p=0.5\) for the largest required sample, or a pilot estimate with justification.

Increasing the confidence level increases the multiplier and widens the interval. Reducing the margin of error requires a larger sample, often much larger because of the square-root relationship.

:::figure ci-width
For fixed data and model, a higher confidence level requires a wider interval. Precision and confidence trade off.
:::

## 11.6 Assumptions and practical issues

A confidence interval is only as credible as its inputs:

- **Random or representative sampling.** A biased sample gives a precise interval around the wrong target.
- **Independence.** Clustered or serial data need a different SE.
- **Model shape.** Means rely on the CLT or approximate normality; proportions rely on enough successes and failures.
- **Known or well-estimated \(\sigma\).** Small samples with unknown \(\sigma\) need t methods.
- **Finite populations.** Use a finite population correction when sampling a large fraction without replacement.
- **Outliers.** The mean and its interval are sensitive to extreme values. Report a median-based interval or a sensitivity analysis when appropriate.
- **Paired data.** Analyse differences within pairs, not two independent groups.

A **bootstrap percentile interval** uses the middle 95% of bootstrap estimates. It can work for statistics without a simple formula, but it inherits the sample's limitations and can fail for small samples or dependent data.

## 11.7 Reporting an interval

Report:

- the estimate and its units;
- the interval and confidence level;
- the sample size and population;
- the method and key assumptions;
- any dependence, clustering, or missing-data concerns;
- a plain-language interpretation that does not claim posterior probability.

“We estimate that 40% of the population supports the policy (95% CI 34.5% to 45.5%)” is clearer than “the probability the true value is in the interval is 95%.”

### Guided practice

- **11.G1:** In a sample of 300, 120 have a property. Construct a 95% confidence interval for \(p\) using 1.96.
- **11.G2:** For \(n=16\), \(\bar x=50\), \(s=8\), and \(t_{15,0.975}=2.131\), construct a 95% interval for \(\mu\).

## Chapter summary

An estimator is a rule; an estimate is a value. Unbiasedness and efficiency describe long-run behaviour. Standard errors measure estimator variability. Confidence intervals combine an estimate with a multiplier and SE. Coverage is a property of the procedure over repeated samples, not a posterior probability for a fixed parameter. Sample-size formulas follow from the margin of error. Check sampling, independence, model shape, outliers, and pairing before trusting an interval.

## Independent exercises

### A. Fluency

- **11.01:** In a sample of 150, 45 have a property. Find \(\hat p\).
- **11.02:** Define bias of an estimator.
- **11.03:** If \(s=14\) and \(n=49\), find the estimated SE of the mean.
- **11.04:** What normal critical value is used for a 95% interval?
- **11.05:** For \(\hat p=0.3\) and \(n=200\), compute the 95% confidence interval using 1.96.

### B. Understanding

- **11.06:** For \(n=100\), \(\bar x=80\), \(s=10\), compute the 95% interval using 1.96.
- **11.07:** When should a t critical value be used instead of 1.96?
- **11.08:** Interpret “95% confidence” correctly in one sentence.
- **11.09:** In a simulation, 95% of intervals contain the true parameter. Does that mean a particular computed interval has a 95% probability of containing it? Explain.

### C. Error analysis

- **11.10:** To halve the margin of error for a mean, by what factor must the sample size change?
- **11.11:** For a 95% proportion interval with margin 0.03 and planning \(p=0.5\), find the required sample size.
- **11.12:** For a 95% mean interval with \(\sigma=10\) and margin 2, find the required sample size.

### D. Applications

- **11.13:** Distinguish a 95% confidence interval from a 95% Bayesian credible interval.
- **11.14:** What happens to a confidence interval's width when the confidence level increases from 90% to 99%?
- **11.15:** Why can a few extreme outliers make a mean confidence interval misleading?

### E. Transfer and review

- **11.16:** A finite population has \(N=500\) and a sample has \(n=100\). What happens to the SE relative to the infinite-population formula?
- **11.17:** For paired before–after measurements, should you analyse the two columns as independent samples or analyse the differences? Explain.

### F. Optional challenge

- **11.18:** Describe a bootstrap percentile interval in two sentences.
- **11.19:** A mean is measured in kilograms and its interval is \((68,74)\). What are the units of the margin of error?
- **11.20:** A report says: “There is a 95% chance the true mean lies between 10 and 12.” Rewrite the statement in frequentist language.



---

# 12. Hypothesis Tests, p-values, and Errors

**Starting point:** Sampling distributions, standard errors, and confidence intervals.

**Destination:** State hypotheses before seeing data, compute a test statistic and p-value under a null model, interpret Type I and Type II errors, distinguish statistical from practical significance, and report tests honestly.

## Readiness check

- **12.R1:** Compute \(z=(52-50)/(10/5)\).
- **12.R2:** For a two-sided test, what p-value corresponds approximately to \(z=1.96\)?
- **12.R3:** If \(\alpha=0.05\), what does a Type I error mean?

Review standard errors and normal tail probabilities from Chapters 9–11.

## 12.1 Hypotheses and test statistics

A **null hypothesis** \(H_0\) is a specific model or parameter value used as a reference. An **alternative hypothesis** \(H_1\) states the departure of interest. Both should be stated before examining the data.

For a population mean with known SD, a common test is

\[
H_0:\mu=\mu_0
\quad\text{versus}\quad
H_1:\mu\ne\mu_0
\]

(two-sided), or \(H_1:\mu>\mu_0\) / \(H_1:\mu<\mu_0\) (one-sided).

The **test statistic** measures how far the estimate is from the null value in standard-error units:

\[
z=\frac{\bar x-\mu_0}{\sigma/\sqrt n}.
\]

Under \(H_0\) and the model assumptions, \(z\) has a known **null distribution**—here, approximately standard normal. The p-value is computed from that distribution.

A one-sided alternative must be justified by the research question before seeing the data. Choosing the side after looking at the estimate is a form of p-hacking.

## 12.2 p-values

The **p-value** is the probability, assuming \(H_0\) and the model, of observing a test statistic at least as extreme as the one computed, in the direction(s) specified by \(H_1\).

For a two-sided normal test with observed \(z\),

\[
p=2P(Z\ge|z|).
\]

For a right-tailed test, \(p=P(Z\ge z)\); for a left-tailed test, \(p=P(Z\le z)\).

A small p-value means the observed result would be unusual if \(H_0\) and the model were true. It does **not** mean:

- \(H_0\) is false with probability \(1-p\);
- \(H_0\) is true with probability \(p\);
- the effect is large or important;
- the model is correct;
- the result will replicate.

:::figure hypothesis-tail
The p-value is a tail area under the null distribution. It is not the probability that the null hypothesis is true.
:::

### Worked example: a two-sided z-test

With \(n=25\), \(\bar x=52\), \(\sigma=10\), and \(H_0:\mu=50\),

\[
z=\frac{52-50}{10/\sqrt{25}}=\frac{2}{2}=1.
\]

The two-sided p-value is

\[
2P(Z\ge1)=2(0.1587)=0.3174.
\]

This is not small. The data are compatible with the null model at conventional significance levels. “Compatible” does not mean the null is proven; a confidence interval may still include values of practical interest.

## 12.3 Significance and decisions

A **significance level** \(\alpha\) is a pre-specified threshold for rejecting \(H_0\). If \(p\le\alpha\), reject \(H_0\); otherwise do not reject.

The level is a policy choice about tolerable false-positive risk, not a law of nature. The phrase “do not reject” is deliberate: failing to find evidence is not proof of no effect.

A result can be **statistically significant** but practically trivial, especially with a huge sample. A result can be **not statistically significant** but practically important, especially with a small sample. Report the estimate, its uncertainty, and the effect size—not only the p-value.

## 12.4 Type I and Type II errors

:::figure errors-power
Two ways to be wrong: reject a true null (Type I) or fail to reject a false null (Type II). Power is the probability of detecting a specified true effect.
:::

- **Type I error:** rejecting \(H_0\) when it is true. Its probability is controlled at \(\alpha\) under the null model.
- **Type II error:** failing to reject \(H_0\) when a particular alternative is true. Its probability is \(\beta\).
- **Power:** \(1-\beta\), the probability of rejecting \(H_0\) when a specified alternative is true.

Power depends on:

- the true effect size;
- the sample size;
- the variability;
- the significance level;
- whether the test is one- or two-sided;
- the assumptions and measurement quality.

Lowering \(\alpha\) reduces Type I errors but generally increases Type II errors for a fixed sample size. Increasing the sample size can improve both, but only if the data are unbiased and the model is adequate.

A **power calculation** should be done during design, not after a non-significant result. “Post hoc power” based on the observed effect is generally uninformative and can be misleading.

## 12.5 Confidence intervals and tests

For a two-sided test at level \(\alpha\), rejecting \(H_0:\mu=\mu_0\) is equivalent (under the same model) to a \(1-\alpha\) confidence interval excluding \(\mu_0\). The interval shows the range of null values that would not be rejected.

This duality is useful: a p-value alone hides the effect size and uncertainty. Report the interval alongside the test.

## 12.6 Multiple comparisons

If many hypotheses are tested, some small p-values will occur by chance. With 20 independent tests and a global null, each at \(\alpha=0.05\), the expected number of false positives is \(20(0.05)=1\). The chance of at least one false positive is

\[
1-(0.95)^{20}\approx0.642.
\]

Pre-specify a primary outcome, adjust for multiplicity, or replicate. Do not scan many subgroup comparisons and report only the smallest p-value as if it were the only test.

## 12.7 Assumptions and reporting

A hypothesis test inherits every assumption of its null model:

- random or representative sampling;
- independence (or a correct dependence model);
- the correct distributional shape or a large enough sample for approximation;
- known \(\sigma\), or an appropriate t procedure when estimated;
- no selective reporting or optional stopping without adjustment.

Report:

- the hypotheses and whether they were pre-specified;
- the test statistic, degrees of freedom if relevant, and p-value;
- the estimated effect and confidence interval;
- the sample size and population;
- assumptions, exclusions, and multiple comparisons;
- an interpretation in subject-matter units.

Do not write “the null hypothesis is true” after a large p-value. Write “the data do not provide strong evidence against the null at the chosen level.”

### Guided practice

- **12.G1:** For \(n=25\), \(\bar x=52\), \(\sigma=10\), test \(H_0:\mu=50\) against a two-sided alternative.
- **12.G2:** Define power and name two factors that increase it.

## Chapter summary

A hypothesis test compares an estimate with a null model using a test statistic and its null distribution. The p-value is a tail probability under the null, not the probability the null is true. \(\alpha\) controls Type I error; \(\beta\) is Type II error; power is \(1-\beta\). Statistical significance is not practical importance. Multiple tests inflate false positives. Intervals show effect size and uncertainty and are dual to two-sided tests. Assumptions and pre-specification determine what a test can support.

## Independent exercises

### A. Fluency

- **12.01:** State \(H_0\) and \(H_1\) for testing whether a new drug changes mean blood pressure compared with placebo.
- **12.02:** A researcher claims a new method increases scores. Should the alternative be one-sided or two-sided?
- **12.03:** For \(n=36\), \(\bar x=105\), \(\sigma=15\), and \(H_0:\mu=100\), compute the z statistic.
- **12.04:** Find the two-sided p-value for \(z=2.5\).
- **12.05:** Find the left-tailed p-value for \(z=-1.2\).

### B. Understanding

- **12.06:** If \(p=0.03\) and \(\alpha=0.05\), what is the decision?
- **12.07:** Define a Type I error.
- **12.08:** Define a Type II error.
- **12.09:** Define power.

### C. Error analysis

- **12.10:** Name two ways to increase power without changing the significance level.
- **12.11:** A report says “\(p=0.04\), so there is a 4% chance the null is true.” Correct the statement.
- **12.12:** A study with 100,000 people finds a statistically significant difference of 0.1 points on a 100-point scale. Is it important? What should be reported?

### D. Applications

- **12.13:** Twenty independent tests are run at \(\alpha=0.05\) under a global null. What is the expected number of false positives? What is the chance of at least one?
- **12.14:** List three assumptions of a one-sample z-test for a mean.
- **12.15:** A 95% confidence interval for a difference excludes 0. What does a two-sided test at \(\alpha=0.05\) conclude?

### E. Transfer and review

- **12.16:** How does increasing the sample size affect the p-value when the true effect is fixed and nonzero?
- **12.17:** Why is an effect size more informative than a p-value alone?

### F. Optional challenge

- **12.18:** Why is a single significant study not proof of a real effect? Give two reasons.
- **12.19:** Explain p-hacking and give one example.
- **12.20:** Write a two-sentence report of a test that includes the estimate, interval, and p-value without overclaiming.



---

# 13. Comparing Groups and Categorical Association

**Starting point:** Proportions, standard errors, confidence intervals, and hypothesis tests.

**Destination:** Compare two proportions, interpret risk differences, relative risks, and odds ratios, conduct and read a chi-square test, and distinguish association from causation in grouped data.

## Readiness check

- **13.R1:** Compute \(0.6-0.4\).
- **13.R2:** Compute \(\sqrt{0.25/100}\).
- **13.R3:** In a table with 100 people and 30% in a category, what is the expected count?

Review two-way tables and the sampling distribution of a proportion from Chapters 5 and 10.

## 13.1 Two proportions

Suppose group 1 has \(x_1\) successes in \(n_1\) trials and group 2 has \(x_2\) in \(n_2\). The sample proportions are

\[
\hat p_1=\frac{x_1}{n_1},\qquad \hat p_2=\frac{x_2}{n_2}.
\]

The **risk difference** is \(\hat p_1-\hat p_2\). It is an absolute difference in proportions, with the same units (or percentage points) as the proportions.

The **relative risk** (risk ratio) is

\[
\mathrm{RR}=\frac{\hat p_1}{\hat p_2}.
\]

It compares how many times more likely the outcome is in group 1. RR = 1.5 means the risk in group 1 is estimated to be 50% higher than in group 2.

The **odds ratio** is

\[
\mathrm{OR}
=\frac{\hat p_1/(1-\hat p_1)}{\hat p_2/(1-\hat p_2)}.
\]

Odds are not probabilities. OR is common in case–control studies and logistic regression; it approximates RR when the outcome is rare.

:::figure two-proportions
Two proportions and their difference. The uncertainty of the difference depends on both sample sizes.
:::

Each measure answers a different question:

- Risk difference: how many percentage points?
- Relative risk: how many times the risk?
- Odds ratio: how do the odds compare?

Report the measure that matches the decision. A risk difference of 0.01 can be a 50% relative increase if the baseline risk is 0.02.

## 13.2 Standard error and test for a difference

For independent groups, the estimated standard error of \(\hat p_1-\hat p_2\) is

\[
\widehat{\operatorname{SE}}
=\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1}
+\frac{\hat p_2(1-\hat p_2)}{n_2}}.
\]

A large-sample confidence interval is

\[
(\hat p_1-\hat p_2)\pm z\,\widehat{\operatorname{SE}}.
\]

For a test of \(H_0:p_1=p_2\), the **pooled** proportion

\[
\hat p=\frac{x_1+x_2}{n_1+n_2}
\]

is used in the null standard error:

\[
\widehat{\operatorname{SE}}_0
=\sqrt{\hat p(1-\hat p)\left(\frac1{n_1}+\frac1{n_2}\right)}.
\]

Then

\[
z=\frac{\hat p_1-\hat p_2}{\widehat{\operatorname{SE}}_0}.
\]

The pooled and unpooled standard errors answer different questions. The pooled version is for testing equality under the null; the unpooled version is for estimating the difference.

### Worked example: 60/100 versus 40/100

\[
\hat p_1=0.6,\quad \hat p_2=0.4,\quad \hat p=0.5.
\]

\[
\widehat{\operatorname{SE}}_0
=\sqrt{0.5(0.5)(1/100+1/100)}
=\sqrt{0.005}\approx0.0707.
\]

\[
z=\frac{0.2}{0.0707}\approx2.83.
\]

The two-sided p-value is about \(0.0047\), so the difference is statistically significant at 5%. The estimated difference is 20 percentage points; the interval should be reported to show plausible magnitudes.

## 13.3 Chi-square test for association

For two categorical variables in a contingency table, the **chi-square test of independence** compares observed counts \(O_{ij}\) with expected counts under no association:

\[
E_{ij}=\frac{(\text{row total}_i)(\text{column total}_j)}{\text{grand total}}.
\]

The statistic is

\[
\chi^2=\sum_{i,j}\frac{(O_{ij}-E_{ij})^2}{E_{ij}}.
\]

Large values indicate that observed counts are far from what independence would predict. Under the null and suitable conditions, the statistic follows approximately a chi-square distribution with

\[
df=(r-1)(c-1)
\]

for an \(r\times c\) table.

:::figure chi-square
Observed counts with expected counts in parentheses. Each cell contributes \((O-E)^2/E\).
:::

### Worked example: a 2×2 table

|  | Outcome A | Outcome B |
|---|---:|---:|
| Group 1 | 30 (25) | 20 (25) |
| Group 2 | 20 (25) | 30 (25) |

Each cell contributes \((30-25)^2/25=1\) or \((20-25)^2/25=1\), so \(\chi^2=4\). With \(df=1\), the p-value is about \(0.0455\). The association is statistically significant at 5%, but the table alone does not establish causation.

## 13.4 Assumptions and small counts

The chi-square approximation requires:

- independent observations (or a valid dependence model);
- categorical outcomes with mutually exclusive categories;
- expected counts that are not too small—often at least 5 in each cell;
- a sampling design that supports the comparison.

With small expected counts, combine categories where scientifically sensible, use an exact test, or collect more data. Do not drop categories merely to make the approximation pass.

For **paired** categorical data—the same individuals measured twice—the observations are dependent. A McNemar-type test on discordant pairs is appropriate, not an independent-groups chi-square.

## 13.5 More than two groups

The chi-square test extends to larger tables. For a quantitative outcome across several groups, **analysis of variance (ANOVA)** tests whether all group means are equal:

\[
H_0:\mu_1=\mu_2=\cdots=\mu_k.
\]

ANOVA compares between-group variability with within-group variability. It assumes independent observations, approximately normal residuals, and similar group variances (or uses robust alternatives). A significant result says that at least one mean differs; it does not identify which pairs differ. That requires planned contrasts or multiplicity-adjusted follow-up tests.

Testing every pair inflates the Type I error rate. With three groups there are three pairwise tests; with five groups there are ten. Adjust or pre-specify comparisons.

## 13.6 Association, confounding, and Simpson's paradox

An association in a table can be produced or reversed by a third variable. **Simpson's paradox** occurs when an association in each subgroup reverses or disappears when the subgroups are combined.

For example, a treatment may look better within each age group but worse overall if it is given mostly to older, higher-risk patients. The aggregate comparison confounds treatment with age. The subgroup analysis suggests the direction, but observational subgroup analyses can themselves be confounded.

Randomisation (Chapter 15) helps balance confounders across groups. With observational data, adjust for measured confounders, check positivity and overlap, and remain cautious about unmeasured confounding. Association is not causation, and a small p-value does not repair a confounded design.

### Guided practice

- **13.G1:** Compare \(60/100\) with \(40/100\) using a two-proportion z-test.
- **13.G2:** A \(2\times2\) table has observed counts \(30,20\) in group 1 and \(20,30\) in group 2. Compute the chi-square statistic and \(df\).

## Chapter summary

Two proportions can be compared by risk difference, relative risk, or odds ratio. The standard error of a difference combines both groups' uncertainty; testing equality uses a pooled proportion. The chi-square test compares observed and expected counts, with \(df=(r-1)(c-1)\), and needs adequate expected counts and independent observations. Paired data need paired methods. ANOVA compares several means but does not identify which differ. Association can be confounded or reversed; design determines what causal claims are credible.

## Independent exercises

### A. Fluency

- **13.01:** Group 1 has proportion 0.45, group 2 has 0.30. Find the risk difference.
- **13.02:** Find the relative risk for the proportions in 13.01.
- **13.03:** For the same groups, with \(n_1=n_2=100\), find the odds ratio.
- **13.04:** Interpret a relative risk of 1.5.
- **13.05:** For \(\hat p_1=0.5\), \(n_1=100\), \(\hat p_2=0.4\), \(n_2=100\), find the unpooled SE of the difference.

### B. Understanding

- **13.06:** With 60 successes in 100 and 40 in 100, find the pooled proportion.
- **13.07:** A 2×2 table has row total 60, column total 50, grand total 200. Find the expected count in that cell.
- **13.08:** If observed is 30 and expected is 25, find the chi-square contribution.
- **13.09:** Find the degrees of freedom for a 2×3 table.

### C. Error analysis

- **13.10:** List three assumptions of the chi-square test of independence.
- **13.11:** A 2×2 table has an expected count of 2 in one cell. What should the analyst consider?
- **13.12:** Why is an ordinary chi-square test inappropriate for paired before–after categorical data?

### D. Applications

- **13.13:** Explain Simpson's paradox in one or two sentences.
- **13.14:** State the null hypothesis of a one-way ANOVA.
- **13.15:** Why does testing all pairwise comparisons without adjustment inflate the Type I error rate?

### E. Transfer and review

- **13.16:** A strong association is found between an exposure and a disease in an observational study. Can we conclude causation? Explain.
- **13.17:** What design feature most directly addresses confounding in a comparison of treatments?

### F. Optional challenge

- **13.18:** A difference in proportions is 0.20 with SE 0.07. Compute the approximate 95% interval and state whether it excludes 0.
- **13.19:** Write a two-sentence report of a two-proportion comparison with a difference and interval.
- **13.20:** A significant chi-square test has \(df=1\). What can and cannot be concluded?



---

# 14. Correlation, Regression, and Prediction

**Starting point:** Scatterplots, sample means, variance, and the idea of a residual.

**Destination:** Compute and interpret correlation, fit and explain a least-squares line, use residuals and \(R^2\), distinguish prediction from causation, and recognise extrapolation, leverage, and regression to the mean.

## Readiness check

- **14.R1:** A line has slope 2 and passes through the point \((\bar x,\bar y)=(3,5)\). Find its intercept.
- **14.R2:** For the line \(y=1+2x\), predict \(y\) at \(x=4\).
- **14.R3:** What is the possible range of a correlation coefficient?

Review scatterplots from Chapter 2 and variance from Chapter 3.

## 14.1 Correlation describes linear association

For paired quantitative data \((x_i,y_i)\), the sample correlation is

\[
r=\frac{1}{n-1}\sum_{i=1}^n
\left(\frac{x_i-\bar x}{s_x}\right)
\left(\frac{y_i-\bar y}{s_y}\right).
\]

It is the average product of the standardized values. Equivalently,

\[
r=\frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}},
\]

where

\[
S_{xx}=\sum_i(x_i-\bar x)^2,\quad
S_{yy}=\sum_i(y_i-\bar y)^2,\quad
S_{xy}=\sum_i(x_i-\bar x)(y_i-\bar y).
\]

Properties:

- \(-1\le r\le1\);
- \(r>0\) indicates positive linear association, \(r<0\) negative;
- \(r\) is unitless and unchanged by adding constants or multiplying either variable by a positive constant;
- \(r=\pm1\) only when all points lie exactly on a line;
- \(r\) measures **linear** association. A strong curved relationship can have \(r\) near 0.

:::figure correlation
The least-squares line summarises a linear pattern. Correlation measures the direction and strength of that linear pattern, not the steepness in the variables' units.
:::

Correlation is not causation. It is also not a complete description: Anscombe's quartet shows data sets with the same correlation, means, and regression line but very different shapes. Always plot.

## 14.2 The least-squares line

A simple linear regression models the conditional mean of \(y\) as

\[
\widehat y=b_0+b_1x.
\]

The **least-squares** estimates minimise the sum of squared vertical residuals

\[
\sum_i (y_i-\widehat y_i)^2.
\]

The slope and intercept are

\[
b_1=\frac{S_{xy}}{S_{xx}},\qquad
b_0=\bar y-b_1\bar x.
\]

The line passes through \((\bar x,\bar y)\). The slope is the estimated change in \(y\) associated with a one-unit increase in \(x\), in the model.

For the three points \((1,2),(2,4),(3,5)\):

\[
\bar x=2,\quad \bar y=\frac{11}{3},\quad S_{xx}=2,\quad S_{xy}=3.
\]

Thus

\[
b_1=\frac32=1.5,\qquad
b_0=\frac{11}{3}-1.5(2)=\frac23.
\]

The fitted line is \(\widehat y=2/3+1.5x\). Predictions at \(x=1,2,3\) are \(13/6,11/3,31/6\), and the residuals are \(-1/6,1/3,-1/6\).

## 14.3 Residuals and \(R^2\)

A **residual** is

\[
e_i=y_i-\widehat y_i.
\]

Residuals are the vertical distances from points to the fitted line. The least-squares line makes their sum zero (with an intercept) and minimises their sum of squares.

The **residual sum of squares** is \(\mathrm{SSE}=\sum e_i^2\). The **total sum of squares** is \(\mathrm{SST}=\sum(y_i-\bar y)^2\). The coefficient of determination is

\[
R^2=1-\frac{\mathrm{SSE}}{\mathrm{SST}}.
\]

For simple linear regression with an intercept, \(R^2=r^2\). It is the fraction of the sample variation in \(y\) explained by the linear model—descriptively, not causally.

\(R^2=0.75\) means 75% of the sample variability in \(y\) is accounted for by the fitted line, leaving 25% in residuals. A high \(R^2\) does not prove a good model: a nonlinear pattern, outliers, or omitted variables can still be present.

:::figure residual-plot
A residual plot shows fitted values on the horizontal axis and residuals on the vertical axis. Curvature, changing spread, or clusters indicate model problems.
:::

## 14.4 Prediction, extrapolation, and uncertainty

A prediction \(\widehat y\) is a model-based estimate, not a guarantee. Prediction uncertainty has two sources:

- uncertainty about the fitted line (parameter uncertainty);
- variability of individual observations around the line (residual variation).

A **confidence interval for the mean response** is narrower than a **prediction interval for an individual observation**, because averaging removes some of the individual noise.

**Extrapolation** is prediction outside the observed range of \(x\). It is risky because the linear relationship may change. A line fitted to ages 20–60 should not be used to predict at age 5 without evidence that the same relationship holds.

A regression line also has an intercept that may be meaningless. If \(x=0\) is outside the data range or physically impossible, the intercept is a mathematical artifact, not necessarily a substantive baseline.

## 14.5 Outliers, leverage, and influence

An **outlier** has a large residual. A point with **high leverage** has an extreme \(x\)-value and can pull the line toward itself. **Influence** combines leverage and the size of the effect on the fitted model.

:::figure leverage
A distant point can change the slope substantially even if the rest of the data are consistent. Always inspect points with high leverage.
:::

Do not delete influential points automatically. Check whether they are data errors, members of a different population, or genuine rare observations. Report the fit with and without them when the conclusion is sensitive.

## 14.6 Lurking variables and causation

A **lurking variable** is unobserved and related to both \(x\) and \(y\). It can create or distort an association. Ice-cream sales and drowning rates correlate because both rise in warm weather; temperature is the lurking variable.

Regression adjusts only for variables included in the model. It cannot adjust for unmeasured confounders. A regression coefficient is a conditional association under the model, not automatically a causal effect.

Causal language requires a design or assumptions: random assignment, a credible natural experiment, or an explicit causal model with untestable assumptions. Chapter 15 develops this.

## 14.7 Nonlinearity, transformations, and regression to the mean

If the scatterplot is curved, a line may be the wrong summary. A residual plot with a systematic curve is a warning. A transformation—such as taking logarithms of positive skewed variables—can sometimes linearise a relationship, but it changes the interpretation of coefficients and predictions.

**Regression to the mean** describes a statistical phenomenon: extreme measurements tend to be followed by less extreme measurements when the correlation is imperfect. If students with the lowest scores are retested, their average score often rises even without an intervention. A treatment evaluated only on the most extreme cases can appear effective because of regression to the mean.

## 14.8 Checking a regression

- Plot the data before fitting.
- Check the form: is a line plausible?
- Inspect residuals for curvature, changing spread, and outliers.
- Check leverage and influence.
- State the units of slope and intercept.
- Report \(R^2\) and residual variability, not only p-values.
- Avoid extrapolation without justification.
- Separate prediction from causal explanation.
- Ask what variables are missing.

A regression is a model with assumptions. The arithmetic of least squares always produces a line; it does not guarantee that the line describes the data or that the coefficients mean what a causal reader might assume.

### Guided practice

- **14.G1:** For \((1,2),(2,4),(3,5)\), find the least-squares slope, intercept, predictions, residuals, SSE, and \(R^2\).
- **14.G2:** Interpret a fitted slope of 1.5 in context.

## Chapter summary

Correlation measures linear association and lies in \([-1,1]\). Least squares chooses the line minimising squared vertical residuals; the slope is \(S_{xy}/S_{xx}\), and the line passes through the means. Residuals diagnose fit; \(R^2\) is the explained fraction of sample variation in simple regression. Prediction has uncertainty and extrapolation is risky. Leverage and influence can change the line. Association is not causation; lurking variables and regression to the mean can mislead.

## Independent exercises

### A. Fluency

- **14.01:** A correlation is \(-0.7\). Describe the direction and strength.
- **14.02:** For points \((1,1),(2,2),(3,3)\), find \(r\).
- **14.03:** What are the units of \(r\) if \(x\) is in metres and \(y\) is in kilograms?
- **14.04:** What happens to the correlation if one point far above the line is added?
- **14.05:** If \(S_{xy}=12\) and \(S_{xx}=6\), find the least-squares slope.

### B. Understanding

- **14.06:** If \(\bar x=4\), \(\bar y=10\), and the slope is 2, find the intercept.
- **14.07:** For \(\widehat y=2+3x\), predict \(y\) at \(x=5\).
- **14.08:** If the observed \(y\) is 20 and the prediction is 17, find the residual.
- **14.09:** Residuals are \(1,-2,1\). Find SSE.

### C. Error analysis

- **14.10:** If SSE \(=20\) and SST \(=80\), find \(R^2\).
- **14.11:** Why is predicting far outside the observed \(x\)-range risky?
- **14.12:** A point has an \(x\)-value far beyond the rest of the data. What is the concern?

### D. Applications

- **14.13:** Give an example of a lurking variable that could create a spurious correlation.
- **14.14:** Does a strong regression association prove that \(x\) causes \(y\)? Explain.
- **14.15:** A residual plot shows a clear U-shape. What does this suggest?

### E. Transfer and review

- **14.16:** A fitted line predicts a negative value for a variable that cannot be negative. What should you check?
- **14.17:** Explain regression to the mean using an example of retesting low scorers.

### F. Optional challenge

- **14.18:** An association is positive overall but negative within each of two groups. What phenomenon is this, and what does it warn about?
- **14.19:** If \(y\) is measured in kilograms and \(x\) in centimetres, what are the units of the slope?
- **14.20:** Critique a report that says “\(R^2=0.92\), so the model is correct.”



---

# 15. Experimental Design and Causal Inference

**Starting point:** Sampling, association, confounding, and regression.

**Destination:** Distinguish association from causation, design a randomised comparison, recognise confounding and bias, and state the assumptions behind a causal claim.

## Readiness check

- **15.R1:** In how many ways can 6 volunteers be split into two groups of 3?
- **15.R2:** What is the purpose of a control group?
- **15.R3:** Define a confounding variable.

Review the distinction between observational studies and experiments from Chapter 1.

## 15.1 Association is not causation

An **association** says that two variables occur together more or less than expected. A **causal** claim says that intervening on one variable would change the other.

The **counterfactual** or **potential outcomes** framework makes this precise. For each unit, imagine two potential outcomes:

- \(Y(1)\): the outcome if the unit receives treatment;
- \(Y(0)\): the outcome if the unit does not.

The causal effect for that unit is \(Y(1)-Y(0)\). We can observe at most one of these for any unit. The fundamental problem of causal inference is that the other is missing.

A randomised experiment makes the groups comparable in distribution, so an average difference can estimate an average causal effect under stated assumptions. An observational comparison can be distorted because the groups differ before treatment.

## 15.2 Randomisation

In a **randomised controlled trial (RCT)**, units are assigned to treatment or control by a random mechanism. Randomisation tends to balance both measured and unmeasured confounders across groups.

:::figure design-flow
Randomisation, a concurrent control, and outcome measurement. The comparison is between groups that were similar before treatment, apart from chance imbalance.
:::

Randomisation does not guarantee perfect balance in one trial. It makes imbalance a matter of chance, which can be quantified. With small samples, important imbalance can still occur; blocking or stratification can help.

A random assignment is not the same as a random sample:

- **Random sampling** supports generalisation from sample to population.
- **Random assignment** supports a causal comparison within the study.
- A study can have one, both, or neither.

An RCT in a narrow volunteer group can estimate a causal effect for that group while generalising poorly. A representative observational survey can describe a population while supporting only limited causal claims.

## 15.3 Control, placebo, and blinding

A **control group** provides a comparison condition. Without it, improvement over time, regression to the mean, or concurrent events can be mistaken for a treatment effect.

A **placebo** is a treatment with no intended active ingredient, designed to make the control condition similar in expectation and experience. The **placebo effect** is real but often modest and variable; it is not a reason to omit controls.

**Blinding** means participants and/or assessors do not know which condition was assigned.

- **Single-blind:** participants do not know.
- **Double-blind:** participants and outcome assessors do not know.
- **Triple-blind:** analysts or other parties are also masked.

Blinding reduces expectancy effects, differential co-interventions, and biased outcome assessment. It is not always possible—surgery and exercise trials are hard to mask—but the limitation should be stated.

## 15.4 Blocking, pairing, and factorial designs

**Blocking** divides units into homogeneous groups (blocks) and randomises within each block. For example, randomise within age groups or within clinics. Blocking can improve precision by removing known sources of variability.

A **matched-pairs** design pairs similar units and randomly assigns one member of each pair to treatment. The analysis focuses on within-pair differences, which can be more precise than an unrelated-groups comparison.

A **factorial** design varies two or more factors together. A \(2\times3\) design has six treatment combinations and can estimate main effects and interactions. It is more efficient than separate one-factor experiments when interactions matter.

**Replication** means repeating the experiment or having multiple independent units per condition. Replication estimates variability and reduces the chance that a single unusual result drives the conclusion. Repeating an analysis on the same data is not replication.

## 15.5 Sample size, power, and practical constraints

A larger sample generally increases power to detect a given effect and narrows confidence intervals. But a large biased sample remains biased. Design calculations should specify:

- the smallest effect worth detecting;
- the outcome variability;
- the planned significance level and power;
- anticipated attrition and noncompliance;
- clustering or pairing.

Stopping a trial early when results look promising can inflate false positives unless the stopping rule is pre-specified and adjusted.

## 15.6 Intention-to-treat and attrition

**Intention-to-treat (ITT)** analyses compare participants according to the group to which they were assigned, regardless of whether they followed the protocol. It preserves the benefit of randomisation and estimates the effect of offering the treatment, not the effect of receiving it.

**Per-protocol** analyses include only those who followed the protocol. They can answer a different question but are vulnerable to selection bias, because compliance may be related to outcome.

**Attrition** is loss of participants after assignment. If dropout differs between groups and is related to the outcome, the comparison is biased. Report attrition by group, reasons, and sensitivity analyses. Imputing missing outcomes requires assumptions; deleting incomplete cases can bias results.

## 15.7 External validity and human behaviour

**Internal validity** concerns whether the comparison is credible within the study. **External validity** concerns whether the result generalises to other populations, settings, times, and implementations.

A treatment that works in a tightly monitored trial may fail in routine practice. Participants in trials are often healthier, more motivated, or differently selected than the target population.

The **Hawthorne effect** is a change in behaviour caused by being observed, not by the treatment itself. It can contaminate both arms, and it is one reason to include credible control conditions and objective outcomes.

## 15.8 Natural experiments and observational causal methods

When randomisation is unethical or impossible, researchers use:

- **natural experiments** (policy changes, lotteries, geographic boundaries);
- **instrumental variables**;
- **regression discontinuity**;
- **difference-in-differences**;
- **matching or weighting** on measured confounders.

These methods can support causal claims under strong assumptions—for example, that the instrument affects the outcome only through the treatment, or that unmeasured confounders are parallel over time. The assumptions must be stated and defended; the method's label does not guarantee validity.

:::figure confounding
A common cause creates a back-door path. Adjusting for measured confounders can block some paths, but unmeasured confounding remains a threat.
:::

## 15.9 Ethics and responsible conduct

Human and animal research requires:

- informed consent or a justified waiver;
- minimisation of harm and a favourable risk–benefit balance;
- privacy protection and secure data handling;
- fair selection of participants;
- independent ethics review;
- transparent registration and reporting;
- a plan for dissemination, including negative results.

Randomisation is ethical only when there is genuine uncertainty about which condition is better—**equipoise**—and when participants are properly informed. A causal question does not override these obligations.

### Guided practice

- **15.G1:** Design a randomised experiment to compare two teaching methods with 60 volunteers.
- **15.G2:** A study finds coffee drinkers have higher lung-cancer rates. Name a plausible confounder and explain how it distorts the comparison.

## Chapter summary

Causal claims compare potential outcomes, only one of which is observed. Random assignment supports causal inference by balancing confounders; random sampling supports generalisation. Control, placebo, and blinding reduce bias. Blocking, pairing, factorial designs, and replication improve precision and coverage. ITT preserves randomisation; attrition threatens it. External validity is separate from internal validity. Natural experiments require explicit assumptions. Ethics constrain what may be done, not merely how analysis is reported.

## Independent exercises

### A. Fluency

- **15.01:** In a drug trial, what is the treatment group and what is the control group?
- **15.02:** What is the main purpose of random assignment?
- **15.03:** A study finds that people who exercise more have fewer heart attacks. Name a plausible confounder.
- **15.04:** What is the purpose of a placebo?
- **15.05:** Define double-blind.

### B. Understanding

- **15.06:** How does blocking differ from randomisation?
- **15.07:** Describe a matched-pairs design for comparing two shoes.
- **15.08:** How many conditions are in a \(2\times3\) factorial design?
- **15.09:** Why is replication important?

### C. Error analysis

- **15.10:** How does increasing sample size generally affect power?
- **15.11:** What is intention-to-treat, and why does it preserve randomisation?
- **15.12:** Why can differential attrition bias a trial?

### D. Applications

- **15.13:** Distinguish internal validity from external validity.
- **15.14:** What is the Hawthorne effect?
- **15.15:** Give an example of a natural experiment.

### E. Transfer and review

- **15.16:** Rewrite “the supplement prevents colds” as an association claim when the evidence is observational.
- **15.17:** Name two ethical requirements for a randomised trial with human participants.

### F. Optional challenge

- **15.18:** What is a pilot study, and what can it estimate?
- **15.19:** A programme is evaluated by comparing volunteers who joined with people who did not. List two threats to a causal conclusion.
- **15.20:** Write a short report of an RCT that states the estimand, comparison, and one limitation.



---

# 16. Responsible Inference and Statistical Computing

**Starting point:** The full sequence: data, probability, models, inference, regression, and design.

**Destination:** Use simulation and computation without confusing them with evidence, communicate uncertainty honestly, recognise selective and biased reporting, and conduct a reproducible, ethically aware analysis.

## Readiness check

- **16.R1:** What does a random seed do in a simulation?
- **16.R2:** A simulation repeats an experiment 1,000 times and records 350 successes. Estimate the success probability.
- **16.R3:** Why is a simulation not an exact mathematical proof?

Review the simulation examples from earlier chapters.

## 16.1 A reproducible analysis workflow

A defensible analysis is more than a final number. A useful workflow:

1. **State the question and estimand.** What population, outcome, comparison, and time horizon?
2. **Document the data source and selection.** Who is included, who is missing, and how were variables measured?
3. **Write a analysis plan.** Primary outcome, model, exclusions, and sensitivity analyses.
4. **Inspect the data before modelling.** Types, ranges, duplicates, missingness, and impossible values.
5. **Fit and check.** Residuals, assumptions, influence, and calibration.
6. **Quantify uncertainty.** Standard errors, intervals, or posterior intervals.
7. **Run sensitivity analyses.** What changes if a questionable choice is altered?
8. **Report honestly.** Include limitations, negative results, and deviations from the plan.

The order matters. Choosing the model after seeing which result is significant turns confirmation into exploration.

## 16.2 Simulation as a model calculator

A simulation has four ingredients:

- a **model** with stated parameters;
- a **random mechanism** or pseudo-random generator;
- a **summarisation rule** (mean, proportion, interval coverage, etc.);
- a **repetition count** \(B\).

:::figure simulation-loop
Simulation generates synthetic data from a model, summarises it, and repeats. It shows what the model implies; it does not establish that the model is true.
:::

For a Bernoulli simulation with true \(p=0.3\) and \(B=10{,}000\), the estimated probability \(\hat p\) has Monte Carlo standard error approximately

\[
\sqrt{\frac{p(1-p)}{B}}
=\sqrt{\frac{0.3(0.7)}{10{,}000}}
\approx0.0046.
\]

The estimate is therefore uncertain at the fourth decimal place, even though the computer reports many digits. More repetitions reduce Monte Carlo error, but they do not remove model error or bias.

A **seed** sets the pseudo-random sequence. It makes a run reproducible; it does not make the sample representative of reality. Different seeds should give similar answers within Monte Carlo error if \(B\) is large and the model is fixed.

## 16.3 Exact calculation, simulation, and reality

Three different things are often confused:

1. **Exact calculation:** solve the model analytically. For a fair coin, \(P(HH)=1/4\).
2. **Simulation:** approximate the model by repeated random draws. It has Monte Carlo error.
3. **Empirical data:** observe the real world. It has sampling, measurement, and design limitations.

A simulation can check an exact calculation or explore a model too complex for a formula. It cannot tell you whether the model matches reality. Empirical data can test a model, but only within the study's design and measurement limits.

## 16.4 Exploratory and confirmatory analysis

**Exploratory analysis** generates hypotheses. **Confirmatory analysis** tests pre-specified hypotheses. Both are legitimate, but they must be labelled.

Problems arise when exploration is presented as confirmation:

- testing many outcomes and reporting the significant one;
- choosing subgroups after seeing the data;
- changing the outcome or model until \(p<0.05\);
- stopping when the result looks favourable;
- excluding observations using a rule invented after inspection.

This is **p-hacking** or the **garden of forking paths**. The p-value no longer has its nominal meaning because the reported analysis was selected from many possibilities.

:::figure p-curve
Selective reporting distorts the distribution of reported p-values. A literature dominated by just-significant results is a warning sign, not proof of a real effect.
:::

A pre-analysis plan, registered report, or clear separation between exploration and confirmation reduces the problem. It does not eliminate it; deviations must be reported.

## 16.5 Publication and reporting bias

**Publication bias** occurs when studies with significant or favourable results are more likely to be published, cited, or submitted. The published literature can then overstate effects.

**Selective outcome reporting** occurs within a study: several outcomes are measured, but only the favourable ones are reported. **Spin** is a related problem in abstracts and press releases.

Funnel plots, trial registries, and meta-analytic methods can detect or adjust for some biases, but none is a complete remedy. The most important safeguard is transparency before and after the analysis.

## 16.6 Frequentist and Bayesian reasoning

Frequentist inference treats parameters as fixed and evaluates procedures by their long-run behaviour: coverage, Type I error, power.

Bayesian inference treats parameters as having a prior distribution and updates it to a posterior using the likelihood:

\[
p(\theta\mid\text{data})\propto p(\theta)p(\text{data}\mid\theta).
\]

It can answer questions such as “what is the posterior probability that the effect is positive?” under the model and prior. That is not the same as a p-value or a frequentist confidence interval.

The prior is an assumption. A vague prior is not the same as no assumption, and a prior can matter when data are sparse. **Prior sensitivity analysis** refits under several reasonable priors and reports how conclusions change.

Neither framework is universally superior. The question, the design, and the audience determine which is appropriate. Mixing interpretations—using a confidence interval as if it were a posterior interval—is a common error.

## 16.7 Prediction, explanation, and algorithmic fairness

A model can predict well without explaining causation. A spam filter may predict accurately from word frequencies; that does not mean those words cause spam.

Predictive models require:

- validation on data not used for fitting;
- performance measures appropriate to the decision;
- calibration, not only discrimination;
- stability under distribution shift;
- monitoring after deployment.

**Algorithmic bias** can arise from biased training data, proxy variables, label choices, and feedback loops. A model that predicts credit risk from postcode may reproduce historical discrimination. Removing a sensitive variable is not enough if correlated proxies remain.

**Data privacy** requires more than deleting names. Small groups, linkage with other data sets, and model memorisation can reveal individuals. Collect only what is needed, secure it, and assess re-identification risk.

## 16.8 Missing data and sensitivity

Missingness can be:

- **missing completely at random (MCAR):** unrelated to any variable;
- **missing at random (MAR):** related to observed variables but not to the missing value after conditioning;
- **missing not at random (MNAR):** related to the unobserved value itself.

Complete-case analysis can bias results unless missingness is MCAR and the loss is small. Multiple imputation and model-based methods can help under MAR, but they rely on assumptions. Report the amount and pattern of missingness, and run sensitivity analyses.

## 16.9 Auditing a causal claim

Ask:

1. What is the estimated causal effect, in units?
2. What is the comparison, and who is in each group?
3. Was assignment randomised? If not, what confounders are measured?
4. What unmeasured confounders remain plausible?
5. Does the timing support the claimed direction?
6. Is there a dose–response or replication across designs?
7. Do sensitivity analyses change the conclusion?
8. Does the claim generalise beyond the study population?

A causal claim without these answers is at best a hypothesis.

## 16.10 Reproducibility and reporting

A reproducible analysis records:

- data version and source;
- code and software versions;
- random seeds;
- exclusions and transformations;
- model specification and sensitivity analyses;
- the exact output behind each reported number.

A **pre-registration** states hypotheses and analyses before data collection or analysis. It reduces, but does not eliminate, selective reporting. A **registered report** adds peer review before the results are known.

A report should distinguish:

- what was planned versus exploratory;
- statistical significance versus practical importance;
- association versus causation;
- the study population versus the target population;
- what is known versus what is assumed.

### Guided practice

- **16.G1:** Design a simulation to check whether a die is fair. State the model, repetitions, summary, and seed policy.
- **16.G2:** A simulation of 10,000 rolls gives face proportions close to \(1/6\). Interpret the result and its limits.

## Chapter summary

Simulation is a model calculator with Monte Carlo error, not evidence about reality. Reproducibility requires documented data, code, seeds, and choices. Exploratory and confirmatory analyses must be distinguished. Publication and selective reporting bias distort the literature. Frequentist and Bayesian inferences answer different questions and rest on different assumptions. Prediction, explanation, fairness, privacy, and missing data each require explicit treatment. Causal and general claims need design and sensitivity analysis, not only a small p-value.

## Independent exercises

### A. Fluency

- **16.01:** List the four ingredients of a simulation.
- **16.02:** For \(B=1{,}000\) and estimated \(p=0.3\), compute the approximate Monte Carlo SE.
- **16.03:** What is the purpose of a random seed?
- **16.04:** Name three items that should be recorded for reproducibility.
- **16.05:** Define p-hacking in one sentence.

### B. Understanding

- **16.06:** What is selective outcome reporting?
- **16.07:** What is publication bias?
- **16.08:** Why must a model's assumptions be stated even if the fit looks good?
- **16.09:** Rewrite “the result is significant, so the effect is large” to communicate uncertainty and effect size.

### C. Error analysis

- **16.10:** State one key difference between a frequentist confidence interval and a Bayesian credible interval.
- **16.11:** What is prior sensitivity analysis?
- **16.12:** How can an algorithm be biased even if a sensitive variable is removed?

### D. Applications

- **16.13:** Why is deleting names not sufficient for anonymisation?
- **16.14:** Distinguish MCAR, MAR, and MNAR in one sentence each.
- **16.15:** List three questions to ask before accepting a causal claim.

### E. Transfer and review

- **16.16:** Distinguish a confidence interval for a mean response from a prediction interval for an individual observation.
- **16.17:** Why can a literature of significant results overstate effects?

### F. Optional challenge

- **16.18:** What is pre-registration, and what does it not guarantee?
- **16.19:** Write five items for a statistical report checklist.
- **16.20:** A company reports that its model “predicts employee performance with 90% accuracy.” List four questions you would ask before using it for hiring.



---

# Quick Reference · Glossary, Symbols, and Tables

## Data and sampling

- **Case / unit:** the entity measured. **Variable:** a measured characteristic.
- **Categorical:** nominal (unordered labels) or ordinal (ordered labels). **Quantitative:** discrete (counts) or continuous (measurements).
- **Population:** the complete target set. **Sample:** the observed subset.
- **Parameter:** population quantity (\(\mu,p,\sigma\)). **Statistic:** sample quantity (\(\bar x,\hat p,s\)).
- **SRS:** every set of \(n\) distinct units equally likely. **Stratified:** sample within every stratum. **Cluster:** sample whole groups. **Systematic:** every \(k\)th unit after a random start.
- **Bias:** systematic difference from the target. **Undercoverage, nonresponse, voluntary response, wording, measurement bias:** common sources.
- **Observational study:** no assignment of treatment. **Experiment:** researcher assigns treatment.

## Centre, position, and spread

\[
\bar x=\frac1n\sum_i x_i,\qquad
s^2=\frac{1}{n-1}\sum_i(x_i-\bar x)^2,\qquad
s=\sqrt{s^2}.
\]

Population variance uses denominator \(N\). Median: middle ordered value, or average of the two middle values. Quartiles here use the median-of-halves convention. \(\mathrm{IQR}=Q_3-Q_1\). Potential outliers lie outside \(Q_1-1.5\mathrm{IQR}\) or \(Q_3+1.5\mathrm{IQR}\).

\[
z=\frac{x-\bar x}{s},\qquad
\mathrm{CV}=\frac{s}{\bar x}\quad(\bar x\ne0).
\]

## Probability

\[
P(A^c)=1-P(A),\qquad
P(A\cup B)=P(A)+P(B)-P(A\cap B).
\]

Mutually exclusive: \(P(A\cap B)=0\). Independent: \(P(A\cap B)=P(A)P(B)\). With positive probabilities, mutually exclusive events are not independent.

\[
P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad
P(A\cap B)=P(B)P(A\mid B).
\]

\[
P(A)=\sum_iP(B_i)P(A\mid B_i),\qquad
P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{\sum_iP(B_i)P(A\mid B_i)}.
\]

Counting:

\[
{}_nP_r=\frac{n!}{(n-r)!},\qquad
\binom nr=\frac{n!}{r!(n-r)!}.
\]

## Random variables

\[
E[X]=\sum_i x_iP(X=x_i),\qquad
\operatorname{Var}(X)=E[(X-E[X])^2]=E[X^2]-(E[X])^2.
\]

\[
E[aX+b]=aE[X]+b,\qquad
\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X).
\]

\[
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y).
\]

For independent variables, covariance is zero and variances add, including for \(X-Y\).

\[
\operatorname{Cov}(X,Y)=E[XY]-E[X]E[Y],\qquad
\rho=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}.
\]

## Discrete models

- **Bernoulli:** \(P(X=1)=p\), \(E[X]=p\), \(\operatorname{Var}(X)=p(1-p)\).
- **Binomial:** \(P(X=k)=\binom nk p^k(1-p)^{n-k}\), \(E[X]=np\), \(\operatorname{Var}(X)=np(1-p)\).
- **Geometric:** \(P(T=t)=(1-p)^{t-1}p\), \(E[T]=1/p\), memoryless.
- **Poisson:** \(P(X=k)=e^{-\lambda}\lambda^k/k!\), \(E[X]=\operatorname{Var}(X)=\lambda\).
- **Hypergeometric:** \(P(X=k)=\binom Kk\binom{N-K}{n-k}/\binom Nn\), \(E[X]=nK/N\).
- **Negative binomial:** \(P(Y=y)=\binom{y-1}{r-1}p^r(1-p)^{y-r}\), waiting time to \(r\)th success.

## Continuous models and the normal distribution

For a density \(f\), \(P(a<X<b)\) is the area under \(f\). Total area is 1. A density may exceed 1.

Uniform on \([a,b]\): density \(1/(b-a)\), mean \((a+b)/2\), variance \((b-a)^2/12\).

Normal \(N(\mu,\sigma^2)\):

\[
z=\frac{x-\mu}{\sigma},\qquad
x=\mu+z\sigma.
\]

About 68% within \(\mu\pm\sigma\), 95% within \(\mu\pm2\sigma\), 99.7% within \(\mu\pm3\sigma\). Standard normal probabilities are supplied in the table below; no calculus is required.

Normal approximation to Binomial: \(\mu=np\), \(\sigma=\sqrt{np(1-p)}\), with a continuity correction when appropriate.

## Sampling distributions

\[
\operatorname{SE}(\bar X)=\frac{\sigma}{\sqrt n},\qquad
\widehat{\operatorname{SE}}(\bar X)=\frac{s}{\sqrt n},
\]

\[
\operatorname{SE}(\hat p)=\sqrt{\frac{p(1-p)}{n}},\qquad
\widehat{\operatorname{SE}}(\hat p)=\sqrt{\frac{\hat p(1-\hat p)}{n}}.
\]

Finite population correction for sampling without replacement: \(\sqrt{(N-n)/(N-1)}\).

The CLT says the sampling distribution of a mean or sum is approximately normal for large \(n\), under independence and finite variance. It describes the statistic, not the raw data. The \(n\ge30\) rule is a convention, not a universal cutoff.

## Estimation and confidence intervals

\[
\bar x\pm z\frac{\sigma}{\sqrt n},\qquad
\hat p\pm z\sqrt{\frac{\hat p(1-\hat p)}{n}}.
\]

For small samples with unknown \(\sigma\), use \(t_{n-1}\) instead of \(z\). A 95% confidence interval has approximately 95% coverage over repeated samples; it is not a 95% posterior probability for a fixed parameter.

Margin of error \(m\):

\[
n=\left(\frac{z\sigma}{m}\right)^2
\quad\text{for a mean},\qquad
n=\frac{z^2p(1-p)}{m^2}
\quad\text{for a proportion}.
\]

## Tests and errors

\[
z=\frac{\bar x-\mu_0}{\sigma/\sqrt n}
\]

is a common one-sample statistic. The p-value is the probability, assuming \(H_0\) and the model, of a result at least as extreme in the direction of \(H_1\).

- Type I error: reject a true \(H_0\); probability \(\alpha\).
- Type II error: fail to reject a false \(H_0\); probability \(\beta\).
- Power: \(1-\beta\).

A two-sided test at level \(\alpha\) rejects exactly when the corresponding \(1-\alpha\) confidence interval excludes the null value, under the same model.

## Comparing groups and categorical association

Risk difference: \(\hat p_1-\hat p_2\). Relative risk: \(\hat p_1/\hat p_2\). Odds ratio:

\[
\mathrm{OR}=\frac{\hat p_1/(1-\hat p_1)}{\hat p_2/(1-\hat p_2)}.
\]

Unpooled SE of a difference:

\[
\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1}+\frac{\hat p_2(1-\hat p_2)}{n_2}}.
\]

Chi-square:

\[
E_{ij}=\frac{(\text{row}_i)(\text{col}_j)}{\text{total}},\qquad
\chi^2=\sum_{ij}\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\qquad
df=(r-1)(c-1).
\]

Expected counts should generally be at least 5; otherwise use exact or combined-category methods.

## Correlation and regression

\[
r=\frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}},\qquad
b_1=\frac{S_{xy}}{S_{xx}},\qquad
b_0=\bar y-b_1\bar x.
\]

\[
e_i=y_i-\widehat y_i,\qquad
R^2=1-\frac{\mathrm{SSE}}{\mathrm{SST}}.
\]

For simple linear regression with an intercept, \(R^2=r^2\). Correlation and regression describe association under a model; neither establishes causation. Extrapolation, leverage, residual patterns, and unmeasured confounding must be checked.

## Design and causation

- Random **sampling** supports generalisation; random **assignment** supports causal comparison.
- Control, placebo, blinding, blocking, pairing, factorial designs, and replication reduce different threats.
- Intention-to-treat preserves randomisation; per-protocol analyses answer a different question.
- Attrition, noncompliance, and unmeasured confounding threaten causal claims.
- Natural experiments require explicit assumptions (for example, parallel trends or exclusion restrictions).

## Standard normal table

Entries are \(\Phi(z)=P(Z\le z)\) for \(z\ge0\). For negative \(z\), use \(\Phi(-z)=1-\Phi(z)\).

| z | .00 | .01 | .02 | .03 | .04 | .05 | .06 | .07 | .08 | .09 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | .5000 | .5040 | .5080 | .5120 | .5160 | .5199 | .5239 | .5279 | .5319 | .5359 |
| 0.1 | .5398 | .5438 | .5478 | .5517 | .5557 | .5596 | .5636 | .5675 | .5714 | .5753 |
| 0.2 | .5793 | .5832 | .5871 | .5910 | .5948 | .5987 | .6026 | .6064 | .6103 | .6141 |
| 0.3 | .6179 | .6217 | .6255 | .6293 | .6331 | .6368 | .6406 | .6443 | .6480 | .6517 |
| 0.4 | .6554 | .6591 | .6628 | .6664 | .6700 | .6736 | .6772 | .6808 | .6844 | .6879 |
| 0.5 | .6915 | .6950 | .6985 | .7019 | .7054 | .7088 | .7123 | .7157 | .7190 | .7224 |
| 0.6 | .7257 | .7291 | .7324 | .7357 | .7389 | .7422 | .7454 | .7486 | .7517 | .7549 |
| 0.7 | .7580 | .7611 | .7642 | .7673 | .7704 | .7734 | .7764 | .7794 | .7823 | .7852 |
| 0.8 | .7881 | .7910 | .7939 | .7967 | .7995 | .8023 | .8051 | .8078 | .8106 | .8133 |
| 0.9 | .8159 | .8186 | .8212 | .8238 | .8264 | .8289 | .8315 | .8340 | .8365 | .8389 |
| 1.0 | .8413 | .8438 | .8461 | .8485 | .8508 | .8531 | .8554 | .8577 | .8599 | .8621 |
| 1.1 | .8643 | .8665 | .8686 | .8708 | .8729 | .8749 | .8770 | .8790 | .8810 | .8830 |
| 1.2 | .8849 | .8869 | .8888 | .8907 | .8925 | .8944 | .8962 | .8980 | .8997 | .9015 |
| 1.3 | .9032 | .9049 | .9066 | .9082 | .9099 | .9115 | .9131 | .9147 | .9162 | .9177 |
| 1.4 | .9192 | .9207 | .9222 | .9236 | .9251 | .9265 | .9279 | .9292 | .9306 | .9319 |
| 1.5 | .9332 | .9345 | .9357 | .9370 | .9382 | .9394 | .9406 | .9418 | .9429 | .9441 |
| 1.6 | .9452 | .9463 | .9474 | .9484 | .9495 | .9505 | .9515 | .9525 | .9535 | .9545 |
| 1.7 | .9554 | .9564 | .9573 | .9582 | .9591 | .9599 | .9608 | .9616 | .9625 | .9633 |
| 1.8 | .9641 | .9649 | .9656 | .9664 | .9671 | .9678 | .9686 | .9693 | .9699 | .9706 |
| 1.9 | .9713 | .9719 | .9726 | .9732 | .9738 | .9744 | .9750 | .9756 | .9761 | .9767 |
| 2.0 | .9772 | .9778 | .9783 | .9788 | .9793 | .9798 | .9803 | .9808 | .9812 | .9817 |
| 2.1 | .9821 | .9826 | .9830 | .9834 | .9838 | .9842 | .9846 | .9850 | .9854 | .9857 |
| 2.2 | .9861 | .9864 | .9868 | .9871 | .9875 | .9878 | .9881 | .9884 | .9887 | .9890 |
| 2.3 | .9893 | .9896 | .9898 | .9901 | .9904 | .9906 | .9909 | .9911 | .9913 | .9916 |
| 2.4 | .9918 | .9920 | .9922 | .9925 | .9927 | .9929 | .9931 | .9932 | .9934 | .9936 |
| 2.5 | .9938 | .9940 | .9941 | .9943 | .9945 | .9946 | .9948 | .9949 | .9951 | .9952 |
| 2.6 | .9953 | .9955 | .9956 | .9957 | .9959 | .9960 | .9961 | .9962 | .9963 | .9964 |
| 2.7 | .9965 | .9966 | .9967 | .9968 | .9969 | .9970 | .9971 | .9972 | .9973 | .9974 |
| 2.8 | .9974 | .9975 | .9976 | .9977 | .9977 | .9978 | .9979 | .9979 | .9980 | .9981 |
| 2.9 | .9981 | .9982 | .9982 | .9983 | .9984 | .9984 | .9985 | .9985 | .9986 | .9986 |
| 3.0 | .9987 | .9987 | .9987 | .9988 | .9988 | .9989 | .9989 | .9989 | .9990 | .9990 |
| 3.1 | .9990 | .9991 | .9991 | .9991 | .9992 | .9992 | .9992 | .9992 | .9993 | .9993 |
| 3.2 | .9993 | .9993 | .9994 | .9994 | .9994 | .9994 | .9994 | .9995 | .9995 | .9995 |
| 3.3 | .9995 | .9995 | .9995 | .9996 | .9996 | .9996 | .9996 | .9996 | .9996 | .9997 |
| 3.4 | .9997 | .9997 | .9997 | .9997 | .9997 | .9997 | .9997 | .9997 | .9997 | .9998 |

Selected upper-tail critical values \(z_{1-\alpha/2}\) for two-sided intervals: 90% \(1.6449\), 95% \(1.9600\), 99% \(2.5758\). Selected percentiles: 90th \(1.2816\), 95th \(1.6449\), 99th \(2.3263\).

## Selected t critical values

Two-sided 95% intervals (and two-sided tests at \(\alpha=0.05\)):

| df | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 15 | 20 | 25 | 30 | 40 | 60 | 120 | ∞ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \(t_{.975}\) | 12.71 | 4.303 | 3.182 | 2.776 | 2.571 | 2.447 | 2.306 | 2.228 | 2.179 | 2.131 | 2.086 | 2.060 | 2.042 | 2.021 | 2.000 | 1.980 | 1.960 |

The table above is for two-sided 95% intervals and two-sided tests at \(\alpha=0.05\). For a one-sided 5% test, use the 95th percentile \(t_{.95}\), not the 97.5th. Always match the tail area to the procedure.

## Simulation and reproducibility checklist

- State the model and parameter values before simulating.
- Use a fixed seed for the reported run; record it.
- Report the number of repetitions \(B\).
- Report Monte Carlo uncertainty, approximately \(\sqrt{\hat p(1-\hat p)/B}\) for a proportion.
- Use different seeds to check stability.
- Do not present simulated results as empirical evidence.
- Record data version, code version, exclusions, and model choices.
- Separate exploratory from confirmatory analyses.
- Report effect sizes, intervals, assumptions, and limitations.
- Protect privacy; do not publish re-identifiable data.

## Common misinterpretations

- A p-value is not the probability that \(H_0\) is true.
- A 95% confidence interval is not a 95% posterior probability for a fixed parameter.
- “Not significant” is not evidence of no effect.
- Statistical significance is not practical importance.
- Correlation is not causation.
- A large sample does not cure bias.
- Independence is not the same as mutual exclusivity.
- \(R^2\) does not prove a model is correct.
- Extrapolation is an assumption, not a prediction fact.
- A density is not a probability; probability is area.


---

# Worked Solutions


---

## Chapter 1



**1.R1** Quantitative and discrete. A household can have 0, 1, 2, … pets; fractional counts are not meaningful.

**1.R2** Population: all 3,000 students. Sample: the 40 selected students. Parameter: the mean height of all 3,000. Statistic: the mean height of the 40.

**1.R3** \((4+6+8+10)/4=28/4=\boxed{7}\).

**1.G1** Age: quantitative continuous (recorded in whole years). Blood type: nominal categorical. Pain score: ordinal categorical. Siblings: quantitative discrete. In “age predicts blood pressure,” age is explanatory and blood pressure is response.

**1.G2** A random-number list applied to all 1,200 students gives a simple random sample. Sampling separately within each year, in proportion to year size, is stratified. Randomly selecting tutorial groups and taking everyone in them is cluster sampling. Cluster sampling is operationally convenient but may be less precise if students within a tutorial group are similar.

**1.01** Nominal categorical.

**1.02** Ordinal categorical: the categories are ordered, but equal spacing is not guaranteed.

**1.03** Continuous quantitative, measured in centimetres.

**1.04** Discrete quantitative.

**1.05** Four variables. A case is one row, for example one person or one treated unit identified by `ID`.

**1.06** (a) Parameter, because it describes all voters. (b) Statistic, because it is computed from a sample.

**1.07** Every set of \(n\) distinct population members has the same probability of being selected. A stratified sample first divides the population into groups and samples within every group; an SRS does not force each group to be represented.

**1.08** If the list has a repeating pattern with period 10—for example, every tenth entry is a supervisor—the sample can systematically overrepresent that type. A random start helps only if the periodic pattern is not aligned with the spacing.

**1.09** Shoppers at noon are a convenience sample, not a probability sample of the city. People who are at the mall at that time may differ in age, employment, income, and shopping habits from the population.

**1.10** Bias depends on who chooses to respond, not only on how many respond. A very large self-selected group can be confidently wrong about the population.

**1.11** Undercoverage: people without landlines, or who use only mobile phones, have little or no chance of selection. Their omission can bias estimates of age, income, or technology use.

**1.12** Responders may differ from nonresponders—for example, people with more health problems may be more likely to reply. The original random selection does not protect against nonresponse bias.

**1.13** “Reckless” is a loaded judgement. It encourages respondents to oppose the tax regardless of their view of the policy itself. A neutral wording would describe the tax and its purpose without evaluative language.

**1.14** An experiment: the researcher assigns the fertiliser treatment. Random assignment of plots would strengthen the causal comparison.

**1.15** \((2+4+4+9)/4=19/4=\boxed{4.75}\).

**1.16** The ordered values are \(2,4,4,9\); the middle pair is \(4,4\), so the median is \(\boxed{4}\).

**1.17** Randomly assign 30 volunteers to each method, using a random-number list. Teach the same material for the same time, use the same exam, and mark blindly. Compare mean scores and report uncertainty. Random assignment balances unobserved differences such as prior preparation; blind marking reduces measurement bias. The volunteers may still not represent all students.

**1.18** Cluster sample. Advantage: a list of classrooms may be available even when a list of all students is not, and testing whole classes is practical. Precision may be lower because students in the same classroom share a teacher and environment, so the effective sample size is smaller than the raw count suggests.

**1.19** (1) Only purchasers saw the pop-up, so the frame excludes non-purchasers and many users. (2) Participation is voluntary, so satisfied users may be more likely to click. (3) The pop-up appears immediately after purchase, when satisfaction is temporarily high. Any one of these can make 95% unrepresentative.

**1.20** The numbers 0 and 1 are labels for categories, not amounts. Adding or averaging them can be a convenient way to count a category, but the result is a proportion of a categorical variable, not a measured quantity of “sex.”


---

## Chapter 2



**2.R1** Twice: positions 2 and 3.

**2.R2** \(8-3=\boxed{5}\).

**2.R3** A bar chart separates categories and does not use a numerical bin scale. A continuous distribution needs adjacent intervals, so a histogram or dot plot is appropriate.

**2.G1** Frequencies: 2 occurs once, 3 twice, 4 three times, 5 once. Relative frequencies are \(1/7,2/7,3/7,1/7\), approximately \(0.143,0.286,0.429,0.143\).

**2.G2** Bins \(1\)–\(4\), \(5\)–\(8\), \(9\)–\(12\), \(13\)–\(16\), \(17\)–\(20\) contain \(5,5,4,2,1\) observations. The long right tail makes the distribution right-skewed.

**2.01** \(\boxed{4}\) times.

**2.02** \(15/60=\boxed{0.25}\), or 25%.

**2.03** \(4+6+5=\boxed{15}\).

**2.04** \(\boxed{10}\) units, since consecutive lower boundaries differ by 10.

**2.05** Bar-chart bars are separated and categories can be reordered; histogram bars touch and their order is fixed by the numerical scale. A histogram's horizontal axis is quantitative.

**2.06** Too large: detail, gaps, and multiple peaks are hidden. Too small: the display becomes noisy and suggests features that may be sampling variation.

**2.07** The frequencies decrease steadily as the bin values increase, so the distribution is right-skewed.

**2.08** The mean is usually larger. Large right-tail values contribute heavily to the sum but affect the median only by their count, not their distance.

**2.09** A wide bin collects more observations simply because it covers more of the number line. Raw count heights make wide bins look disproportionately important; height should be count divided by bin width.

**2.10** The 3-unit difference looks like a large fraction of the visible bar length, exaggerating a small change. A zero baseline would show that both values are close.

**2.11** Start the bars at zero. If a truncated axis is essential for showing fine detail, use a line or dot plot and label the truncation clearly.

**2.12** A time-series plot with month on the horizontal axis. Sales generally increase, from 20 to 35, with a small dip at month 3.

**2.13** A negative association: as x increases, y decreases.

**2.14** A bar chart, because blood type is categorical.

**2.15** A histogram or dot plot, because reaction time is quantitative and continuous.

**2.16** The values are \(12,14,20,23,23,27,31,35\).

**2.17** \((0\cdot2+1\cdot5+2\cdot3)/10=11/10=\boxed{1.1}\).

**2.18** \((2+5+3)/10=10/10=\boxed{1}\). The final cumulative relative frequency is always 1 (up to rounding).

**2.19** Check whether the rows are genuinely duplicate records or two distinct events that happen to share an ID—for example, two visits by the same patient. Verify the ID definition, timestamps, and source before deleting.

**2.20** “Values rose from about 52 to 55, a change of roughly 3 units, or about 6% of the starting value. The vertical axis is truncated at 50.” This states the actual change and the display choice.


---

## Chapter 3



**3.R1** \((2+4+9)/3=15/3=\boxed{5}\).

**3.R2** The middle pair is \(3,8\), so the median is \((3+8)/2=\boxed{5.5}\).

**3.R3** \(9-1=\boxed{8}\).

**3.G1** Mean \(=26/6=13/3\approx4.33\). Median \(=(4+4)/2=4\). The sample SD is \(\sqrt{8/3}\approx1.63\), from the calculation in Section 3.5.

**3.G2** Median \(=(4+5)/2=4.5\). Lower half \(1,2,3,4\) has median \(2.5\); upper half \(5,6,7,8\) has median \(6.5\). IQR \(=6.5-2.5=4\). Five-number summary: \(1,2.5,4.5,6.5,8\).

**3.01** \((3+5+7+9+11)/5=35/5=\boxed{7}\).

**3.02** \((2\cdot3+3\cdot4+4\cdot2)/(2+3+4)=(6+12+8)/9=26/9\approx\boxed{2.889}\).

**3.03** Sorted: \(1,2,4,7,9\). Median \(\boxed{4}\).

**3.04** The middle pair is \(14,16\), so the median is \(\boxed{15}\).

**3.05** \(\boxed{3}\), which occurs three times.

**3.06** Median \(=(5+7)/2=6\). Lower half \(2,4,4,5\) gives \(Q_1=4\). Upper half \(7,9,10,12\) gives \(Q_3=(9+10)/2=9.5\).

**3.07** \(9.5-4=\boxed{5.5}\).

**3.08** \(\boxed{2,\ 4,\ 6,\ 9.5,\ 12}\).

**3.09** Lower fence \(4-1.5(5.5)=4-8.25=-4.25\). Upper fence \(9.5+8.25=17.75\). Since \(20>17.75\), 20 is a \(\boxed{\text{potential outlier}}\).

**3.10** Mean \(=2.5\). Squared deviations \(2.25,0.25,0.25,2.25\) sum to 5. \(s^2=5/(4-1)=\boxed{5/3\approx1.667}\).

**3.11** \(\sigma^2=5/4=\boxed{1.25}\).

**3.12** The denominator should be \(n-1=5\), not 6. The correct value is \(\sqrt{40/15}=\sqrt{8/3}\approx1.633\). The learner used the population-style denominator on a sample.

**3.13** Mean increases by 10; SD is unchanged, because all deviations from the mean are unchanged.

**3.14** Mean is multiplied by \(-2\); SD is multiplied by \(|-2|=2\). Variance is multiplied by 4.

**3.15** \(z=(70-60)/5=\boxed{2}\). The value is two sample SDs above the mean.

**3.16** \(\mathrm{CV}_A=5/50=0.10\); \(\mathrm{CV}_B=8/100=0.08\). A has slightly greater relative variation.

**3.17** Median and IQR. They depend on positions in the ordered list, so moving one extreme value does not move them much. The mean and SD use the magnitude of every value, so an outlier can change them substantially.

**3.18** Above. The long right tail pulls the mean toward the large incomes, while the median remains at the middle position.

**3.19** Variance has units \(\text{kg}^2\); SD has units kg.

**3.20** Request the median, quartiles, IQR, and perhaps a histogram or log-scale summary. A mean and SD alone do not reveal skew or the typical household; the SD may be dominated by a few high incomes.


---

## Chapter 4



**4.R1** \(3!=3\cdot2\cdot1=\boxed{6}\).

**4.R2** Three even faces out of six: \(\boxed{1/2}\).

**4.R3** \(1-0.3=\boxed{0.7}\).

**4.G1** Ordered outcomes for two dice number 36. Sum 7 occurs in 6 of them, so \(P=\boxed{1/6}\).

**4.G2** \(\binom63=6!/(3!3!)=\boxed{20}\).

**4.01** \(\{HH,HT,TH,TT\}\), size \(\boxed{4}\).

**4.02** \(3\cdot4=\boxed{12}\).

**4.03** \({}_5P_2=5\cdot4=\boxed{20}\).

**4.04** \(\binom73=7!/(3!4!)=35\), so \(\boxed{35}\).

**4.05** \(\frac58\cdot\frac47=\frac{20}{56}=\boxed{5/14}\).

**4.06** \(\frac58\cdot\frac58=\boxed{25/64}\).

**4.07** \(1-P(TT)=1-\frac14=\boxed{3/4}\).

**4.08** \(1-0.04=\boxed{0.96}\).

**4.09** Disjoint, so add: \(0.2+0.5=\boxed{0.7}\).

**4.10** \(0.5+0.4-0.2=\boxed{0.7}\). The overlap is counted twice if it is not subtracted.

**4.11** Inclusion–exclusion: \(0.4+0.3+0.2-0.1-0.1-0.1+0.05=\boxed{0.65}\).

**4.12** The probabilities sum to \(1.1\), so they cannot all hold. If the first three stay, the last must become \(1-(0.2+0.3+0.4)=\boxed{0.1}\). Other adjustments are possible if the model justifies them.

**4.13** \(P(M\cup A)=P(M)+P(A)-P(M\cap A)=0.4+0.5-0.3=\boxed{0.6}\).

**4.14** \(0.3:(1-0.3)=0.3:0.7=\boxed{3:7}\).

**4.15** \(P(\text{all different})=\frac{365\cdot364\cdot363}{365^3}\approx0.9918\). Therefore \(P(\text{at least a match})\approx1-0.9918=\boxed{0.0082}\).

**4.16** Four letters with two repeated T's: \(4!/2!=\boxed{12}\).

**4.17** Total committees \(\binom52=10\); all-male committees \(\binom22=1\). With at least one woman: \(10-1=\boxed{9}\).

**4.18** \(\frac58\cdot\frac37=\frac{15}{56}\), so \(\boxed{15/56}\).

**4.19** \(1-(0.9)^3=1-0.729=\boxed{0.271}\).

**4.20** The six faces are not equally likely, so counting faces and dividing by 6 is invalid. Let each of faces 1–5 have probability \(q\); then 6 has probability \(2q\). The total is \(5q+2q=7q=1\), so \(q=1/7\) and \(P(6)=2/7\). A simulation or empirical frequency study could check whether this loading model is adequate. The probability calculation is conditional on the loading; it does not prove the die behaves that way.


---

## Chapter 5



**5.R1** \(P(A\mid B)=0.2/0.5=\boxed{0.4}\).

**5.R2** \(0.3\cdot0.4=\boxed{0.12}\).

**5.R3** \(\boxed{0}\), because the events cannot occur together.

**5.G1** \(P(\text{studied}\mid\text{pass})=70/120=\boxed{7/12\approx0.583}\).

**5.G2** \(P(+)=0.01(0.99)+0.99(0.05)=0.0099+0.0495=0.0594\). Then \(P(D\mid+)=0.0099/0.0594\approx\boxed{0.167}\).

**5.01** \(70/120=\boxed{7/12\approx0.583}\).

**5.02** \(P(A\cap B)=0.6\cdot0.5=\boxed{0.3}\).

**5.03** \(0.6(0.02)+0.4(0.05)=0.012+0.020=\boxed{0.032}\).

**5.04** \(P(A)P(B)=0.4\cdot0.5=0.2=P(A\cap B)\), so they are \(\boxed{\text{independent}}\).

**5.05** (a) Mutually exclusive gives \(P(A\cap B)=\boxed{0}\). (b) Independent gives \(0.3\cdot0.4=\boxed{0.12}\). Both cannot hold, because \(0\ne0.12\) and both probabilities are positive.

**5.06** The equally likely ordered outcomes with at least one boy are \(BB,BG,GB\). Only \(BB\) has two boys, so the probability is \(\boxed{1/3}\).

**5.07** Numerator \(0.2(0.9)=0.18\). Denominator \(0.18+0.8(0.1)=0.18+0.08=0.26\). Thus \(0.18/0.26=\boxed{9/13\approx0.692}\).

**5.08** Complements of independent events are independent, so \(P(A^c\cap B^c)=0.7\cdot0.6=\boxed{0.42}\). Equivalently, \(1-P(A\cup B)=1-(0.3+0.4-0.12)=0.42\).

**5.09** \(P(R_2\mid R_1)=4/7\approx0.571\). The unconditional probability is \(P(R_2)=5/8=0.625\). Since \(0.571\ne0.625\), the second draw depends on the first.

**5.10** \(\frac58\cdot\frac37\cdot\frac46=\frac{60}{336}=\boxed{5/28}\).

**5.11** \(P(D)=0.6(0.02)+0.4(0.05)=0.032\). \(P(A\cap D)=0.012\). Thus \(P(A\mid D)=0.012/0.032=\boxed{0.375}\).

**5.12** Numerator \(0.02(0.9)=0.018\). False positives \(0.98(0.1)=0.098\). Total positives \(0.116\). Thus \(0.018/0.116\approx\boxed{0.155}\).

**5.13** Disease: 100 people, 99 positive, 1 negative. Healthy: 9,900 people, 495 positive, 9,405 negative. Total positives 594. \(P(D\mid+)=99/594=\boxed{1/6\approx0.167}\).

**5.14** \(P(A\cap B)\) is the probability both occur, a fraction of the whole population. \(P(A\mid B)\) is the probability A occurs among the subpopulation where B occurs. For example, the probability a person is female and likes tea is not the probability a tea-liker is female.

**5.15** The random-match probability is \(P(\text{match}\mid\text{innocent})\), not \(P(\text{innocent}\mid\text{match})\). In a city of five million, about five people may match by chance. The posterior depends on the prior probability of guilt and on how the suspect was found. The two conditional probabilities are related by Bayes' rule but are not equal.

**5.16** \(P(A\cap B)=1/4=P(A)P(B)\), so A and B are independent. But \(C\) occurs exactly when A and B agree; given A and B, C is determined. \(P(A\cap B\cap C)=P(A\cap B)=1/4\), while \(P(A)P(B)P(C)=1/8\). Pairwise independence does not imply mutual independence.

**5.17** \(P(B)=0.5(0.4)+0.5(0.2)=0.2+0.1=0.3\). \(P(A\cap B)=0.2\). Thus \(P(A\mid B)=0.2/0.3=\boxed{2/3}\).

**5.18** It estimates \(P(U_2<U_1/3)\) where \(U_1\in\{1,2,3\}\) and \(U_2\) is uniform on \([0,1]\). By total probability this is \(\frac13(1/3+2/3+1)=\frac13\cdot2=\boxed{2/3}\). The simulation is random, so the observed proportion differs from \(2/3\) by Monte Carlo error; it is not an exact evaluation.

**5.19** With replacement, \(P(R_2)=5/8\) directly. Without replacement, \(P(R_2)=P(R_1)P(R_2\mid R_1)+P(B_1)P(R_2\mid B_1)=\frac58\cdot\frac47+\frac38\cdot\frac57=\frac{20+15}{56}=\frac{5}{8}\). Yet \(P(R_2\mid R_1)=4/7\ne5/8\), so the events are dependent. Equal marginals do not establish independence.

**5.20** Because the disease is rare, most positive results can be false positives even when sensitivity and specificity are high. A positive result raises the probability relative to the prior, but it may still be far below 50%. A confirmatory test with a different error profile reduces the chance that a single false positive leads to unnecessary treatment, and it avoids communicating a conditional probability as if it were a diagnosis.


---

## Chapter 6



**6.R1** \((1+2+3)/3=\boxed{2}\).

**6.R2** They are nonnegative and sum to \(0.2+0.3+0.5=\boxed{1}\), so yes.

**6.R3** \(\operatorname{Var}(X)=E[X^2]-(E[X])^2=5-4=\boxed{1}\).

**6.G1** \(E[X]=0(0.2)+1(0.5)+2(0.3)=1.1\). \(E[X^2]=0+0.5+1.2=1.7\). \(\operatorname{Var}(X)=1.7-1.21=0.49\). SD \(=0.7\).

**6.G2** \(E[Y]=3(1.1)+2=5.3\). \(\sigma_Y=3(0.7)=2.1\).

**6.01** \((1+2+3+4+5+6)/6=21/6=\boxed{3.5}\).

**6.02** \(E[X]=(1+2+3+4+5)/8+6(3/8)=15/8+18/8=33/8=\boxed{4.125}\).

**6.03** \(E[X^2]=(1+4+9+16+25+36)/6=91/6\). Variance \(=91/6-(7/2)^2=91/6-49/4=(182-147)/12=35/12\approx\boxed{2.917}\). SD \(=\sqrt{35/12}\approx\boxed{1.708}\).

**6.04** \(2(3)+5=\boxed{11}\).

**6.05** \(\operatorname{Var}(2X+5)=4\cdot9=\boxed{36}\).

**6.06** \(2+3=\boxed{5}\). Linearity of expectation does not require independence.

**6.07** \(4+9=\boxed{13}\).

**6.08** \(4+9=\boxed{13}\). The uncertainty adds even though the variables are subtracted.

**6.09** \(4+9+2(2)=\boxed{17}\).

**6.10** \(\operatorname{Cov}(X,Y)=8-2\cdot3=\boxed{2}\).

**6.11** \(\rho=2/(2\cdot5)=\boxed{0.2}\).

**6.12** \(E[X^2]=\operatorname{Var}(X)+(E[X])^2=3+4=\boxed{7}\).

**6.13** Net gain is 95 with probability 0.01 and \(-5\) with probability 0.99. \(E=95(0.01)-5(0.99)=0.95-4.95=\boxed{-4}\). The ticket loses 4 on average.

**6.14** Expected payout \(=10{,}000(0.02)=\boxed{200}\). Expected underwriting profit \(=250-200=\boxed{50}\) before administrative costs.

**6.15** SD \(=\sqrt{16}=\boxed{4\text{ cm}}\). Variance is \(\boxed{16\text{ cm}^2}\).

**6.16** Mean \(=p=\boxed{0.3}\). Variance \(=p(1-p)=0.3(0.7)=\boxed{0.21}\).

**6.17** Mean \(=10(0.3)=\boxed{3}\). Variance \(=10(0.21)=\boxed{2.1}\).

**6.18** Values of \((X-1)^2\) are 1, 0, 1 for \(X=0,1,2\). Expectation \(=1(0.2)+0(0.5)+1(0.3)=\boxed{0.5}\).

**6.19** SD of the sample mean is \(\sigma/\sqrt{n}=2/\sqrt{10{,}000}=2/100=\boxed{0.02}\). It describes the typical distance between the sample mean and the population mean over repeated samples, not the variability of individual observations.

**6.20** Investment A has a lower expected return but much lower variability. A risk-averse investor may prefer a more predictable 8% to a 10% average with a substantial chance of large losses. Expected value alone does not capture risk.


---

## Chapter 7



**7.R1** \(\binom52=10\).

**7.R2** \(0.2^2=\boxed{0.04}\).

**7.R3** \(1/0.2=\boxed{5}\) trials on average.

**7.G1** \(P(X=2)=\binom52(0.2)^2(0.8)^3=10(0.04)(0.512)=\boxed{0.2048}\).

**7.G2** \(P(T=3)=(0.8)^2(0.2)=0.64(0.2)=\boxed{0.128}\). The mean is \(1/0.2=5\).

**7.01** \(p(1-p)=0.4(0.6)=\boxed{0.24}\).

**7.02** \(\binom42(0.5)^4=6/16=\boxed{0.375}\).

**7.03** \(1-(0.9)^3=1-0.729=\boxed{0.271}\).

**7.04** \((0.8)^5=\boxed{0.32768}\).

**7.05** Mean \(=100(0.3)=\boxed{30}\). Variance \(=100(0.3)(0.7)=21\), so SD \(=\sqrt{21}\approx\boxed{4.583}\).

**7.06** \(\binom52=5!/(2!3!)=10\) and \(\binom53=5!/(3!2!)=10\). Choosing the 2 successes is equivalent to choosing the 3 failures.

**7.07** Fixed number of trials \(n\); two outcomes per trial; constant success probability \(p\); independent trials. A clear stopping rule is also needed in applications.

**7.08** \(P(X=0)=0.8^5=0.32768\). \(P(X=1)=\binom51(0.2)(0.8)^4=5(0.2)(0.4096)=0.4096\). Sum \(=\boxed{0.73728}\).

**7.09** \(P(T=4)=(0.8)^3(0.2)=0.512(0.2)=\boxed{0.1024}\).

**7.10** \(1/0.25=\boxed{4}\) trials.

**7.11** Memorylessness gives \(P(T>3\mid T>1)=P(T>2)=(0.8)^2=\boxed{0.64}\).

**7.12** A binomial count fixes the number of trials and counts successes. A geometric waiting time fixes the event “first success” and counts trials. The sample spaces and stopping rules differ.

**7.13** The draws are without replacement, so the probability of a defective on the second draw depends on the first. The hypergeometric distribution (Chapter 8) is exact; the binomial is only an approximation if the sample is a small fraction of the box.

**7.14** Mean \(=20(0.3)=\boxed{6}\). SD \(=\sqrt{20(0.3)(0.7)}=\sqrt{4.2}\approx\boxed{2.049}\).

**7.15** For \(n=100,p=0.5\), \(np=50\) and \(n(1-p)=50\), both large. For \(n=10,p=0.1\), \(np=1\) and \(n(1-p)=9\); the expected number of successes is small, so the normal approximation is poor. The first case is more reasonable.

**7.16** The binomial is discrete and skew when \(p\) is not near 0.5; the normal is continuous and symmetric. Even with a good approximation, individual point probabilities can differ, and tail probabilities can differ substantially. A continuity correction helps but does not make the approximation exact.

**7.17** \(200(0.35)=\boxed{70}\) customers.

**7.18** \((0.95)^{10}\approx\boxed{0.5987}\).

**7.19** Expected failures \(=1{,}000(0.02)=20\). Expected cost \(=20(80)=\boxed{1{,}600}\).

**7.20** Patients within a therapist's group may share outcomes because of the therapist, the group composition, or common scheduling. The raw count of 200 patients does not provide 200 independent trials. The effective sample size is smaller, so the binomial SD and any interval based on it can be too narrow. A clustered or hierarchical model is needed.


---

## Chapter 8



**8.R1** \(e^0=\boxed{1}\).

**8.R2** Mean \(=\boxed{3}\), variance \(=\boxed{3}\), SD \(=\boxed{\sqrt3\approx1.732}\).

**8.R3** \(\binom{10}2=45\).

**8.G1** \(P(X=0)=e^{-2}\approx\boxed{0.1353}\). \(P(X=1)=2e^{-2}\approx\boxed{0.2707}\).

**8.G2** \(\frac{\binom31\binom71}{\binom{10}2}=\frac{21}{45}=\boxed{7/15}\).

**8.01** \(e^{-4}\approx\boxed{0.0183}\).

**8.02** \(4e^{-4}\approx\boxed{0.0733}\).

**8.03** \(e^{-2}+2e^{-2}=3e^{-2}\approx\boxed{0.4060}\).

**8.04** Mean \(=9\), variance \(=9\), SD \(=3\).

**8.05** 30 minutes: \(6(0.5)=\boxed{3}\). 2 hours: \(6(2)=\boxed{12}\).

**8.06** \(n\) large, \(p\) small, \(np=\lambda\) moderate, and trials approximately independent with a constant small success probability.

**8.07** \(5(3/10)=\boxed{1.5}\).

**8.08** \(5(0.3)(0.7)(10-5)/(10-1)=1.05(5/9)=5.25/9=\boxed{7/12\approx0.583}\).

**8.09** \(\binom21(0.5)^2(0.5)=2(0.125)=\boxed{0.25}\).

**8.10** \(\frac{5!}{1!1!3!}(0.2)(0.3)(0.5)^3=20(0.2)(0.3)(0.125)=\boxed{0.15}\).

**8.11** Mean \(=(1+6)/2=\boxed{3.5}\). Variance \(=(6^2-1)/12=35/12\approx\boxed{2.917}\).

**8.12** No. The rate changes abruptly when the radio show ends, so the constant-rate and independent-increment assumptions fail. A time-varying rate or a clustering model is more appropriate.

**8.13** Yes, under the model independent increments make disjoint-interval counts independent. A daily rush hour violates constant rate, so a single \(\lambda\) is inadequate.

**8.14** Variance is four times the mean, suggesting overdispersion. The Poisson model is questionable; clustering, heterogeneity, or a changing rate may be present.

**8.15** Yes, reasonably: \(n\) is large, \(p\) is small, and \(\lambda=np=2\) is moderate. The Poisson probability is an approximation to the binomial, not an exact replacement.

**8.16** \(\lambda=5(20{,}000/100{,}000)=1\). \(P(X=0)=e^{-1}\approx\boxed{0.3679}\).

**8.17** \(1-e^{-3}\approx1-0.0498=\boxed{0.9502}\).

**8.18** \(e^{-0.5}\approx\boxed{0.6065}\).

**8.19** Mean approximately 3, variance approximately 3. A much larger simulated variance would suggest the simulated process is overdispersed relative to Poisson—clustering, a varying rate, or a different model.

**8.20** Shuttle arrivals create positive dependence: once one patient arrives, several more arrive together. The count in a short interval is more variable than independent Poisson arrivals would imply, so Poisson standard errors and intervals can be too narrow.


---

## Chapter 9



**9.R1** \(z=(70-60)/5=\boxed{2}\).

**9.R2** \(\boxed{1}\).

**9.R3** About \(\boxed{68\%}\).

**9.G1** Height \(=1/10=0.1\); interval length \(3\), so \(P(2<X<5)=3/10=\boxed{0.3}\). Mean \(=(0+10)/2=\boxed{5}\).

**9.G2** \(z=(115-100)/15=1\), so \(P(X<115)=\Phi(1)\approx\boxed{0.8413}\). The interval 85 to 115 is \(\mu\pm\sigma\), so the probability is about \(\boxed{0.6827}\).

**9.01** \(1/(8-0)=\boxed{1/8=0.125}\).

**9.02** Length above 6 is 4 out of 10, so \(\boxed{0.4}\).

**9.03** \((10-0)/\sqrt{12}=10/\sqrt{12}\approx\boxed{2.887}\).

**9.04** \(z=(85-70)/10=\boxed{1.5}\).

**9.05** \(\boxed{0.9332}\) from the supplied table.

**9.06** By symmetry, \(P(Z>-0.5)=P(Z<0.5)\approx\boxed{0.6915}\).

**9.07** \(\Phi(2)-\Phi(-1)=0.9772-0.1587=\boxed{0.8185}\).

**9.08** \(\boxed{z\approx1.2816}\).

**9.09** \(x=70+1.2816(8)=70+10.2528\approx\boxed{80.25}\).

**9.10** \(z=(130-100)/15=2\). \(P(Z>2)=1-0.9772=\boxed{0.0228}\).

**9.11** \(P(|Z|>2)=2P(Z>2)=2(0.0228)=\boxed{0.0455}\).

**9.12** 40 and 60 are \(\mu\pm2\sigma\), so about \(\boxed{95\%}\).

**9.13** \(z_1=(44.5-50)/5=-1.1\), \(z_2=(55.5-50)/5=1.1\). Probability \(\approx0.8643-0.1357=\boxed{0.7286}\).

**9.14** The binomial value 45 occupies the bar from 44.5 to 45.5, and 55 occupies 54.5 to 55.5. The correction includes the full bars at both ends of the discrete interval.

**9.15** The largest observations are larger than a normal model would predict—a right tail heavier than normal. The data are right-skewed or have extreme high values.

**9.16** Income is nonnegative, strongly right-skewed, and often multimodal by group. A symmetric normal model misses the long right tail and can assign non-negligible probability to negative incomes.

**9.17** \(P(Z<0)=\boxed{0.5}\); \(P(Z<1)\approx\boxed{0.8413}\).

**9.18** Mean \(=1.70\) m; SD \(=0.08\) m. Dividing by 100 shifts the decimal, not the shape.

**9.19** A density is height, not probability. A uniform density on \([0,0.5]\) has height \(1/0.5=2\), which exceeds 1, but the area over any interval is still at most 1.

**9.20** The model assigns substantial probability to negative values, which are impossible for a positive quantity. With mean 2 and SD 3, the lower tail extends far below zero; the normal model is a poor description near the boundary and should be replaced or truncated with justification.


---

## Chapter 10



**10.R1** \(\boxed{5}\).

**10.R2** \(10/\sqrt4=10/2=\boxed{5}\).

**10.R3** \(\boxed{3}\).

**10.G1** \(\sqrt{0.4(0.6)/100}=\sqrt{0.24/100}=\sqrt{0.0024}\approx\boxed{0.0490}\).

**10.G2** \(z=(54-50)/(10/\sqrt{25})=4/2=2\). \(P(Z>2)\approx\boxed{0.0228}\).

**10.01** The distribution of the sample mean over all possible samples of size \(n\) drawn from the population under the sampling design.

**10.02** \(12/6=\boxed{2}\).

**10.03** The SE is proportional to \(1/\sqrt n\), so \(n\) must increase by a factor of \(\boxed{4}\).

**10.04** \(\sqrt{0.2(0.8)/400}=\sqrt{0.16/400}=\sqrt{0.0004}=\boxed{0.02}\).

**10.05** For many independent observations with finite mean and variance, the sample mean is approximately normally distributed around the population mean, with SD \(\sigma/\sqrt n\).

**10.06** No. The population distribution stays the same. The CLT says the distribution of the sample mean becomes approximately normal, not that individual observations do.

**10.07** The required sample size depends on skewness, tails, and dependence. A heavily skewed or heavy-tailed population may need much more than 30; a nearly normal population may need less.

**10.08** The sampling distribution becomes narrower and more symmetric, approaching a normal shape. The population remains skewed.

**10.09** \(\sqrt{(1000-100)/(1000-1)}=\sqrt{900/999}\approx\boxed{0.949}\).

**10.10** The law of large numbers requires a valid probability sample from the target population. A biased or convenience sample can converge to a biased target; size does not repair selection. It also says nothing about a sample of size 100 being “representative” in every respect.

**10.11** Yes. Over repeated samples, the average of the sample means equals \(\mu\). Unbiasedness does not mean every sample mean equals \(\mu\), and it does not address bias from a bad sampling design.

**10.12** Yes, \(E[\hat p]=p\), and \(\operatorname{Var}(\hat p)=p(1-p)/n\) for independent trials.

**10.13** Resample the observed data with replacement many times, recompute the statistic each time, and use the spread of the results to estimate its sampling variability.

**10.14** The SD describes how individual observations vary around the population mean. The SE describes how the sample mean varies around the population mean across repeated samples; it is smaller by a factor of \(\sqrt n\).

**10.15** Count SE \(=\sqrt{200(0.4)(0.6)}=\sqrt{48}\approx\boxed{6.928}\). Proportion SE \(=\sqrt{0.4(0.6)/200}=\sqrt{0.0012}\approx\boxed{0.0346}\).

**10.16** It is the population distribution itself. A single observation has the same distribution as the population.

**10.17** Yes, for independent observations: a sum or average of symmetric random variables is symmetric. Normality is not needed for symmetry, though the exact shape may differ.

**10.18** Mean approximately \(\boxed{50}\); SD approximately \(12/\sqrt{36}=\boxed{2}\).

**10.19** \(2=20/\sqrt n\), so \(\sqrt n=10\) and \(n=\boxed{100}\).

**10.20** Patients within a clinic share staff, resources, and local conditions, so their outcomes are positively correlated. The effective sample size is less than 1,000, and the usual independent-sample SE understates uncertainty. A cluster-aware analysis is needed.


---

## Chapter 11



**11.R1** \(0.5\pm0.098=(0.402,\ 0.598)\).

**11.R2** \(5/10=\boxed{0.5}\).

**11.R3** It describes the long-run proportion of intervals, from repeated samples, that contain the fixed parameter—approximately 95% under the assumptions.

**11.G1** \(\hat p=0.4\). SE \(=\sqrt{0.24/300}=\sqrt{0.0008}\approx0.02828\). Margin \(=1.96(0.02828)\approx0.0554\). Interval \(\approx\boxed{(0.345,\ 0.455)}\).

**11.G2** SE \(=8/4=2\). Margin \(=2.131(2)=4.262\). Interval \(\approx\boxed{(45.74,\ 54.26)}\).

**11.01** \(\hat p=45/150=\boxed{0.3}\).

**11.02** Bias is \(E[\hat\theta]-\theta\): the long-run average difference between the estimator and the true parameter.

**11.03** \(14/7=\boxed{2}\).

**11.04** \(\boxed{1.96}\).

**11.05** SE \(=\sqrt{0.3(0.7)/200}=\sqrt{0.00105}\approx0.0324\). Margin \(=1.96(0.0324)\approx0.0635\). Interval \(\approx\boxed{(0.2365,\ 0.3635)}\).

**11.06** SE \(=10/10=1\). Interval \(=80\pm1.96=\boxed{(78.04,\ 81.96)}\).

**11.07** When the population SD is unknown and the sample is small, so the sample SD's own uncertainty matters. Use the t distribution with \(n-1\) degrees of freedom.

**11.08** The procedure produces intervals that contain the parameter in about 95% of repeated samples.

**11.09** No. Coverage is a property of the procedure before the data are observed. After observing one interval, the parameter either is or is not inside it; the frequentist statement is not a posterior probability for that fixed interval.

**11.10** The margin is proportional to \(1/\sqrt n\), so \(n\) must increase by a factor of \(\boxed{4}\).

**11.11** \(n=(1.96^2)(0.25)/(0.03^2)\approx1067.1\), so round up to \(\boxed{1068}\).

**11.12** \(n=(1.96(10)/2)^2=(9.8)^2=96.04\), so round up to \(\boxed{97}\).

**11.13** A confidence interval has coverage over repeated samples. A credible interval has posterior probability given a prior and model. They answer different questions and can differ numerically.

**11.14** The interval becomes \(\boxed{\text{wider}}\), because a larger critical value is needed to capture more of the sampling distribution.

**11.15** The mean and SD use every value, so extreme observations can move the centre and inflate the SD. The interval may then describe neither the bulk of the data nor a stable target. Report a median/IQR or a sensitivity analysis.

**11.16** The finite population correction \(\sqrt{(N-n)/(N-1)}=\sqrt{400/499}\approx0.895\) multiplies the SE, making it about \(\boxed{10.5\%}\) smaller than the infinite-population formula.

**11.17** Analyse the differences. The two measurements are paired within the same unit, so treating them as independent ignores the correlation and usually overstates uncertainty.

**11.18** Resample the data with replacement many times, compute the statistic each time, and take the middle 95% of the resulting estimates as the interval. It approximates the sampling distribution using the observed sample as a stand-in for the population.

**11.19** The margin is \((74-68)/2=\boxed{3\text{ kg}}\), the same units as the mean.

**11.20** “The procedure used to compute this interval has approximately 95% coverage: in repeated samples, about 95% of such intervals would contain the true mean. This particular interval either contains it or does not.”


---

## Chapter 12



**12.R1** \(2/(2)=\boxed{1}\).

**12.R2** Approximately \(\boxed{0.05}\).

**12.R3** Rejecting a true null hypothesis; the probability is controlled at \(\alpha\) under the null model.

**12.G1** \(z=(52-50)/(10/5)=1\). Two-sided p \(=2(0.1587)=\boxed{0.3174}\). No evidence against \(H_0\) at the 0.05 level.

**12.G2** Power is the probability of rejecting \(H_0\) when a specified alternative is true. It increases with larger effects, larger samples, and lower variability, and depends on \(\alpha\).

**12.01** \(H_0:\mu_{\text{drug}}=\mu_{\text{placebo}}\); \(H_1:\mu_{\text{drug}}\ne\mu_{\text{placebo}}\) for a two-sided test of a difference.

**12.02** A one-sided alternative \(H_1:\mu>\mu_0\) is appropriate if the question is specifically whether the method increases scores and a decrease would not be of interest. The direction must be chosen before seeing the data.

**12.03** \(z=(105-100)/(15/6)=5/2.5=\boxed{2}\).

**12.04** \(2P(Z\ge2.5)=2(0.0062)=\boxed{0.0124}\).

**12.05** \(P(Z\le-1.2)=\boxed{0.1151}\).

**12.06** Since \(0.03<0.05\), \(\boxed{\text{reject }H_0}\).

**12.07** Rejecting \(H_0\) when \(H_0\) is true—a false positive.

**12.08** Failing to reject \(H_0\) when a particular alternative is true—a false negative.

**12.09** The probability of rejecting \(H_0\) when a specified alternative is true; \(1-\beta\).

**12.10** Increase the sample size and reduce measurement variability (for example, improve the instrument or use paired designs). A larger true effect or a less stringent \(\alpha\) would also increase power, but those are not always under the researcher's control.

**12.11** A p-value of 0.04 means that, assuming \(H_0\) and the model, data at least as extreme would occur with probability 0.04. It is not the posterior probability that \(H_0\) is true. That posterior would require a prior and a full Bayesian model.

**12.12** The difference may be statistically detectable but practically trivial. Report the estimate (0.1 points), its confidence interval, the sample size, and the context. Statistical significance is not a substitute for a judgement about importance.

**12.13** Expected false positives \(=20(0.05)=\boxed{1}\). Chance of at least one \(=1-(0.95)^{20}\approx\boxed{0.642}\).

**12.14** Random/representative sampling; independence (or a valid dependence model); approximate normality of the sample mean or a large enough sample; known \(\sigma\) for a z-test. The null value and two-sided/one-sided choice must also be pre-specified.

**12.15** Reject \(H_0\) at \(\alpha=0.05\), because the interval excludes the null value 0. The interval also shows the plausible effect sizes.

**12.16** For a fixed nonzero effect, the standard error shrinks, so the test statistic tends to grow and the p-value tends to become smaller. The effect itself does not become larger; only the evidence against the null becomes stronger.

**12.17** A p-value confounds effect size and sample size. A tiny effect can be significant with a huge sample, and a large effect can be non-significant with a small one. The effect size and interval say how large the difference might be and in what units.

**12.18** (1) A single significant result can be a false positive, especially after multiple testing or flexible analysis. (2) The study may be biased, confounded, or unrepresentative, so the estimated effect may not generalise. Replication and design matter.

**12.19** P-hacking is trying many analyses, subgroups, or stopping rules and reporting only those that produce a small p-value. Example: testing several outcomes and reporting only the one that reaches \(p<0.05\), without disclosing the others.

**12.20** “The estimated difference was 2.1 points (95% CI 0.4 to 3.8; p=0.016), suggesting a small positive effect under the model. The result should be interpreted in the context of the study design and replicated before strong policy conclusions.”


---

## Chapter 13



**13.R1** \(0.6-0.4=\boxed{0.2}\).

**13.R2** \(\sqrt{0.0025}=\boxed{0.05}\).

**13.R3** \(100(0.3)=\boxed{30}\).

**13.G1** Pooled \(\hat p=0.5\). \(\widehat{\operatorname{SE}}_0=\sqrt{0.25(0.01+0.01)}=\sqrt{0.005}\approx0.0707\). \(z=0.2/0.0707\approx2.83\). Two-sided p \(\approx\boxed{0.0047}\). Reject equality at 5%.

**13.G2** Expected counts are 25 in each cell. \(\chi^2=4(25/25)=4\). With \(df=1\), p \(\approx\boxed{0.0455}\).

**13.01** \(0.45-0.30=\boxed{0.15}\), or 15 percentage points.

**13.02** \(0.45/0.30=\boxed{1.5}\).

**13.03** Odds for group 1 \(=0.45/0.55\); odds for group 2 \(=0.30/0.70\). OR \(=(0.45\cdot0.70)/(0.55\cdot0.30)=0.315/0.165\approx\boxed{1.909}\).

**13.04** The risk in group 1 is estimated to be 1.5 times the risk in group 2, or 50% higher.

**13.05** \(\sqrt{0.5(0.5)/100+0.4(0.6)/100}=\sqrt{0.0025+0.0024}=\sqrt{0.0049}=\boxed{0.07}\).

**13.06** \((60+40)/200=100/200=\boxed{0.5}\).

**13.07** \(60\cdot50/200=3000/200=\boxed{15}\).

**13.08** \((30-25)^2/25=25/25=\boxed{1}\).

**13.09** \((2-1)(3-1)=\boxed{2}\).

**13.10** Independent observations; categorical variables with mutually exclusive categories; adequate expected counts (often at least 5 per cell); a sampling design that supports the comparison. The null is no association.

**13.11** The chi-square approximation may be poor. Combine categories if scientifically meaningful, use an exact test, or collect more data. Do not silently drop a category to force the expected count above 5.

**13.12** The same individuals contribute to both measurements, so the two rows or columns are dependent. An independent-groups chi-square treats all observations as unrelated; a paired method such as McNemar's test is needed.

**13.13** An association within each subgroup can reverse when subgroups are combined, because the subgroup composition differs between the groups being compared. The combined comparison is confounded by the subgroup variable.

**13.14** \(H_0:\mu_1=\mu_2=\cdots=\mu_k\); all group means are equal.

**13.15** Each test has its own chance of a false positive. With many tests, the chance that at least one is falsely significant grows even when no effect exists. Multiplicity adjustment or pre-specification controls this.

**13.16** Not by itself. The association may be confounded by a common cause, subject to selection bias, or reverse-caused. Causal conclusions need a design or assumptions that address those alternatives, such as randomisation or a credible natural experiment.

**13.17** Random assignment of treatments to units. It tends to balance measured and unmeasured confounders across groups, making a causal comparison more credible.

**13.18** \(0.20\pm1.96(0.07)=0.20\pm0.1372\approx\boxed{(0.063,\ 0.337)}\). The interval excludes 0, so a two-sided test at 5% would reject equality. The estimate is positive, though the plausible differences range from about 6 to 34 percentage points.

**13.19** “The observed proportion was 20 percentage points higher in group 1 (95% CI 6 to 34 percentage points; p≈0.004). The interval suggests a positive difference, but the magnitude is uncertain and the result should be interpreted with its design limitations.”

**13.20** It concludes that the two categorical variables are associated in the sampled population, under the model and assumptions. It does not identify the cause, the strength in a causal sense, or whether the association holds in other populations. With \(df=1\), the test has one dimension of departure from independence, but the direction and practical size come from the table and estimated measures. Large-sample intervals for proportions can misbehave in small samples, where exact or adjusted methods are preferable.


---

## Chapter 14



**14.R1** \(5-2(3)=\boxed{-1}\).

**14.R2** \(1+2(4)=\boxed{9}\).

**14.R3** \(\boxed{[-1,1]}\).

**14.G1** \(S_{xx}=2\), \(S_{xy}=3\), so \(b_1=1.5\) and \(b_0=11/3-3=2/3\). Predictions: \(13/6,11/3,31/6\). Residuals: \(-1/6,1/3,-1/6\). SSE \(=1/36+4/36+1/36=6/36=1/6\). \(R^2=1-(1/6)/(14/3)=1-1/28=27/28\approx0.964\), and \(r\approx0.982\).

**14.G2** A one-unit increase in \(x\) is associated with an estimated 1.5-unit increase in \(y\), under the fitted linear model.

**14.01** Negative direction, moderately strong linear association.

**14.02** The points lie exactly on \(y=x\), so \(r=\boxed{1}\).

**14.03** \(\boxed{\text{None}}\). Correlation is unitless.

**14.04** The correlation generally moves toward 0, or changes sign if the point is extreme enough in the other direction; its magnitude usually decreases. It cannot be predicted without the point's coordinates.

**14.05** \(b_1=S_{xy}/S_{xx}=12/6=\boxed{2}\).

**14.06** \(b_0=\bar y-b_1\bar x=10-2(4)=\boxed{2}\).

**14.07** \(\widehat y=2+3(5)=\boxed{17}\).

**14.08** \(e=20-17=\boxed{3}\).

**14.09** \(1^2+(-2)^2+1^2=1+4+1=\boxed{6}\).

**14.10** \(R^2=1-20/80=1-0.25=\boxed{0.75}\).

**14.11** The linear relationship estimated inside the observed range may not continue outside it. The underlying process can change, become nonlinear, or hit a boundary. Extrapolation is an assumption, not an observed fact.

**14.12** High leverage: the point can pull the fitted line toward itself and change the slope. Whether it is influential also depends on its residual and the rest of the data.

**14.13** Example: temperature affects both ice-cream sales and drowning rates, creating a positive correlation between sales and drownings without either causing the other.

**14.14** No. The association may be confounded, subject to selection bias, or reverse-caused. Regression describes a conditional association under the model; causal conclusions need design or explicit causal assumptions.

**14.15** The linear model is missing curvature. A different functional form, a transformation, or additional variables may be needed.

**14.16** Check whether the prediction is an extrapolation beyond the observed range, and whether a linear model is appropriate. A negative prediction for a positive quantity may signal that the line is being used outside its valid range or that the wrong model was chosen.

**14.17** Low scorers often had unusually bad days or measurement error. On retesting, their scores tend to move toward the group mean even without treatment. Comparing their retest average with their initial extreme average can therefore create an illusion of improvement.

**14.18** Simpson's paradox. The groups differ in composition or baseline, and the aggregate association is confounded by group membership. It warns that pooling can reverse the direction of a relationship.

**14.19** Kilograms per centimetre, \(\boxed{\text{kg/cm}}\).

**14.20** \(R^2=0.92\) means the linear model explains 92% of the sample variation in \(y\); it does not prove the model is correct. Residual patterns, outliers, omitted variables, extrapolation, and the study design can still invalidate interpretation. A high \(R^2\) is not a causal certificate.


---

## Chapter 15



**15.R1** \(\binom63=20\) ways.

**15.R2** To provide a comparison condition that isolates the treatment effect from time trends, placebo effects, and concurrent changes.

**15.R3** A variable related to both the explanatory variable and the outcome, which can distort their apparent association.

**15.G1** Randomly assign 30 volunteers to each method with a random-number list; use the same materials, duration, and exam; blind the marking; compare mean scores with a confidence interval. Report dropout and any protocol deviations. The volunteers may not represent all students.

**15.G2** Smoking is a plausible confounder: it may be associated with coffee drinking and independently increases lung-cancer risk. Age and occupational exposures are other candidates.

**15.01** The treatment group receives the drug; the control group receives a placebo or standard care, providing the comparison.

**15.02** To make the groups comparable in distribution, including unmeasured confounders, so that outcome differences can be attributed to the treatment under the design assumptions.

**15.03** Age, diet, smoking, baseline health, or socioeconomic status—each could affect both exercise and heart-attack risk.

**15.04** To make the control condition credible and similar in expectation, reducing placebo and expectancy effects and helping blind participants.

**15.05** Neither participants nor outcome assessors know which treatment each participant received.

**15.06** Randomisation assigns units to conditions; blocking first groups similar units and then randomises within blocks. Blocking controls known sources of variability; randomisation addresses confounding.

**15.07** Recruit pairs of similar feet or identical shoes, randomly assign left/right within each pair to two insoles, and compare within-pair differences in comfort. Pairing removes between-person variability.

**15.08** \(2\cdot3=\boxed{6}\) conditions.

**15.09** Replication estimates variability, checks whether results are stable, and reduces the chance that a single unusual sample drives the conclusion. It also allows independent verification.

**15.10** It generally increases power for a fixed effect and variability, because the standard error shrinks. It does not repair bias or a wrong model.

**15.11** Analyse participants according to their assigned group, regardless of compliance. Because assignment was randomised, the groups remain comparable; conditioning on compliance would break that comparability.

**15.12** If participants who drop out differ from those who remain, and dropout rates differ by group, the observed groups no longer represent the originally randomised groups. The comparison can be biased.

**15.13** Internal validity: is the comparison credible within the study? External validity: does the result generalise to other populations, settings, and implementations?

**15.14** A change in behaviour caused by awareness of being observed, rather than by the treatment.

**15.15** A change in a minimum wage or a policy introduced in one region but not another can be studied as a natural experiment, with assumptions about comparability and parallel trends.

**15.16** “In this observational sample, supplement use was associated with fewer colds, after adjusting for measured confounders; the design cannot establish that the supplement prevents colds.”

**15.17** Informed consent (or a justified waiver) and independent ethics review; minimisation of harm, privacy protection, and fair participant selection are also required.

**15.18** A small preliminary study to test feasibility, recruitment, measurement, and procedures, and to estimate variability for planning. It is not usually powered to confirm efficacy.

**15.19** Self-selection: volunteers may be healthier or more motivated. Confounding: unmeasured factors related to both participation and outcome. Attrition and reporting biases may also differ.

**15.20** “We estimated the effect of the new programme on the primary score among adults assigned to programme versus usual care. Participants were randomised 1:1; the analysis followed intention-to-treat. The estimate was X points (95% CI ...). The trial was conducted in one region, so generalisation to other settings is uncertain.”


---

## Chapter 16



**16.R1** It fixes the pseudo-random sequence so the simulation can be reproduced.

**16.R2** \(350/1{,}000=\boxed{0.35}\).

**16.R3** Simulation approximates a model by random sampling; it has Monte Carlo error and depends on the assumed model. It does not prove a general mathematical statement or establish that the model is true.

**16.G1** Specify a fair die model, generate many rolls with a fixed seed, count each face, compare relative frequencies with \(1/6\), and report Monte Carlo uncertainty. Repeating with different seeds checks stability.

**16.G2** The simulated proportions should be close to \(1/6\), with deviations consistent with Monte Carlo error. A large systematic deviation suggests a coding error or a non-fair model, not a proof about a physical die unless the model is meant to describe it.

**16.01** Model and parameters; random mechanism; summarisation rule; number of repetitions.

**16.02** \(\sqrt{0.3(0.7)/1000}=\sqrt{0.00021}\approx\boxed{0.0145}\).

**16.03** To make the pseudo-random results reproducible and allow debugging or verification.

**16.04** Data version/source, code, software versions, random seeds, exclusion rules, model specification, and outputs. Any three.

**16.05** Trying many analyses, subgroups, or stopping rules and reporting only those that produce a small p-value, without disclosing the selection.

**16.06** Measuring several outcomes but reporting only the favourable ones, so the reported p-value does not reflect the selection.

**16.07** The tendency for significant or favourable studies to be published or cited more often, making the published literature overrepresent positive results.

**16.08** A good fit does not prove the assumptions or the causal structure. Predictions and inferences can fail under different data, and unmeasured confounding or distribution shift may remain.

**16.09** “The estimated effect was X units (95% CI ...), which is statistically significant but should be judged against the practical importance threshold of Y.” Replace X and Y with the actual values.

**16.10** A confidence interval has coverage over repeated samples; a credible interval has posterior probability given a prior and model. They answer different questions.

**16.11** Refitting the Bayesian model under several reasonable priors and reporting whether conclusions change.

**16.12** Correlated proxy variables can carry the same information. For example, postcode may proxy for race or income even if race is excluded. Training labels and historical decisions can also encode bias.

**16.13** Individuals can be re-identified by combining small groups, timestamps, locations, or linking with other data sets. Model outputs can also memorise rare records.

**16.14** MCAR: missingness is unrelated to any variable. MAR: missingness depends on observed variables but not on the missing value after conditioning. MNAR: missingness depends on the unobserved value itself.

**16.15** What is the comparison and assignment mechanism? What confounders are measured, and which remain unmeasured? Does the timing, dose–response, and replication support the claimed direction? Any three.

**16.16** A confidence interval for the mean response describes uncertainty about the average \(y\) at a given \(x\). A prediction interval describes uncertainty for one new individual and is wider because it includes individual variation.

**16.17** Significant results are more likely to be published, and selective analyses are more likely to be reported. The literature is a selected sample, not all conducted studies.

**16.18** Pre-registration records hypotheses, outcomes, and analyses before results are known. It reduces selective reporting but does not guarantee good design, correct analysis, or honest reporting; deviations can still occur.

**16.19** Question and estimand; data source and exclusions; model and assumptions; effect size and uncertainty; exploratory versus confirmatory; limitations and sensitivity analyses. Any five.

**16.20** What is the outcome, and how was “performance” measured? Who is in the training data, and does it represent the hiring population? What is the validation design, and does accuracy hold across groups? How is the model used in decisions, and what appeal or oversight exists? Also: what proxies remain, and how is privacy protected?
