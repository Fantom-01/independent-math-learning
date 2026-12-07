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

<!-- SOLUTIONS -->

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
