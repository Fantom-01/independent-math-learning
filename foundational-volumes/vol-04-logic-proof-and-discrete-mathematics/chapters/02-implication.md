# 2. Implication, Equivalence, and Valid Arguments

**Starting point:** Propositions, connectives, and truth tables (Chapter 1).

**Destination:** Distinguish a conditional from its converse, translate necessary and sufficient conditions, and test whether conclusions genuinely follow.

## Readiness check

- **2.R1:** Evaluate \(\neg P\lor Q\) when P is true and Q false.
- **2.R2:** Classify \(P\lor\neg P\).
- **2.R3:** Give the negation of \(x>0\) for a fixed real x.

Review Chapter 1 if needed.

## 2.1 When does an if–then claim fail?

The **implication** \(P\Rightarrow Q\) means “if P, then Q.” P is the **antecedent** and Q the **consequent**.

It is false precisely when P is true and Q is false:

| P | Q | \(P\Rightarrow Q\) |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

Thus \(P\Rightarrow Q\) is equivalent to \(\neg P\lor Q\).

Why count the false-antecedent rows as true? The conditional rules out a P-case failing Q. A case in which P does not occur does not violate that rule.

### Worked example: an integer promise

“If n is divisible by 4, then n is even.”

- n = 8: the assumption and conclusion hold.
- n = 6: the assumption fails, but that is not a counterexample.
- A counterexample would have to be divisible by 4 and not even.

This truth convention is called **material implication**. It does not assert that P caused Q, or that a program executes P before Q.

:::figure implication-cases
Only the true-premise, false-conclusion case refutes an implication. False-premise cases do not establish that the premise itself holds.
:::

“If the moon is made of cheese, then 2 + 2 = 4” is true as a material conditional because its conclusion is true. It is not a meaningful causal explanation. Logical form and explanatory relevance are different.

## 2.2 Converse, inverse, and contrapositive

Starting from \(P\Rightarrow Q\):

| Name | Form |
|---|---|
| Converse | \(Q\Rightarrow P\) |
| Inverse | \(\neg P\Rightarrow\neg Q\) |
| Contrapositive | \(\neg Q\Rightarrow\neg P\) |

The original and contrapositive always agree in truth value. The converse and inverse agree with each other, but need not agree with the original.

### Worked example: divisibility and parity

Original: divisible by 4 implies even.

Converse: even implies divisible by 4. False at n = 6.

Contrapositive: not even implies not divisible by 4. True.

The original says nothing that forces an even number to be divisible by 4.

### Guided practice

- **2.G1:** Write the converse and contrapositive of “If a shape is a square, then it is a rectangle.” Give a counterexample to the converse.

## 2.3 Necessary and sufficient conditions

For \(P\Rightarrow Q\):

- P is **sufficient** for Q: P guarantees Q.
- Q is **necessary** for P: P cannot hold without Q.

Being divisible by 4 is sufficient for being even; being even is necessary for being divisible by 4.

“P **only if** Q” means \(P\Rightarrow Q\). The phrase announces a necessary condition Q.

“P **if** Q” means \(Q\Rightarrow P\). The condition after “if” is the premise.

If both directions hold, write \(P\Leftrightarrow Q\), read “P if and only if Q.” This **biconditional** is true when the truth values match.

### Worked example: a genuine equivalence

For an integer n, “n is even” is equivalent to “n = 2k for some integer k.” The second statement is our defining description of evenness.

Proving an “if and only if” theorem usually requires proving **both** directions. One implication alone is not enough.

## 2.4 Validity versus true premises

An **argument** has premises and a conclusion. It is **valid** if no truth assignment makes all its premises true and its conclusion false.

An argument is **sound** if it is valid and its premises are actually true.

Valid forms include:

- **Modus ponens:** \(P\Rightarrow Q\), P; therefore Q.
- **Modus tollens:** \(P\Rightarrow Q\), \(\neg Q\); therefore \(\neg P\).
- **Chain:** \(P\Rightarrow Q\), \(Q\Rightarrow R\); therefore \(P\Rightarrow R\).

### Worked example: the wrong direction

“If it is a square, it is a rectangle. It is a rectangle. Therefore it is a square.”

This **affirms the consequent**. A non-square rectangle makes both premises true and the conclusion false.

“If P then Q; not P; therefore not Q” **denies the antecedent**. It fails because Q might hold for another reason.

### Guided practice

- **2.G2:** A rule says a successful save implies a log entry. No log entry exists. What follows by modus tollens? What extra care would be needed before applying this to a real system?

## 2.5 Logical equivalence is substitutability of truth conditions

Two formulas are **logically equivalent** when they have the same truth value under every assignment. We write \(\equiv\) when emphasising that relationship.

Important examples:

\[
\neg(P\land Q)\equiv\neg P\lor\neg Q,
\]

\[
\neg(P\lor Q)\equiv\neg P\land\neg Q.
\]

These are **De Morgan's laws**. The second means that “neither condition holds” requires both individual negations.

The negation of an implication is:

\[
\neg(P\Rightarrow Q)\equiv P\land\neg Q.
\]

To refute a rule, find a case satisfying its assumptions and failing its promised conclusion.

## 2.6 Preconditions are not conclusions

A function may promise “if the list is sorted, this search returns the correct result.” An unsorted input does not contradict the promise. Nor does the promise guarantee that the list was sorted.

To use the conditional responsibly, establish the precondition. In real systems, also check whether the rule models reality accurately: missing logs could reflect failed logging rather than failed saving.

Logic determines what follows **from** premises. It does not make unverified premises true.

## Chapter summary

An implication fails at a true premise with a false conclusion. Its contrapositive is equivalent; its converse generally is not. Keep necessary and sufficient directions straight, prove both directions of equivalence, and distinguish valid form from true assumptions.

## Independent exercises

### A. Fluency

- **2.01:** Give the truth column of \(P\Rightarrow Q\) in order TT, TF, FT, FF.
- **2.02:** Give the truth column of \(P\Leftrightarrow Q\) in that order.
- **2.03:** Negate \(P\Rightarrow Q\) without an implication symbol.
- **2.04:** Write the contrapositive of “If n is a multiple of 6, then n is divisible by 3.”
- **2.05:** Translate “A only if B” into an implication.
- **2.06:** Translate “A if B” into an implication.

### B. Understanding

- **2.07:** Explain why a false antecedent does not refute an implication.
- **2.08:** Distinguish validity and soundness.
- **2.09:** Which direction makes P sufficient for Q?

### C. Error analysis

- **2.10:** “If n is divisible by 10, n is even. n is even, so n is divisible by 10.” Give a counterexample.
- **2.11:** A learner negates \(P\land Q\) as \(\neg P\land\neg Q\). Correct it.

### D. Applications

- **2.12:** A specification says “authenticated implies a valid token.” Is a valid token necessary or sufficient for authentication according to that statement alone?
- **2.13:** From \(P\Rightarrow Q\) and P, name the valid conclusion and argument form.
- **2.14:** From \(P\Rightarrow Q\) and \(\neg Q\), name the conclusion and form.

### E. Transfer and review

- **2.15:** Use a truth table to compare \(P\Rightarrow Q\) and its contrapositive.
- **2.16:** Give a truth assignment refuting the argument \(P\Rightarrow Q,\ \neg P\), therefore \(\neg Q\).
- **2.17:** Write “neither P nor Q” using negations and conjunction.
- **2.18:** Is \(P\Rightarrow(P\lor Q)\) a tautology? Explain.
- **2.19:** What two implications are required to prove \(P\Leftrightarrow Q\)?

### F. Optional challenge

- **2.20:** Show that \((P\Rightarrow Q)\land(Q\Rightarrow R)\) logically implies \(P\Rightarrow R\), reasoning about the only possible way the latter could fail.

<!-- SOLUTIONS -->

**2.R1** F or F is \(\boxed{\text{F}}\).

**2.R2** A **tautology**.

**2.R3** \(\boxed{x\le0}\).

**2.G1** Converse: every rectangle is a square, false for a 2-by-3 rectangle. Contrapositive: if a shape is not a rectangle, it is not a square.

**2.G2** The save was **not successful**, if the premise really holds. In an actual system, verify that logging cannot fail independently and that the entry was searched for correctly.

**2.01** \(\boxed{\text{T,F,T,T}}\).

**2.02** \(\boxed{\text{T,F,F,T}}\).

**2.03** \(\boxed{P\land\neg Q}\).

**2.04** If n is not divisible by 3, then it is not a multiple of 6.

**2.05** \(\boxed{A\Rightarrow B}\).

**2.06** \(\boxed{B\Rightarrow A}\).

**2.07** The conditional forbids P occurring without Q. When P does not occur, that forbidden combination has not happened.

**2.08** Validity concerns whether true premises could lead to a false conclusion. Soundness additionally requires that the actual premises are true.

**2.09** \(\boxed{P\Rightarrow Q}\).

**2.10** n = **6** is even but not divisible by 10. The argument affirms the consequent.

**2.11** \(\boxed{\neg P\lor\neg Q}\). Failure of either conjunct is enough.

**2.12** A valid token is **necessary**. The statement alone does not make it sufficient.

**2.13** Q, by **modus ponens**.

**2.14** \(\neg P\), by **modus tollens**.

**2.15** Both columns, in TT, TF, FT, FF order, are \(\boxed{\text{T,F,T,T}}\).

**2.16** P false, Q true. Both premises are true, while \(\neg Q\) is false.

**2.17** \(\boxed{\neg P\land\neg Q}\).

**2.18** **Yes.** If P is true, the disjunction is true. If P is false, the implication is true.

**2.19** Prove \(P\Rightarrow Q\) and \(Q\Rightarrow P\).

**2.20** Suppose the final implication failed. Then P would be true and R false. The first premise would force Q true; the second would then force R true, a contradiction. No assignment can make both premises true and the final implication false.
