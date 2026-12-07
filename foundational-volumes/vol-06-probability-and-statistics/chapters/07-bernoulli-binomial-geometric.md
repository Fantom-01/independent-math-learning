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

<!-- SOLUTIONS -->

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
