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

<!-- SOLUTIONS -->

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
