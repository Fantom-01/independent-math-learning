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

<!-- SOLUTIONS -->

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
