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

<!-- SOLUTIONS -->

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
