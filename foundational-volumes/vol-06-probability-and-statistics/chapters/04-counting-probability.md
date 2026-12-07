# 4. Counting and Probability Foundations

**Starting point:** Fractions, set notation, and the complement of an event.

**Destination:** Build a sample space, count outcomes systematically, apply the probability axioms, use complement and addition rules, and recognise when “equally likely” is an assumption rather than a fact.

## Readiness check

- **4.R1:** Calculate \(3!\).
- **4.R2:** A fair six-sided die is rolled once. Find the probability of an even result.
- **4.R3:** If \(P(A)=0.3\), find \(P(A^c)\).

Review set notation and factorial notation if needed.

## 4.1 Sample spaces and events

A **random experiment** is a procedure whose outcome is not known in advance. The **sample space** \(\Omega\) is the set of all possible outcomes. An **event** is a subset of \(\Omega\).

For one roll of a six-sided die,

\[
\Omega=\{1,2,3,4,5,6\}.
\]

The event “the roll is even” is \(A=\{2,4,6\}\). The event “the roll is at most 2” is \(B=\{1,2\}\). Their intersection is \(A\cap B=\{2\}\), their union is \(A\cup B=\{1,2,4,6\}\), and the complement of \(A\) is \(A^c=\{1,3,5\}\).

A sample space should be:

- **exhaustive:** every possible outcome is included;
- **mutually exclusive at the outcome level:** exactly one outcome occurs per trial;
- **detailed enough** to answer the question.

For two coin tosses, writing \(\Omega=\{HH,HT,TH,TT\}\) treats order as part of the outcome. Writing \(\{0,1,2\}\) for the number of heads collapses outcomes and is fine only if the question concerns the count. Collapsing can destroy the information needed to compute probabilities if the collapsed outcomes are not equally likely.

## 4.2 The axioms and their consequences

A probability assignment \(P\) satisfies:

1. \(P(A)\ge0\) for every event \(A\);
2. \(P(\Omega)=1\);
3. if \(A\) and \(B\) are mutually exclusive, then \(P(A\cup B)=P(A)+P(B)\).

The third axiom extends to any finite collection of pairwise disjoint events. From these rules:

\[
P(A^c)=1-P(A),\qquad P(\varnothing)=0.
\]

For any two events, the **general addition rule** is

\[
P(A\cup B)=P(A)+P(B)-P(A\cap B).
\]

The subtraction corrects for double counting the overlap. If \(A\) and \(B\) are mutually exclusive, \(P(A\cap B)=0\) and the formula reduces to the third axiom.

:::figure venn
The union counts both regions; the intersection is counted twice unless it is subtracted once. “Mutually exclusive” and “independent” are different conditions.
:::

Do not confuse the following:

- **Mutually exclusive:** \(A\cap B=\varnothing\), so both cannot happen.
- **Independent:** \(P(A\cap B)=P(A)P(B)\), so knowing one occurred does not change the probability of the other.

If \(P(A)>0\) and \(P(B)>0\), mutually exclusive events cannot be independent: if \(A\) occurs, \(B\) is impossible, which changes its probability from positive to zero.

## 4.3 Equally likely outcomes

If \(\Omega\) has \(N\) equally likely outcomes and event \(A\) contains \(k\) of them, then

\[
P(A)=\frac{k}{N}.
\]

This formula is a consequence of the axioms plus the equal-likelihood assumption. It is not a definition of probability. A loaded die, a biased coin, or a non-random sample can have outcomes that are not equally likely.

For two fair dice, there are \(36\) ordered pairs. The sum 7 occurs for

\[
(1,6),(2,5),(3,4),(4,3),(5,2),(6,1),
\]

so the probability is \(6/36=1/6\). Counting unordered pairs \(\{1,6\},\{2,5\},\{3,4\}\) would give three outcomes, but those unordered pairs are not equally likely: \(\{3,4\}\) can occur in two orders while \(\{1,6\}\) also occurs in two orders, but the pair \(\{3,4\}\) is not twice as likely as a single ordered pair. The safe route is to count equally likely ordered outcomes, or to weight unordered outcomes by their multiplicities.

## 4.4 The multiplication principle

If a task has \(m\) choices for the first stage and, regardless of the first choice, \(n\) choices for the second, then there are \(mn\) ordered pairs.

Three shirts and four pairs of trousers give \(3\cdot4=12\) outfits. Two coin tosses give \(2\cdot2=4\) ordered outcomes. A four-digit code with digits 0–9 repeated freely has \(10^4\) possibilities.

The phrase “regardless of the first choice” matters. If the number of second choices depends on the first, split into cases or draw a tree.

:::figure counting-tree
A tree lists stages and branches. Multiply the branch counts along a path; add the counts across mutually exclusive paths.
:::

## 4.5 Permutations and combinations

A **permutation** is an ordered arrangement. The number of ways to arrange \(n\) distinct objects in order is

\[
n!=n(n-1)\cdots1.
\]

The number of ways to choose and order \(r\) objects from \(n\) distinct objects is

\[
{}_nP_r=\frac{n!}{(n-r)!}.
\]

A **combination** is an unordered selection:

\[
\binom nr={}_nC_r=\frac{n!}{r!(n-r)!}.
\]

For example, choosing a president and secretary from 5 people gives \(5\cdot4=20\) ordered pairs. Choosing a committee of 2 from 5 gives \(\binom52=10\) unordered pairs.

When some objects repeat, divide by the factorials of the repeated counts. The letters of STAT are four symbols with two T's:

\[
\frac{4!}{2!}=12
\]

distinct arrangements.

## 4.6 Sampling with and without replacement

An urn contains 5 red and 3 blue balls, so 8 in total.

**Without replacement:** the first draw is red with probability \(5/8\). Given that, 4 red and 3 blue remain, so the second is red with probability \(4/7\). Both red:

\[
\frac58\cdot\frac47=\frac{20}{56}=\frac{5}{14}.
\]

Equivalently, \(\binom52/\binom82=10/28=5/14\).

**With replacement:** the composition is restored after each draw, so both red:

\[
\frac58\cdot\frac58=\frac{25}{64}.
\]

Without replacement, the draws are dependent: the first result changes the second probability. With replacement, they are independent. This is a model distinction, not a wording trick.

## 4.7 Complement and “at least one”

“At least one” is often easiest through the complement:

\[
P(\text{at least one})=1-P(\text{none}).
\]

For two fair coins, \(P(\text{at least one head})=1-P(TT)=1-1/4=3/4\). For three independent trials each with success probability \(0.1\),

\[
P(\text{at least one success})=1-(0.9)^3=1-0.729=0.271.
\]

The independence is essential. If the trials are dependent, \((0.9)^3\) is not the no-success probability.

## 4.8 Odds

**Odds in favour** of an event with probability \(p\) are \(p:(1-p)\). **Odds against** are \((1-p):p\). Probability \(0.3\) corresponds to odds \(0.3:0.7=3:7\) in favour.

Odds are common in gambling and medical reporting. They are not probabilities: odds can exceed 1, while probabilities cannot. Chapter 13 uses odds ratios to compare groups.

## 4.9 When the model is wrong

A probability answer is only as good as its sample space and assumptions. A coin may be biased; a die may be loaded; a “random” selection may be biased; a server may process requests in bursts rather than independently.

If outcomes are not equally likely, estimate probabilities from long-run relative frequencies or build a model with stated parameters. A simulation can explore a model, but it cannot establish that the model matches reality. The next chapter formalises conditional probability, which is where many apparent paradoxes arise.

### Guided practice

- **4.G1:** Two fair dice are rolled. Find the probability that the sum is 7.
- **4.G2:** How many committees of 3 can be chosen from 6 people?

## Chapter summary

A sample space lists outcomes; events are subsets. Probabilities obey nonnegativity, total probability 1, and addition for disjoint events. The complement and general addition rules follow. Equally likely outcomes require an assumption. Multiplication, permutations, and combinations count ordered and unordered selections. With replacement gives independence; without replacement creates dependence. “At least one” is usually a complement calculation.

## Independent exercises

### A. Fluency

- **4.01:** List the sample space for two tosses of a fair coin and give its size.
- **4.02:** How many outfits can be made from 3 shirts and 4 pairs of trousers?
- **4.03:** Calculate \({}_5P_2\).
- **4.04:** Calculate \(\binom73\).
- **4.05:** An urn has 5 red and 3 blue balls. Two are drawn without replacement. Find the probability both are red.

### B. Understanding

- **4.06:** For the same urn, find the probability both draws are red with replacement.
- **4.07:** Two fair coins are tossed. Find the probability of at least one head.
- **4.08:** A machine has defective rate 0.04. Find the probability a randomly chosen item is not defective.
- **4.09:** If \(A\) and \(B\) are mutually exclusive with \(P(A)=0.2\) and \(P(B)=0.5\), find \(P(A\cup B)\).

### C. Error analysis

- **4.10:** \(P(A)=0.5\), \(P(B)=0.4\), and \(P(A\cap B)=0.2\). Find \(P(A\cup B)\).
- **4.11:** \(P(A)=0.4\), \(P(B)=0.3\), \(P(C)=0.2\); each pair intersection is 0.1 and the triple intersection is 0.05. Find \(P(A\cup B\cup C)\).
- **4.12:** A distribution assigns probabilities \(0.2,0.3,0.4,0.2\) to four outcomes. What is wrong, and what should one value become if the others are kept?

### D. Applications

- **4.13:** In a group of 100, 40 are male and 50 prefer product A; 30 are male and prefer A. Find the probability a random person is male or prefers A.
- **4.14:** Convert probability \(0.3\) to odds in favour.
- **4.15:** Three people are chosen at random. Find the probability that at least two share a birthday, ignoring leap years. (Use the complement.)
- **4.16:** How many distinct arrangements does the word STAT have?

### E. Transfer and review

- **4.17:** From 5 people (3 women, 2 men), choose a committee of 2 with at least one woman. Count the committees.
- **4.18:** An urn has 5 red and 3 blue balls. Find \(P(\text{red then blue})\) without replacement.

### F. Optional challenge

- **4.19:** Three independent trials each have success probability 0.1. Find the probability of at least one success.
- **4.20:** A die is loaded so that 6 is twice as likely as each other face. Explain why the ordinary “6 equally likely outcomes” calculation is invalid, and describe how to assign probabilities.

<!-- SOLUTIONS -->

**4.R1** \(3!=3\cdot2\cdot1=\boxed{6}\).

**4.R2** Three even faces out of six: \(\boxed{1/2}\).

**4.R3** \(1-0.3=\boxed{0.7}\).

**4.G1** Ordered outcomes for two dice number 36. Sum 7 occurs in 6 of them, so \(P=\boxed{1/6}\).

**4.G2** \(\binom63=6!/(3!3!)=\boxed{20}\).

**4.01** \(\{HH,HT,TH,TT\}\), size \(\boxed{4}\).

**4.02** \(3\cdot4=\boxed{12}\).

**4.03** \({}_5P_2=5\cdot4=\boxed{20}\).

**4.04** \(\binom73=7!/(3!4!)=35\), so \(\boxed{35}\).

**4.05** \(\frac58\cdot\frac47=\frac{20}{56}=\boxed{5/14}\).

**4.06** \(\frac58\cdot\frac58=\boxed{25/64}\).

**4.07** \(1-P(TT)=1-\frac14=\boxed{3/4}\).

**4.08** \(1-0.04=\boxed{0.96}\).

**4.09** Disjoint, so add: \(0.2+0.5=\boxed{0.7}\).

**4.10** \(0.5+0.4-0.2=\boxed{0.7}\). The overlap is counted twice if it is not subtracted.

**4.11** Inclusion–exclusion: \(0.4+0.3+0.2-0.1-0.1-0.1+0.05=\boxed{0.65}\).

**4.12** The probabilities sum to \(1.1\), so they cannot all hold. If the first three stay, the last must become \(1-(0.2+0.3+0.4)=\boxed{0.1}\). Other adjustments are possible if the model justifies them.

**4.13** \(P(M\cup A)=P(M)+P(A)-P(M\cap A)=0.4+0.5-0.3=\boxed{0.6}\).

**4.14** \(0.3:(1-0.3)=0.3:0.7=\boxed{3:7}\).

**4.15** \(P(\text{all different})=\frac{365\cdot364\cdot363}{365^3}\approx0.9918\). Therefore \(P(\text{at least a match})\approx1-0.9918=\boxed{0.0082}\).

**4.16** Four letters with two repeated T's: \(4!/2!=\boxed{12}\).

**4.17** Total committees \(\binom52=10\); all-male committees \(\binom22=1\). With at least one woman: \(10-1=\boxed{9}\).

**4.18** \(\frac58\cdot\frac37=\frac{15}{56}\), so \(\boxed{15/56}\).

**4.19** \(1-(0.9)^3=1-0.729=\boxed{0.271}\).

**4.20** The six faces are not equally likely, so counting faces and dividing by 6 is invalid. Let each of faces 1–5 have probability \(q\); then 6 has probability \(2q\). The total is \(5q+2q=7q=1\), so \(q=1/7\) and \(P(6)=2/7\). A simulation or empirical frequency study could check whether this loading model is adequate. The probability calculation is conditional on the loading; it does not prove the die behaves that way.
