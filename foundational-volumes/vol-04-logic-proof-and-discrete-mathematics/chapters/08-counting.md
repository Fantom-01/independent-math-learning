# 8. Counting Choices, Orders, and Subsets

**Starting point:** Finite sets, multiplication, factorial notation introduced below, and careful case distinctions.

**Destination:** Choose a counting method by asking whether order, repetition, and overlap matter, rather than matching a memorised formula to a word.

## Readiness check

- **8.R1:** Calculate \(3\times4\).
- **8.R2:** How many elements are in \(\{a,b,c\}\)?
- **8.R3:** Is the ordered pair (a,b) the same as (b,a) when a ≠ b?

Review sets and ordered pairs if needed.

## 8.1 Count outcomes, not descriptions

A counting problem must specify what makes two outcomes different.

Choosing a chairperson and secretary from three people produces ordered role assignments. Choosing a two-person committee does not distinguish those roles. The same people appear, but the objects being counted differ.

Ask first:

1. What is one outcome?
2. Does order or role matter?
3. Can a choice be repeated?
4. Are the cases disjoint?
5. Does every allowed outcome get counted exactly once?

These questions are more important than recognising the words “permutation” or “combination.”

## 8.2 Sum rule and product rule

If an outcome comes from one of several **disjoint** cases, add the counts. Three red tickets or five blue tickets give eight individual ticket choices if no ticket belongs to both categories.

If an outcome is built through successive choices with fixed numbers of options at each stage, multiply.

### Worked example: two shirts and three trousers

Each shirt can pair with any of three trousers. There are \(2\times3=6\) outfits.

:::figure choice-tree
Each first-stage choice has three possible second-stage choices. The six root-to-leaf paths are the six outfits.
:::

The choices need not be probabilistically independent. Counting needs the specified number of options at each stage, not a probability assumption.

If the second-stage count depends on the first choice, count by cases and add the branch totals.

### Guided practice

- **8.G1:** A shop offers 3 sandwich types and 4 drinks. How many sandwich-and-drink pairs? If one sandwich can pair with only 2 drinks while the other two pair with all 4, how many now?

## 8.3 Factorials and ordered choices without replacement

The **factorial** \(n!\) is \(n(n-1)\cdots1\) for positive integers n, with \(0!=1\).

There are n! orders of n distinct objects: n choices first, n − 1 next, and so on.

The empty arrangement has one possible order—do nothing—which explains the useful \(0!=1\) convention.

### Worked example: three roles from five people

For president, secretary, and treasurer, with no repeated person:

\[
5\cdot4\cdot3=60.
\]

In general, ordered selections of k distinct objects from n are:

\[
P(n,k)=\frac{n!}{(n-k)!},\qquad0\le k\le n.
\]

The formula includes k = 0: there is one empty selection.

## 8.4 Unordered selections

A k-element subset of an n-element set is a **combination**. Its count is:

\[
\binom nk=\frac{n!}{k!(n-k)!}.
\]

Why divide by k!? Every unordered chosen group appears in k! role orders in the ordered count.

### Worked example: a three-person committee from five

The 60 ordered selections count each committee six times, because \(3!=6\). Thus the number is \(60/6=10\).

The division is justified because **every** committee is counted the same number of times. Dividing by a symmetry factor without checking equal multiplicity can give a wrong answer.

:::figure ordered-unordered
The six orders of {A, B, C} represent one unordered committee but six assignments to three distinct roles.
:::

### Guided practice

- **8.G2:** From six people, count (a) a two-person committee; (b) a chairperson and deputy, with distinct people.

## 8.5 Repetition changes the count

A length-k string over an alphabet of n symbols has \(n^k\) possibilities when repetition is allowed and each position has all n choices.

For a 4-digit code, digits 0–9 and leading zero allowed, the count is \(10^4=10,000\).

A 4-digit **whole number** cannot start with zero. Its count is \(9\cdot10^3=9,000\). The word “code” versus “number” changes a condition, not the arithmetic rules.

Without repeated digits, the corresponding counts become \(10\cdot9\cdot8\cdot7\) for codes, and \(9\cdot9\cdot8\cdot7\) for four-digit numbers.

For k = 0 there is one empty string, even if the alphabet is empty. Treat that case directly rather than inferring a general arithmetic meaning for \(0^0\).

## 8.6 Repeated objects and complementary counting

How many distinct orders does the word LEVEL have? If its five letters were labelled distinctly, there would be 5! orders. Swapping the two L labels or the two E labels changes no visible word, so every visible arrangement appears \(2!\,2!\) times:

\[
\frac{5!}{2!\,2!}=30.
\]

For repeated types with counts \(n_1,\ldots,n_r\), summing to n, the count is \(n!/(n_1!\cdots n_r!)\).

Sometimes count the **complement** instead. For binary strings of length 5, there are 32 total and only one with no 1s. Thus 31 contain at least one 1.

The complement must be taken inside the correct universe of outcomes.

## 8.7 Bijections justify counting shortcuts

Subsets of an n-element set correspond to binary strings of length n: put 1 for included and 0 for excluded. This is a bijection, so both counts are \(2^n\).

Choosing k people to include is equivalent to choosing n − k to exclude:

\[
\binom nk=\binom n{n-k}.
\]

This is a **combinatorial proof**: the equality counts the same objects through a reversible correspondence, rather than simplifying factorials.

## Chapter summary

Define the outcome. Add disjoint alternatives, multiply successive choices, distinguish order from selection, and account for repetition. A correct count needs exhaustive coverage and controlled multiplicity.

## Independent exercises

### A. Fluency

- **8.01:** Count outfits from 4 shirts and 3 trousers.
- **8.02:** Evaluate \(5!\).
- **8.03:** Count ordered pairs of distinct people from 7.
- **8.04:** Count three-person committees from 7.
- **8.05:** Count binary strings of length 6.
- **8.06:** Count 3-digit codes with repetition allowed and leading zero allowed.

### B. Understanding

- **8.07:** Why does choosing a committee differ from assigning distinct roles?
- **8.08:** Why is division by k! justified in the combination formula?
- **8.09:** Explain the one empty selection counted by \(\binom n0=1\).

### C. Error analysis

- **8.10:** A learner counts 3-digit whole numbers as \(10^3\). Correct the leading-zero condition.
- **8.11:** A learner adds counts of overlapping categories without adjustment. Explain the possible double count.

### D. Applications

- **8.12:** A password is 4 lowercase letters, all 26 allowed at every position. Count passwords, allowing repetition.
- **8.13:** Choose a leader and deputy from 8 distinct people. Count assignments.
- **8.14:** Choose 2 backup servers from 8 distinct servers. Count choices.

### E. Transfer and review

- **8.15:** Count 4-digit codes without repeated digits, allowing leading zero.
- **8.16:** Count 4-digit whole numbers without repeated digits.
- **8.17:** Count distinct arrangements of AAB.
- **8.18:** Count binary strings of length 5 with at least one 1.
- **8.19:** Explain why \(\binom83=\binom85\).

### F. Optional challenge

- **8.20:** A five-person team must be chosen from 4 engineers and 3 designers, with exactly 3 engineers. Count it and justify why the counts multiply.

<!-- SOLUTIONS -->

**8.R1** \(\boxed{12}\).

**8.R2** \(\boxed3\).

**8.R3** **No**, because pair order matters.

**8.G1** First \(3\cdot4=\boxed{12}\). With the restriction, add branch counts \(2+4+4=\boxed{10}\).

**8.G2** Committee \(\binom62=\boxed{15}\). Roles \(6\cdot5=\boxed{30}\).

**8.01** \(4\cdot3=\boxed{12}\).

**8.02** \(5\cdot4\cdot3\cdot2\cdot1=\boxed{120}\).

**8.03** \(7\cdot6=\boxed{42}\).

**8.04** \(\binom73=35\).

**8.05** \(2^6=\boxed{64}\).

**8.06** \(10^3=\boxed{1,000}\).

**8.07** A committee ignores order; role assignments distinguish which chosen person performs each role.

**8.08** Every k-person subset has exactly k! orders. The ordered count includes each subset equally often.

**8.09** There is exactly one subset with no members: the empty set.

**8.10** First digit has 9 choices, then 10 each: \(\boxed{900}\).

**8.11** An outcome belonging to both categories appears in both counts, so adding counts counts it twice.

**8.12** \(26^4=\boxed{456,976}\).

**8.13** \(8\cdot7=\boxed{56}\).

**8.14** \(\binom82=\boxed{28}\).

**8.15** \(10\cdot9\cdot8\cdot7=\boxed{5,040}\).

**8.16** \(9\cdot9\cdot8\cdot7=\boxed{4,536}\).

**8.17** \(3!/2!=\boxed3\): AAB, ABA, BAA.

**8.18** \(2^5-1=\boxed{31}\).

**8.19** Choosing the 3 included objects uniquely determines the 5 excluded ones and conversely.

**8.20** Choose 3 of 4 engineers and 2 of 3 designers: \(\binom43\binom32=4\cdot3=\boxed{12}\). Every valid team corresponds to exactly one pair of these choices.
