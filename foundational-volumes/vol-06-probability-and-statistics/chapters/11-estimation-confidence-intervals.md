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

<!-- SOLUTIONS -->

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
