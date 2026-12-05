# 7. Induction, Well-Ordering, and Invariants

**Starting point:** Quantifiers, direct proof, contradiction, and sequences.

**Destination:** Use induction without assuming the conclusion, understand strong induction, and recognise properties preserved by repeated operations.

## Readiness check

- **7.R1:** Evaluate \(1+2+3+4\).
- **7.R2:** Expand \(k(k+1)+2(k+1)\).
- **7.R3:** Explain the difference between assuming P(k) temporarily and proving it for every k.

Review proof structure or algebra if needed.

## 7.1 A base and a propagation rule

To prove \(P(n)\) for every integer \(n\ge n_0\), **mathematical induction** requires:

1. **Base:** establish \(P(n_0)\).
2. **Step:** for an arbitrary \(k\ge n_0\), assume P(k) and prove P(k + 1).

The assumption in the step is an **induction hypothesis**. We prove a conditional P(k) implies P(k + 1), not the whole theorem by assumption.

The base supplies the first true instance; the step propagates truth to every later integer.

:::figure induction-chain
The base establishes the first case. The same justified step connects each case to its successor; a missing base or broken link defeats the argument.
:::

The picture is intuition for the induction principle on the natural numbers. An infinite claim is not proved by drawing finitely many arrows.

## 7.2 A complete induction proof

### Worked example: sum of the first n positive integers

Claim, for every integer \(n\ge1\):

\[
1+2+\cdots+n=\frac{n(n+1)}2.
\]

Base n = 1: both sides are 1.

Assume the formula at an arbitrary k ≥ 1. Then:

\[
1+\cdots+k+(k+1)
=\frac{k(k+1)}2+(k+1)
=\frac{(k+1)(k+2)}2.
\]

That is exactly the formula with n = k + 1. Induction completes the proof.

The key step is using the known sum through k, then adding the new term. Writing the desired k + 1 formula and simply declaring it true would be circular.

### Guided practice

- **7.G1:** Prove \(1+3+\cdots+(2n-1)=n^2\) for every integer n ≥ 1 by induction.

## 7.3 An inequality and its starting point

### Worked example: \(2^n\ge n+1\) for n ≥ 0

Base n = 0: \(1\ge1\).

Assume \(2^k\ge k+1\), with k ≥ 0. Then:

\[
2^{k+1}=2\cdot2^k\ge2(k+1)\ge k+2,
\]

because \(2(k+1)-(k+2)=k\ge0\).

Thus the next case holds.

The domain of k justifies the second inequality. Induction inequalities often need this extra check rather than a single unexplained “therefore.”

If a theorem starts at n = 5, its base must cover 5. A step from k to k + 2 would cover only one parity unless enough bases or another argument connects the missing cases.

## 7.4 Strong induction allows all earlier cases

In **strong induction**, assume every case from the starting point through k, then prove k + 1. This is useful when the next object breaks into smaller pieces not necessarily of size k.

### Worked example: every integer n ≥ 2 is a product of primes

Base n = 2: it is prime.

Assume every integer from 2 through k has such a factorisation. For k + 1:

- If prime, it already is a one-factor product.
- If composite, write \(k+1=ab\) with \(2\le a,b<k+1\). Both factors have prime factorisations by the hypothesis; multiplying them gives one for k + 1.

This proves **existence**, not uniqueness, of prime factorisation. Do not claim more than the argument establishes.

Strong and ordinary induction have the same proving power on the natural numbers; they organise the information differently.

### Guided practice

- **7.G2:** Every integer n ≥ 2 can be written \(2a+3b\) with nonnegative integers a,b. Prove this using bases 2 and 3 and a step that adds 2.

## 7.5 Well-ordering and smallest counterexamples

The **well-ordering principle** says every nonempty subset of \(\mathbb N\) has a least element. It does not say every subset of the reals has a least element: the positive reals do not.

This gives another view of induction. If an induction theorem failed, the set of counterexample indices would have a smallest member m. The base excludes \(m=n_0\); therefore \(m-1\ge n_0\). Minimality makes the preceding case true, and the induction step makes m true, contradiction.

This also explains why repeatedly reducing a nonnegative integer cannot continue strictly downward forever.

## 7.6 Invariants survive every legal move

An **invariant** is a property unchanged or preserved by the permitted operations.

Suppose two jars initially contain 4 and 6 counters. A move transfers one counter from one jar to the other, without creating or removing counters. Their total remains 10.

:::figure invariant-jars
Transferring one counter changes each jar's count but preserves their sum. A target total of 11 is unreachable under these rules.
:::

To prove preservation over any number of moves:

- Base: the property holds initially.
- Step: if it holds before a legal move, the move preserves it.

This is induction on the number of moves.

Parity is another common invariant. Starting at an even integer and repeatedly adding or subtracting 2 can never reach an odd integer.

An invariant is not automatically a complete description of reachable states. Equal total may be necessary for reachability without being sufficient under additional move restrictions.

## 7.7 Preserve versus terminate

An invariant says what stays true. A **decreasing nonnegative integer measure** can show that a process stops.

For example, repeatedly subtract 1 from a positive integer until zero. The current value is nonnegative and strictly decreases while a move is allowed. Well-ordering excludes infinitely many such decreases.

A preserved total cannot by itself prove termination: counters can move back and forth between jars forever.

Chapter 16 uses this distinction for algorithm correctness: preserved facts justify answers, while a decreasing measure justifies stopping.

## Chapter summary

State the exact induction claim, prove its base, and justify a general successor step. Strong induction handles arbitrary smaller cases. Well-ordering supports least-counterexample arguments, while invariants and decreasing measures answer different questions about repeated processes.

## Independent exercises

### A. Fluency

- **7.01:** State the base case for a claim about every integer n ≥ 4.
- **7.02:** In an induction on n ≥ 1, what is the hypothesis used in the step?
- **7.03:** Verify the sum formula \(n(n+1)/2\) at n = 5 by direct addition.
- **7.04:** Simplify \(k^2+(2k+1)\).
- **7.05:** Evaluate \(2^0\) and compare with \(0+1\).
- **7.06:** A process starts with 7 counters and only transfers them. What total is invariant?

### B. Understanding

- **7.07:** Why is a base case necessary?
- **7.08:** Why is the induction hypothesis not simply assuming the final theorem?
- **7.09:** Distinguish an invariant from a decreasing termination measure.

### C. Error analysis

- **7.10:** A proof establishes P(1) and P(k) implies P(k + 2), then concludes all positive cases. What is missing?
- **7.11:** A learner says a preserved sum proves a transfer process eventually stops. Give a counterexample process.

### D. Applications

- **7.12:** Starting at 0, allowed moves add or subtract 2. Prove 7 is unreachable.
- **7.13:** Two jars begin with 3 and 8 counters. Transfers are the only moves. Can they end with 5 and 7?
- **7.14:** A loop repeatedly reduces a positive integer by 1. Give a measure proving termination and the relevant domain condition.

### E. Transfer and review

- **7.15:** Prove \(2+4+\cdots+2n=n(n+1)\) for n ≥ 1 by induction.
- **7.16:** Prove \(3^n\ge n+1\) for n ≥ 0 by induction.
- **7.17:** Explain why the positive integers have a least element while the positive reals do not.
- **7.18:** In the prime-factorisation existence proof, why must composite factors a,b be smaller than ab?
- **7.19:** Give a set of real numbers that is nonempty but has no least member.

### F. Optional challenge

- **7.20:** Prove by induction that a finite set of n elements has \(2^n\) subsets, starting with the empty-set case n = 0 and considering whether a new element is included.

<!-- SOLUTIONS -->

**7.R1** \(\boxed{10}\).

**7.R2** \((k+1)(k+2)=k^2+3k+2\).

**7.R3** The hypothesis is one conditional assumption at an arbitrary k. The theorem requires a base and a step covering all later indices.

**7.G1** Base n = 1: \(1=1^2\). If the sum through k is \(k^2\), adding the next odd term \(2k+1\) gives \((k+1)^2\). Therefore all positive cases hold.

**7.G2** Bases: \(2=2(1)+3(0)\), \(3=2(0)+3(1)\). For n ≥ 4, n − 2 ≥ 2. By strong induction, \(n-2=2a+3b\); then \(n=2(a+1)+3b\). Both coefficients remain nonnegative.

**7.01** \(\boxed{P(4)}\).

**7.02** Assume **P(k) for an arbitrary integer k ≥ 1**, and use it to establish P(k + 1).

**7.03** \(1+2+3+4+5=15=5(6)/2\).

**7.04** \(\boxed{(k+1)^2}\).

**7.05** Both equal \(\boxed1\).

**7.06** \(\boxed7\).

**7.07** A propagation rule alone may never start. A false property can imply its next false instance without any instance being true.

**7.08** It assumes only a specified earlier case to prove a conditional step. The base and induction principle establish all cases together.

**7.09** An invariant remains true; a termination measure strictly decreases in a well-founded domain while the loop continues.

**7.10** The proof reaches 1,3,5,… but not the even indices. Add an appropriate second base or a step connecting consecutive cases.

**7.11** Move one counter left, then right, and repeat forever. The total is preserved throughout.

**7.12** Zero is even. Adding or subtracting 2 preserves evenness. By induction on moves, every reachable count is even, but 7 is odd.

**7.13** **No.** Initial total 11 differs from target total 12.

**7.14** The current nonnegative integer value strictly decreases while positive. Nonnegative integers cannot decrease strictly forever.

**7.15** Base n = 1: \(2=1(2)\). Assuming sum \(k(k+1)\), add \(2(k+1)\) to get \((k+1)(k+2)\), the next formula.

**7.16** Base n = 0: \(1\ge1\). If \(3^k\ge k+1\), then \(3^{k+1}\ge3(k+1)\ge k+2\), since the difference is \(2k+1\ge0\).

**7.17** The positive integers have minimum 1. For any positive real x, x/2 is a smaller positive real.

**7.18** Each factor is at least 2, so \(ab\ge2a>a\), and similarly \(ab>b\). This permits the strong hypothesis.

**7.19** For example, \((0,1)\) or all positive real numbers.

**7.20** At n = 0, the empty set has one subset, matching \(2^0=1\). When adding a new element, each old subset produces exactly two new subsets: without it or with it. These two families are disjoint and exhaustive, so the number doubles from \(2^k\) to \(2^{k+1}\).
