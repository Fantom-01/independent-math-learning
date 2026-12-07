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

<!-- SOLUTIONS -->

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
