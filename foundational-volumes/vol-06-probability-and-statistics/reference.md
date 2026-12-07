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
