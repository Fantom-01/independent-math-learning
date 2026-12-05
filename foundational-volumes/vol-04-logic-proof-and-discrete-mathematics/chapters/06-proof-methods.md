# 6. Building Proofs and Finding Counterexamples

**Starting point:** Implications, quantifiers, and elementary integer arithmetic.

**Destination:** Write direct, contrapositive, contradiction, and case-based proofs; recognise circular reasoning and insufficient examples.

## Readiness check

- **6.R1:** Write the contrapositive of \(P\Rightarrow Q\).
- **6.R2:** Expand \((2k+1)^2\).
- **6.R3:** What makes a value a counterexample to a universal implication?

Review Chapters 2–3 or algebra in Volume 2 as needed.

## 6.1 Start by unpacking definitions

A proof is a logically justified argument establishing the claim from stated assumptions and accepted facts.

For integers:

- n is **even** if n = 2k for some integer k.
- n is **odd** if n = 2k + 1 for some integer k.
- \(a\mid b\), read “a divides b,” means \(b=ak\) for some integer k.

To prove a universal implication, take an arbitrary allowed object, assume its premise, and derive its conclusion. “Arbitrary” does not mean specially chosen for convenience.

### Worked example: a direct parity proof

Claim: the sum of two odd integers is even.

Let the integers be \(2a+1\) and \(2b+1\), with a,b integers. Their sum is:

\[
(2a+1)+(2b+1)=2(a+b+1).
\]

The bracket is an integer, so the result is even by definition.

The closing sentence matters: it explains how the algebra establishes the property, rather than leaving an expression without interpretation.

### Guided practice

- **6.G1:** Prove directly that the product of an even integer and any integer is even.

## 6.2 Contraposition can make the premise useful

To prove \(P\Rightarrow Q\), it is equivalent to prove \(\neg Q\Rightarrow\neg P\).

### Worked example: if \(n^2\) is even, n is even

The contrapositive says: if n is not even, then \(n^2\) is not even.

Every integer is even or odd. For odd \(n=2k+1\):

\[
n^2=4k^2+4k+1=2(2k^2+2k)+1,
\]

which is odd. Thus the contrapositive holds, proving the original.

We did not prove the converse by mistake. The converse—an even n has even square—is also true, but it is a different implication.

:::figure proof-routes
A direct proof travels from P to Q. A contrapositive proof travels from not Q to not P, using an equivalent implication.
:::

## 6.3 Contradiction: assume the claim fails

To prove P by contradiction, assume \(\neg P\) along with the other premises and derive an impossibility.

### Worked example: \(\sqrt2\) is irrational

Suppose \(\sqrt2=a/b\) for integers a,b in lowest terms with \(b>0\). Squaring gives \(a^2=2b^2\), so \(a^2\) is even. By the previous result, a is even; write a = 2k.

Substitute:

\[
4k^2=2b^2,\qquad b^2=2k^2.
\]

Thus b is even too. Then a and b share factor 2, contradicting the choice of lowest terms. Therefore no such rational representation exists.

Each ingredient has a role: integer parity, the earlier lemma about squares, and the lowest-terms assumption. “Suppose rational; contradiction” without that chain is not a proof.

Contraposition and contradiction are related but not identical descriptions. A contrapositive proof establishes a particular equivalent implication; contradiction assumes the desired conclusion is false and derives inconsistency.

## 6.4 Cases must cover the domain

### Worked example: \(n(n+1)\) is even for every integer n

If n is even, its product with n + 1 is even. If n is odd, n + 1 is even, so the product is even. Every integer falls in one case, completing the proof.

The cases need not always be disjoint, but they must cover every allowed input. Missing a zero or negative case is a common gap.

### Worked example: absolute value

For real x, prove \(\lvert x\rvert\ge x\).

- If \(x\ge0\), then \(\lvert x\rvert=x\).
- If \(x<0\), then \(\lvert x\rvert=-x>x\).

Both cases establish the claimed inequality.

### Guided practice

- **6.G2:** Prove by parity cases that \(n^2+n\) is even for every integer n.

## 6.5 A counterexample must satisfy the assumptions

Claim: “Every positive real x satisfies \(x^2\ge x\).”

x = 1/2 refutes it: \(1/4<1/2\). A negative example would not meet the positive-input assumption.

For an existential statement, one failed value is not enough to refute it. For a universal statement, one successful value is not enough to prove it.

A counterexample is often the fastest way to learn what a missing hypothesis should be. Here \(x\ge1\) would make the inequality true.

## 6.6 Prove both directions when required

Claim: n is even if and only if \(n^2\) is even.

- If n = 2k, then \(n^2=4k^2=2(2k^2)\), even.
- If \(n^2\) is even, Section 6.2 proves n is even.

Together they establish the biconditional. Repeating the first direction in different wording would not prove the second.

## 6.7 Common proof failures

**Circular reasoning:** assume a statement equivalent to the conclusion without establishing it. “n is even because its square is even, and the square is even because n is even” proves neither direction from no premise.

**Reversible-looking algebra:** squaring an equation may add candidates. From x = 2, one may infer \(x^2=4\), but reversing that step needs both signs.

**An unnamed integer:** from \(n=2t\), evenness follows only if t is an integer. Every real n can be written as \(2(n/2)\).

**Conclusion by confidence:** a diagram, numerical pattern, or persuasive analogy may suggest a claim without establishing it.

Useful proof writing is explicit about the particular gap a reader could reasonably question. It need not explain \(2+2=4\) every time, but it should not hide the crucial inference.

## Chapter summary

Translate definitions into usable assumptions. Choose a proof route matching the claim, cover every case, justify the conclusion, and test whether your counterexample actually belongs to the stated domain.

## Independent exercises

### A. Fluency

- **6.01:** Write the general form of an even integer and an odd integer.
- **6.02:** Prove that the sum of two even integers is even.
- **6.03:** Prove that an even integer plus an odd integer is odd.
- **6.04:** Prove that the product of two odd integers is odd.
- **6.05:** Give a counterexample to “every real x has \(x^2>x\).”
- **6.06:** Write “3 divides n” as an equation with an integer witness.

### B. Understanding

- **6.07:** Why must the bracket in \(2(a+b)\) be an integer to establish evenness?
- **6.08:** Why does proving a converse alone not establish the original implication?
- **6.09:** What must be checked when dividing an equation by a variable expression?

### C. Error analysis

- **6.10:** A learner proves every integer is even by writing \(n=2(n/2)\). Identify the missing condition.
- **6.11:** A learner tests n = 1,2,3 and concludes \(n^2+n\) is always even. Replace the evidence with a general proof.

### D. Applications

- **6.12:** A process changes an integer count by 2 each step. Prove that one step preserves its parity.
- **6.13:** Prove that if an integer ID is divisible by 6, it is divisible by 3.
- **6.14:** Refute “passing two test cases guarantees a program works for every integer input” by describing a function that behaves correctly only at those cases.

### E. Transfer and review

- **6.15:** Prove by contraposition: if \(n^2\) is odd, n is odd.
- **6.16:** Prove that if \(a\mid b\) and \(a\mid c\), then \(a\mid(b+c)\).
- **6.17:** Prove that \(\lvert x\rvert\ge0\) for every real x by cases.
- **6.18:** Prove that the square of an odd integer leaves remainder 1 on division by 4, using its expanded form.
- **6.19:** Give a positive-real counterexample to “\(x^2\ge x\) for every positive x,” and state a sufficient added restriction.

### F. Optional challenge

- **6.20:** Prove that no integer is both even and odd. You may use the fact that no integer lies strictly between 0 and 1.

<!-- SOLUTIONS -->

**6.R1** \(\neg Q\Rightarrow\neg P\).

**6.R2** \(\boxed{4k^2+4k+1}\).

**6.R3** It satisfies the premise and fails the conclusion within the stated domain.

**6.G1** Write the even integer as 2k and the other as m, with k,m integers. Their product \(2(km)\) is twice an integer, hence even.

**6.G2** If n is even, \(n(n+1)\) has an even factor. If n is odd, n + 1 is even. Since \(n^2+n=n(n+1)\), the result follows in both cases.

**6.01** \(\boxed{2k,\ 2k+1}\), with integer k.

**6.02** \(2a+2b=2(a+b)\), twice an integer.

**6.03** \(2a+(2b+1)=2(a+b)+1\), one more than an even integer.

**6.04** \((2a+1)(2b+1)=2(2ab+a+b)+1\), odd.

**6.05** x = **0** or x = **1** gives equality, not a strict greater-than relation.

**6.06** \(\boxed{n=3k\text{ for some }k\in\mathbb Z}\).

**6.07** Evenness is twice an **integer**, not twice an arbitrary real. Integers are closed under addition, so a + b is allowed.

**6.08** Converse and original need not be equivalent. An implication can be true while its converse has a counterexample.

**6.09** Establish that the divisor is nonzero, or examine its zero cases separately before dividing.

**6.10** n/2 need not be an integer. For n = 3 it is 1.5, which does not witness evenness.

**6.11** Write \(n^2+n=n(n+1)\). Consecutive integers have opposite parity, so one factor is even and the product is even.

**6.12** An even n = 2k becomes \(2(k+1)\); an odd n = 2k + 1 becomes \(2(k+1)+1\). Subtracting 2 works similarly.

**6.13** n = 6k implies n = 3(2k), with integer 2k. Thus 3 divides n.

**6.14** Suppose the intended output is zero for every input, and the tested inputs are a,b. A faulty function returning \((n-a)(n-b)\) passes both tests but fails at any integer distinct from a,b.

**6.15** Contrapositive: if n is even, n = 2k, so \(n^2=2(2k^2)\) is even. Therefore odd square implies odd n.

**6.16** Write b = ak and c = al with integers k,l. Then \(b+c=a(k+l)\), so a divides the sum.

**6.17** If \(x\ge0\), \(\lvert x\rvert=x\ge0\). If x < 0, \(\lvert x\rvert=-x>0\).

**6.18** For n = 2k + 1, \(n^2=4k(k+1)+1\). The first term is divisible by 4, leaving remainder 1.

**6.19** x = **1/2** gives \(1/4<1/2\). The restriction \(\boxed{x\ge1}\) is sufficient, because \(x(x-1)\ge0\).

**6.20** If n = 2a = 2b + 1 for integers a,b, then \(a-b=1/2\). The left side is an integer, but 1/2 lies strictly between 0 and 1. Contradiction.
