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

<!-- SOLUTIONS -->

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
