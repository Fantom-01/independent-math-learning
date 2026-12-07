# 5. Conditional Probability, Independence, and Bayes

**Starting point:** Basic probability, two-way tables, and fractions.

**Destination:** Compute conditional probabilities, use multiplication and total-probability rules, test independence, and update a probability with Bayes' rule in both formula and natural-frequency form.

## Readiness check

- **5.R1:** If \(P(A\cap B)=0.2\) and \(P(B)=0.5\), find \(P(A\mid B)\).
- **5.R2:** If \(A\) and \(B\) are independent with \(P(A)=0.3\) and \(P(B)=0.4\), find \(P(A\cap B)\).
- **5.R3:** If \(A\) and \(B\) are mutually exclusive, find \(P(A\cap B)\).

Review the multiplication of fractions and two-way tables.

## 5.1 Conditioning restricts the sample space

For events \(A\) and \(B\) with \(P(B)>0\), the **conditional probability** of \(A\) given \(B\) is

\[
P(A\mid B)=\frac{P(A\cap B)}{P(B)}.
\]

Conditioning on \(B\) restricts attention to the part of the sample space where \(B\) occurs. The numerator is the part of \(A\) inside that restricted world; the denominator rescales so probabilities again sum to 1.

Equivalently,

\[
P(A\cap B)=P(B)P(A\mid B)=P(A)P(B\mid A).
\]

This **multiplication rule** is the basis for tree diagrams and for Bayes' rule.

A two-way table makes conditional probability concrete. If 60 of 100 people are female and 30 of those 60 like a product, then

\[
P(\text{likes}\mid\text{female})=\frac{30/100}{60/100}=\frac{30}{60}=0.5.
\]

The denominator is the row total, not the grand total. Reversing the conditioning generally changes the answer:

\[
P(\text{female}\mid\text{likes})=\frac{30}{40}=0.75
\]

if 40 people in total like the product. \(P(A\mid B)\) and \(P(B\mid A)\) are different quantities.

## 5.2 Independence

Events \(A\) and \(B\) are **independent** if

\[
P(A\cap B)=P(A)P(B).
\]

When \(P(B)>0\), this is equivalent to \(P(A\mid B)=P(A)\): knowing \(B\) occurred does not change the probability of \(A\). Independence is symmetric.

Independence is a modelling claim, not a default. Coin tosses are often modelled as independent; draws without replacement are not. Two events can be independent in one population and dependent in another.

### Mutually exclusive versus independent

These concepts are frequently confused.

- **Mutually exclusive:** \(A\cap B=\varnothing\). Both cannot happen.
- **Independent:** \(P(A\cap B)=P(A)P(B)\). One event carries no information about the other.

If \(P(A)>0\) and \(P(B)>0\), mutually exclusive events are **not** independent. Indeed, \(P(A\mid B)=0\ne P(A)\). The events “rain today” and “no rain today” are mutually exclusive; they are not independent.

A common error is to see \(P(A\cap B)=0\) and call the events independent because the product is zero. The product is zero only if at least one marginal probability is zero. With positive marginals, an intersection of zero signals mutual exclusivity, not independence.

## 5.3 Total probability

If \(B_1,\dots,B_k\) partition the sample space—exactly one occurs—then

\[
P(A)=\sum_{i=1}^k P(B_i)P(A\mid B_i).
\]

For two complementary cases,

\[
P(A)=P(B)P(A\mid B)+P(B^c)P(A\mid B^c).
\]

This is the **law of total probability**. It is often drawn as a tree: first branch on the partition, then branch on the event.

:::figure conditional-tree
A tree multiplies along paths and adds across mutually exclusive paths. The first branches are a partition; the second branches are conditional probabilities.
:::

### Worked example: two suppliers

A factory buys 60% of a component from supplier A and 40% from supplier B. The defect rates are 2% and 5%, respectively. The overall defect probability is

\[
0.6(0.02)+0.4(0.05)=0.012+0.020=0.032.
\]

If a defective component is found, what is the probability it came from A?

\[
P(A\mid D)=\frac{P(A\cap D)}{P(D)}
=\frac{0.012}{0.032}=0.375.
\]

Supplier A supplies the majority of components but only 37.5% of the defective ones, because its defect rate is lower.

## 5.4 Bayes' rule

For a partition \(B_i\),

\[
P(B_j\mid A)=
\frac{P(B_j)P(A\mid B_j)}
{\sum_i P(B_i)P(A\mid B_i)}.
\]

The numerator is the probability of the path “\(B_j\) and \(A\).” The denominator is the total probability of \(A\), summing over all paths. Bayes' rule is therefore just conditional probability applied after a total-probability calculation.

The terms have names:

- \(P(B_j)\) is the **prior** probability, before seeing \(A\).
- \(P(A\mid B_j)\) is the **likelihood** of the evidence under \(B_j\).
- \(P(B_j\mid A)\) is the **posterior** probability, after seeing \(A\).

The prior is not an opinion that can be ignored. A screening test with high sensitivity and specificity can still yield a low posterior probability of disease when the disease is rare. This is the **base-rate** phenomenon.

## 5.5 Screening and natural frequencies

Suppose a disease affects 1% of a population. A test is positive in 99% of diseased people (sensitivity) and negative in 95% of healthy people (specificity). Thus 5% of healthy people test positive (false positives).

Using a hypothetical 10,000 people:

- 100 have the disease; 99 test positive.
- 9,900 are healthy; 5% of them, or 495, test positive.
- Total positives: \(99+495=594\).
- Of the positives, \(99/594\approx0.167\) have the disease.

So \(P(\text{disease}\mid+)\approx16.7\%\), despite a “99% accurate” test. The test is good at detecting disease among the diseased, but most positives come from the much larger healthy group.

:::figure bayes-frequency
Natural frequencies make the denominator visible. The relevant question is “among all positives, how many are true positives?” not “among diseased people, how many test positive?”
:::

This is not a paradox. It is a consequence of two different conditional probabilities:

\[
P(+\mid D)=0.99
\quad\text{but}\quad
P(D\mid +)\approx0.167.
\]

Confusing them is the **inverse fallacy**. A related error, the **prosecutor's fallacy**, treats the probability of a random match as the probability of innocence. If a DNA profile occurs in 1 in a million people, a city of five million may contain several matches; the evidence must be combined with other information and a prior, not inverted by itself.

## 5.6 Conditional probability is not causation

\(P(\text{disease}\mid\text{symptom})\) describes co-occurrence in a population. It does not by itself say that the symptom causes the disease or that the disease causes the symptom. Conditional probabilities are ingredients in causal reasoning, but causal claims need design assumptions (Chapter 15).

Similarly, a high \(P(A\mid B)\) does not imply a high \(P(B\mid A)\). The two are linked by Bayes' rule and the priors. Always ask which conditional the question actually asks for.

## 5.7 Independence in sequences

With replacement, draws from an urn are independent: the composition is restored. Without replacement, they are dependent. In the 5-red, 3-blue urn,

\[
P(R_2\mid R_1)=\frac47,\qquad P(R_2\mid B_1)=\frac57.
\]

Interestingly, the marginal probability of a red on the second draw is still

\[
P(R_2)=\frac58\cdot\frac47+\frac38\cdot\frac57=\frac{5}{8}.
\]

Equal marginal probabilities do not imply independence. The conditional probabilities differ even though the unconditional one matches. Independence is about the conditional distribution, not just one marginal coincidence.

## 5.8 Checking a conditional calculation

1. Identify the conditioning event; it goes in the denominator.
2. Write the joint probability in the numerator.
3. Check that the result lies in \([0,1]\).
4. Compare \(P(A\mid B)\) with \(P(A)\); if they differ, the events are dependent in this population.
5. For Bayes, check that the posterior-weighted paths sum to 1 and that the answer is plausible given the base rate.

A table, a tree, and a formula should agree. If they do not, the error is usually in the denominator or in which branch represents the event.

### Guided practice

- **5.G1:** In a group of 200 students, 120 pass. Of the 120 who pass, 70 studied; of the 80 who fail, 30 studied. Find \(P(\text{studied}\mid\text{pass})\).
- **5.G2:** A disease has prevalence 1%, sensitivity 99%, and specificity 95%. Find \(P(\text{disease}\mid+)\) using natural frequencies.

## Chapter summary

Conditional probability restricts the sample space. Multiplication gives joint probabilities; total probability sums over a partition; Bayes reverses the conditioning. Independence is \(P(A\cap B)=P(A)P(B)\), not emptiness of the intersection. Mutually exclusive events with positive probabilities are dependent. Screening illustrates the base-rate effect: sensitivity is not the same as the probability of disease given a positive test. Always identify which conditional is being asked.

## Independent exercises

### A. Fluency

- **5.01:** In a group of 200 students, 120 pass. Of the 120 who pass, 70 studied; of the 80 who fail, 30 studied. Find \(P(\text{studied}\mid\text{pass})\).
- **5.02:** \(P(A)=0.6\) and \(P(B\mid A)=0.5\). Find \(P(A\cap B)\).
- **5.03:** Supplier A provides 60% of parts with defect rate 0.02; B provides 40% with defect rate 0.05. Find the overall defect probability.
- **5.04:** \(P(A)=0.4\), \(P(B)=0.5\), \(P(A\cap B)=0.2\). Are A and B independent?

### B. Understanding

- **5.05:** \(P(A)=0.3\), \(P(B)=0.4\). Find \(P(A\cap B)\) if (a) A and B are mutually exclusive; (b) A and B are independent. Can both hold?
- **5.06:** A family has two children. Given that at least one is a boy, find the probability both are boys. Assume independent sexes with equal probability.
- **5.07:** \(P(\text{rain})=0.2\), \(P(\text{umbrella}\mid\text{rain})=0.9\), \(P(\text{umbrella}\mid\text{no rain})=0.1\). Find \(P(\text{rain}\mid\text{umbrella})\).
- **5.08:** If A and B are independent with \(P(A)=0.3\), \(P(B)=0.4\), find \(P(A^c\cap B^c)\).

### C. Error analysis

- **5.09:** An urn has 5 red and 3 blue balls. Find \(P(R_2\mid R_1)\) and compare it with \(P(R_2)\) to show the draws are dependent.
- **5.10:** From the same urn, find \(P(R_1\cap B_2\cap R_3)\) without replacement.
- **5.11:** Machine A makes 60% of items with 2% defects; machine B makes 40% with 5% defects. Given a defective item, find \(P(A\mid D)\).

### D. Applications

- **5.12:** Prevalence 2%, sensitivity 90%, specificity 90%. Find \(P(D\mid+)\).
- **5.13:** In 10,000 people with prevalence 1%, sensitivity 99%, specificity 95%, construct the natural-frequency table and find \(P(D\mid+)\).
- **5.14:** Explain the difference between \(P(A\mid B)\) and \(P(A\cap B)\), using a concrete example.
- **5.15:** A DNA profile has a random-match probability of 1 in 1,000,000. A city has 5,000,000 people. Why is “the probability the defendant is guilty is 1 in 1,000,000” wrong?

### E. Transfer and review

- **5.16:** Two fair coins are tossed. Let A = first is heads, B = second is heads, C = both coins match. Show that A and B are independent, but A, B, C are not mutually independent.
- **5.17:** \(P(A)=0.5\), \(P(B\mid A)=0.4\), \(P(B\mid A^c)=0.2\). Find \(P(A\mid B)\).
- **5.18:** A simulation repeats 10,000 times: draw X uniformly from \(\{1,2,3\}\), then accept if a second uniform draw is less than X/3. What does the accepted proportion estimate, and why is it not exact?

### F. Optional challenge

- **5.19:** With 5 red and 3 blue balls, show that \(P(R_2)=5/8\) both with and without replacement, yet the draws are dependent without replacement.
- **5.20:** A screening programme tests a rare disease with a highly sensitive test. Write a short policy paragraph explaining why a positive result should be followed by a confirmatory test, using base rates and false positives.

<!-- SOLUTIONS -->

**5.R1** \(P(A\mid B)=0.2/0.5=\boxed{0.4}\).

**5.R2** \(0.3\cdot0.4=\boxed{0.12}\).

**5.R3** \(\boxed{0}\), because the events cannot occur together.

**5.G1** \(P(\text{studied}\mid\text{pass})=70/120=\boxed{7/12\approx0.583}\).

**5.G2** \(P(+)=0.01(0.99)+0.99(0.05)=0.0099+0.0495=0.0594\). Then \(P(D\mid+)=0.0099/0.0594\approx\boxed{0.167}\).

**5.01** \(70/120=\boxed{7/12\approx0.583}\).

**5.02** \(P(A\cap B)=0.6\cdot0.5=\boxed{0.3}\).

**5.03** \(0.6(0.02)+0.4(0.05)=0.012+0.020=\boxed{0.032}\).

**5.04** \(P(A)P(B)=0.4\cdot0.5=0.2=P(A\cap B)\), so they are \(\boxed{\text{independent}}\).

**5.05** (a) Mutually exclusive gives \(P(A\cap B)=\boxed{0}\). (b) Independent gives \(0.3\cdot0.4=\boxed{0.12}\). Both cannot hold, because \(0\ne0.12\) and both probabilities are positive.

**5.06** The equally likely ordered outcomes with at least one boy are \(BB,BG,GB\). Only \(BB\) has two boys, so the probability is \(\boxed{1/3}\).

**5.07** Numerator \(0.2(0.9)=0.18\). Denominator \(0.18+0.8(0.1)=0.18+0.08=0.26\). Thus \(0.18/0.26=\boxed{9/13\approx0.692}\).

**5.08** Complements of independent events are independent, so \(P(A^c\cap B^c)=0.7\cdot0.6=\boxed{0.42}\). Equivalently, \(1-P(A\cup B)=1-(0.3+0.4-0.12)=0.42\).

**5.09** \(P(R_2\mid R_1)=4/7\approx0.571\). The unconditional probability is \(P(R_2)=5/8=0.625\). Since \(0.571\ne0.625\), the second draw depends on the first.

**5.10** \(\frac58\cdot\frac37\cdot\frac46=\frac{60}{336}=\boxed{5/28}\).

**5.11** \(P(D)=0.6(0.02)+0.4(0.05)=0.032\). \(P(A\cap D)=0.012\). Thus \(P(A\mid D)=0.012/0.032=\boxed{0.375}\).

**5.12** Numerator \(0.02(0.9)=0.018\). False positives \(0.98(0.1)=0.098\). Total positives \(0.116\). Thus \(0.018/0.116\approx\boxed{0.155}\).

**5.13** Disease: 100 people, 99 positive, 1 negative. Healthy: 9,900 people, 495 positive, 9,405 negative. Total positives 594. \(P(D\mid+)=99/594=\boxed{1/6\approx0.167}\).

**5.14** \(P(A\cap B)\) is the probability both occur, a fraction of the whole population. \(P(A\mid B)\) is the probability A occurs among the subpopulation where B occurs. For example, the probability a person is female and likes tea is not the probability a tea-liker is female.

**5.15** The random-match probability is \(P(\text{match}\mid\text{innocent})\), not \(P(\text{innocent}\mid\text{match})\). In a city of five million, about five people may match by chance. The posterior depends on the prior probability of guilt and on how the suspect was found. The two conditional probabilities are related by Bayes' rule but are not equal.

**5.16** \(P(A\cap B)=1/4=P(A)P(B)\), so A and B are independent. But \(C\) occurs exactly when A and B agree; given A and B, C is determined. \(P(A\cap B\cap C)=P(A\cap B)=1/4\), while \(P(A)P(B)P(C)=1/8\). Pairwise independence does not imply mutual independence.

**5.17** \(P(B)=0.5(0.4)+0.5(0.2)=0.2+0.1=0.3\). \(P(A\cap B)=0.2\). Thus \(P(A\mid B)=0.2/0.3=\boxed{2/3}\).

**5.18** It estimates \(P(U_2<U_1/3)\) where \(U_1\in\{1,2,3\}\) and \(U_2\) is uniform on \([0,1]\). By total probability this is \(\frac13(1/3+2/3+1)=\frac13\cdot2=\boxed{2/3}\). The simulation is random, so the observed proportion differs from \(2/3\) by Monte Carlo error; it is not an exact evaluation.

**5.19** With replacement, \(P(R_2)=5/8\) directly. Without replacement, \(P(R_2)=P(R_1)P(R_2\mid R_1)+P(B_1)P(R_2\mid B_1)=\frac58\cdot\frac47+\frac38\cdot\frac57=\frac{20+15}{56}=\frac{5}{8}\). Yet \(P(R_2\mid R_1)=4/7\ne5/8\), so the events are dependent. Equal marginals do not establish independence.

**5.20** Because the disease is rare, most positive results can be false positives even when sensitivity and specificity are high. A positive result raises the probability relative to the prior, but it may still be far below 50%. A confirmatory test with a different error profile reduces the chance that a single false positive leads to unnecessary treatment, and it avoids communicating a conditional probability as if it were a diagnosis.
