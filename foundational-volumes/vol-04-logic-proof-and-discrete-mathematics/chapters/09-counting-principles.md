# 9. Binomial Counting, Inclusion–Exclusion, and Pigeonholes

**Starting point:** Subsets, combinations, and sum/product counting.

**Destination:** Explain binomial identities, correct overlap, and prove guaranteed collisions without confusing certainty with probability.

## Readiness check

- **9.R1:** Evaluate \(\binom52\).
- **9.R2:** How many subsets has a 3-element set?
- **9.R3:** If two sets overlap, why can their cardinalities not always simply be added?

Review Chapters 4 and 8 if needed.

## 9.1 Pascal's identity counts by one object's status

For \(1\le k\le n-1\):

\[
\binom nk=\binom{n-1}{k-1}+\binom{n-1}k.
\]

Fix one distinguished person in an n-person population. A k-person committee either includes that person or excludes them.

- Include: choose k − 1 from the other n − 1.
- Exclude: choose k from the other n − 1.

The cases are disjoint and exhaustive, proving the identity.

The boundary coefficients \(\binom n0=\binom nn=1\) form the edges of **Pascal's triangle**. Every interior entry is the sum of the two above.

### Worked example

\[
\binom62=\binom51+\binom52=5+10=15.
\]

## 9.2 The binomial theorem counts term choices

For nonnegative integer n:

\[
(a+b)^n=\sum_{k=0}^{n}\binom nk a^{n-k}b^k.
\]

The sum notation means add the expression for every integer k from 0 through n.

In the product of n brackets \((a+b)\), choose either a or b from each bracket. To obtain \(a^{n-k}b^k\), choose exactly k brackets contributing b. There are \(\binom nk\) ways.

This explains the coefficients rather than asking you to memorise a triangle of numbers.

### Worked example: \((a+b)^4\)

\[
a^4+4a^3b+6a^2b^2+4ab^3+b^4.
\]

Setting a = b = 1 gives:

\[
\sum_{k=0}^{n}\binom nk=2^n.
\]

All subsets are partitioned by their size, so this also has a direct counting interpretation.

### Guided practice

- **9.G1:** Expand \((x+1)^5\) using binomial coefficients, and check the coefficients' sum.

## 9.3 Inclusion–exclusion repairs overlap

For finite sets:

\[
\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert.
\]

Members of the intersection were added twice; subtract one copy.

### Worked example: two skill groups

Seven learners know Python, five know JavaScript, and three know both. The number knowing at least one is \(7+5-3=9\).

:::figure overlap-counting
Four learners are Python-only, three know both, and two are JavaScript-only. The union therefore has nine members.
:::

“Python or JavaScript” here includes both. “Exactly one” would be \(7+5-2(3)=6\).

For three sets:

\[
\begin{aligned}
\lvert A\cup B\cup C\rvert
&=\lvert A\rvert+\lvert B\rvert+\lvert C\rvert\\
&\quad-\lvert A\cap B\rvert-\lvert A\cap C\rvert-\lvert B\cap C\rvert\\
&\quad+\lvert A\cap B\cap C\rvert.
\end{aligned}
\]

An element in all three is first counted 3 times, then removed 3 times, so one final addition restores its required single count. Pairwise intersection counts in this formula include the triple intersection.

### Guided practice

- **9.G2:** In a group of 20, 12 study A, 9 study B, and 5 study both. Find the number studying at least one, exactly one, and neither.

## 9.4 Pigeonholes force a collision

If more than k objects are placed into k boxes, some box contains at least two.

Proof: if every box held at most one, there would be at most k objects, contradicting the stated total.

### Worked example: birth months

Among 13 people, at least two share a birth month, because there are only 12 month categories. This says nothing about sharing the same day.

:::figure pigeonholes
Seven objects in three boxes force some box to hold at least three. The pictured 3–2–2 allocation attains that minimum maximum load.
:::

More generally, N objects in k ≥ 1 boxes force one box to contain at least:

\[
\left\lceil\frac Nk\right\rceil.
\]

The **ceiling** \(\lceil t\rceil\) is the least integer at least t. If every box held fewer than that many, the total would be too small. Equivalently, a maximum load smaller than N/k is impossible.

For 22 jobs on 5 machines, one machine receives at least \(\lceil22/5\rceil=5\) jobs. This is a counting guarantee, not a statement about execution time.

## 9.5 Choosing the right boxes is the hard part

### Worked example: equal remainders

Choose 6 integers. Their remainders on division by 5 fall in five boxes 0,1,2,3,4. Two share a remainder, so their difference is divisible by 5.

The objects are integers; the boxes are remainder classes. A good classification turns a numerical claim into a collision statement.

### Worked example: repeated degree in a simple graph

The graph language is developed in Chapter 12, but the counting idea is useful now. In a group of n ≥ 2 people with mutual acquaintance and no self-acquaintance, each person knows 0 through n − 1 others.

However, counts 0 and n − 1 cannot both occur: someone knowing everybody would know the person supposedly knowing nobody. At most n − 1 count values occur among n people. Thus two have the same acquaintance count.

Naively using n boxes for n people would not force a collision; the boundary restriction is crucial.

## 9.6 Guarantees are not probabilities

Pigeonhole arguments establish something must happen, not how likely it is before the guarantee threshold.

Two people might share a month in a group of 2; thirteen guarantees it. The probability of a collision in smaller groups needs assumptions and probability theory.

Similarly, mapping an enormous input space into a smaller finite hash space guarantees some collisions. It does not identify which inputs collide or prove a particular hash method safe or unsafe for every intended use.

## Chapter summary

Binomial coefficients count choices within products. Inclusion–exclusion corrects multiplicity. Pigeonholes prove unavoidable collisions once suitable categories are identified, but probability questions require additional reasoning.

## Independent exercises

### A. Fluency

- **9.01:** Evaluate \(\binom63\).
- **9.02:** Give the coefficient of \(a^2b^3\) in \((a+b)^5\).
- **9.03:** Evaluate \(\sum_{k=0}^{4}\binom4k\).
- **9.04:** If \(\lvert A\rvert=10,\lvert B\rvert=8,\lvert A\cap B\rvert=3\), find union size.
- **9.05:** Put 17 objects into 4 boxes. What load is guaranteed in some box?
- **9.06:** How many people guarantee two sharing a birth month?

### B. Understanding

- **9.07:** Why subtract one intersection in the two-set union formula?
- **9.08:** Explain the two committee cases behind Pascal's identity.
- **9.09:** Does a collision guarantee tell you its probability below the threshold?

### C. Error analysis

- **9.10:** A learner adds 8 Python users and 7 SQL users and reports 15 distinct users, although 4 use both. Correct it.
- **9.11:** A learner says 12 people guarantee a repeated birth month. Give a possible counterexample.

### D. Applications

- **9.12:** In 30 users, 18 enable A, 14 enable B, and 6 enable both. How many enable neither?
- **9.13:** A hash function maps 101 distinct inputs into 100 output values. What must occur?
- **9.14:** Twenty-three tasks are assigned to 6 workers. What task count must at least one worker receive?

### E. Transfer and review

- **9.15:** Expand \((x+1)^4\).
- **9.16:** For sets with sizes 8,7,6, pairwise intersections 3,2,2, and triple intersection 1, find the union size.
- **9.17:** Among 8 integers, prove two have the same remainder modulo 7.
- **9.18:** With \(\lvert A\rvert=9,\lvert B\rvert=6,\lvert A\cap B\rvert=4\), count elements in exactly one.
- **9.19:** Explain why \(\binom n0+\cdots+\binom nn=2^n\) by counting subsets.

### F. Optional challenge

- **9.20:** Choose 6 different numbers from \(\{1,2,\ldots,10\}\). Prove that two chosen numbers sum to 11.

<!-- SOLUTIONS -->

**9.R1** \(\binom52=\boxed{10}\).

**9.R2** \(2^3=\boxed8\).

**9.R3** Shared elements would be counted twice.

**9.G1** \(x^5+5x^4+10x^3+10x^2+5x+1\). Coefficients sum to \(\boxed{32}\), agreeing with \(2^5\).

**9.G2** At least one: \(12+9-5=\boxed{16}\). Exactly one: \(12+9-10=\boxed{11}\). Neither: \(20-16=\boxed4\).

**9.01** \(\boxed{20}\).

**9.02** \(\binom53=\boxed{10}\).

**9.03** \(2^4=\boxed{16}\).

**9.04** \(10+8-3=\boxed{15}\).

**9.05** \(\lceil17/4\rceil=\boxed5\).

**9.06** \(\boxed{13}\).

**9.07** Intersection members appear twice in the sum of the two sizes but should appear once in the union.

**9.08** A committee either contains the distinguished person, leaving k − 1 choices from the others, or does not, leaving k choices. The cases do not overlap.

**9.09** **No.** It is a deterministic bound. Probability requires a model of how outcomes arise.

**9.10** \(8+7-4=\boxed{11}\).

**9.11** One person born in each of the twelve months has no repeated month.

**9.12** Union \(18+14-6=26\); neither \(30-26=\boxed4\).

**9.13** At least two distinct inputs have the same output, by pigeonhole.

**9.14** \(\lceil23/6\rceil=\boxed4\) tasks.

**9.15** \(\boxed{x^4+4x^3+6x^2+4x+1}\).

**9.16** \(8+7+6-3-2-2+1=\boxed{15}\).

**9.17** There are seven remainder classes and eight integers, so a class contains two.

**9.18** \(9+6-2(4)=\boxed7\).

**9.19** Every subset has exactly one size k, and there are \(\binom nk\) subsets of that size. Summing the disjoint size categories counts all \(2^n\) subsets.

**9.20** Partition the ten numbers into five pairs: {1,10}, {2,9}, {3,8}, {4,7}, {5,6}. Six chosen numbers force one pair to have both members chosen.
