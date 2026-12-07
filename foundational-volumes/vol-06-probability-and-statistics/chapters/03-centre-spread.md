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

<!-- SOLUTIONS -->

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
