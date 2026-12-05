# Logic, Proof, and Discrete Mathematics

**Volume 4 · Mathematics for Independent Learners**

## How to use this book

This volume studies the reasoning beneath mathematics and much of computing. How can a conclusion follow from assumptions? What does “for every” actually require? How can a calculation become a proof, a pattern become a theorem, or an algorithm come with a correctness guarantee?

**Discrete mathematics** studies structures built from distinct elements: integers, finite arrangements, networks, strings, and algorithmic steps. “Discrete” does not mean disconnected from other mathematics. Its methods also clarify functions, geometry, probability, and later analysis.

### Prerequisites and destination

You need the arithmetic and algebra of Volumes 1–2 and the function language of Volume 3. Calculus is not required. Any new number-theoretic or algorithmic terminology is defined before it is needed.

The aim is not to replace intuition with symbols. It is to make intuition accountable: define the claim, expose its assumptions, and justify the steps.

### The route

Chapters 1–3 develop statements, implications, and quantifiers. Chapters 4–5 study sets, relations, and functions. Chapters 6–7 turn those foundations into proof methods and induction.

Chapters 8–9 develop counting. Chapters 10–11 study integers and modular arithmetic. Chapters 12–13 introduce graphs and trees. Chapters 14–16 connect recursion, efficiency, and correctness to algorithms.

The order is a teaching route, not a claim that every branch requires every earlier chapter. Cumulative exercises intentionally connect them.

### Study by producing arguments

For a worked proof, cover the next line and ask what would justify it. Then try the guided practice. In independent exercises, write sentences connecting the mathematical steps. A page of correct-looking equations can still fail to establish the requested conclusion.

For each argument, ask:

1. What exactly is the statement?
2. Which values or objects does it cover?
3. What am I allowed to assume?
4. Why does each step follow?
5. Have I proved every required direction or case?
6. Can I test my interpretation with an example or counterexample?

Difficulty writing a proof is not evidence that you lack mathematical ability. It often exposes a missing definition, an unrecognised case, or a conclusion that was never precise enough.

### Solutions and navigation

Every labelled question has a worked solution in the final part of the book. **Click a question label to go to its solution; click the solution label to return.** The contents and PDF bookmarks provide further navigation.

For example, **7.12** is Chapter 7, Exercise 12; **7.R1** is a readiness question; **7.G1** is guided practice. Some questions contain multiple parts.

A proof may have several valid solutions. Compare the logic, not the wording. After reading a solution, close it and reconstruct the argument.

### Examples, tests, and exhaustive checks

One example can refute an “always” claim if it meets the assumptions and fails the conclusion. Several successful examples generally do not establish an infinite claim.

But **exhaustively checking every case of a finite problem can be a proof**. A complete truth table does exactly that. Distinguish a representative sample from a genuinely exhaustive search.

Computer checks are useful when the representation, bounds, and implementation are correct. They do not automatically justify an unexamined mathematical model or an infinite extrapolation.

### Conventions

- \(\mathbb N=\{0,1,2,\ldots\}\); positive integers begin at 1.
- \(\mathbb Z,\mathbb Q,\mathbb R\) denote integers, rational numbers, and real numbers.
- Finite sets do not count repeated entries as new elements.
- Unless stated otherwise, graphs are finite, simple, and undirected.
- Algorithm examples use Python-like pseudocode. You need no programming experience; each operation and convention is explained.
- A logical implication describes truth conditions, not necessarily causation or execution order.
- Definitions and domains are part of the mathematics, not optional qualifications.

### Why this matters beyond exercises

Precise conditions improve specifications. Counterexamples improve debugging. Invariants explain why a loop remains safe. Counting and graph structure clarify what an algorithm must handle. Proof teaches you to distinguish confidence, evidence, and necessity.

Those habits can improve reasoning outside mathematics too—but only when you consciously apply them. Learning the symbol for implication alone does not make an argument sound.


---

# 1. Statements, Connectives, and Truth Tables

**Starting point:** Ordinary arithmetic and a willingness to distinguish a sentence from a claim.

**Destination:** Translate basic statements into logical form, evaluate connectives, and use complete truth tables as finite proofs.

## Readiness check

- **1.R1:** Is \(7+5=12\) true or false?
- **1.R2:** Is every integer positive? Give a counterexample if not.
- **1.R3:** Explain the difference between checking three numbers and checking every integer.

No prior symbolic logic is assumed.

## 1.1 A statement has a definite truth value

A **proposition**, or statement, is a declarative claim that is true or false in the setting under discussion.

“Seven is prime” is true. “Nine is prime” is false. Both are propositions.

“Close the door” is a command, not a proposition. “Is seven prime?” is a question. “\(x>3\)” does not yet have a definite truth value without a value or quantification for x; Chapter 3 calls it a predicate.

A difficult or unknown claim may still be a proposition. Knowing whether it is true is different from having a definite truth value.

We use letters such as P and Q to represent propositions. The letters represent whole claims, not necessarily numbers.

## 1.2 Negation

The **negation** \(\neg P\), read “not P,” is true exactly when P is false.

| P | \(\neg P\) |
|---|---|
| T | F |
| F | T |

T and F abbreviate true and false. Negation reverses the truth value; it does not simply replace a word with an emotional opposite.

### Worked example: negate a numerical claim

The negation of \(x>5\), once x is fixed as a real number, is \(x\le5\), not \(x<5\). Equality belongs in the negation because 5 is not greater than 5.

The negation of “all the files are readable” is not “none are readable.” It is “at least one file is not readable.” Quantifiers will make this precise.

## 1.3 And, inclusive or, and exclusive or

The **conjunction** \(P\land Q\) is true only when both statements are true.

The **disjunction** \(P\lor Q\) is true when at least one is true, including when both are true. Mathematical “or” is inclusive unless stated otherwise.

**Exclusive or**, written \(P\oplus Q\), is true when exactly one is true.

| P | Q | \(P\land Q\) | \(P\lor Q\) | \(P\oplus Q\) |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | T |
| F | T | F | T | T |
| F | F | F | F | F |

:::figure connective-cases
The four possible input pairs exhaust the cases for two propositions. AND accepts only TT; inclusive OR accepts every pair except FF.
:::

### Worked example: two conditions in a specification

Let P mean “the account is active” and Q mean “the token is valid.” A rule requiring both is \(P\land Q\). A rule accepting either condition, including both, is \(P\lor Q\).

Those are different specifications. Logic cannot decide which one the service ought to use; it can clarify the consequences of each.

### Guided practice

- **1.G1:** For P false and Q true, evaluate \(\neg P,\ P\land Q,\ P\lor Q,\ P\oplus Q\).

## 1.4 Parentheses protect meaning

Compare \(\neg(P\lor Q)\) with \((\neg P)\lor Q\). At P false and Q true:

- The first is the negation of true, so false.
- The second is true or true, so true.

Negation applies to its stated group. This book uses parentheses wherever the grouping might be unclear rather than expecting you to infer a convention from a long symbol string.

### Worked example: \((P\lor Q)\land\neg P\)

| P | Q | \(P\lor Q\) | \(\neg P\) | Final expression |
|---|---|---|---|---|
| T | T | T | F | F |
| T | F | T | F | F |
| F | T | T | T | T |
| F | F | F | T | F |

The expression is true exactly when P is false and Q is true.

Build intermediate columns. Guessing the final column mentally is more error-prone, especially with several negations.

## 1.5 Tautology, contradiction, and contingency

A **tautology** is true for every truth assignment. \(P\lor\neg P\) is an example.

A **contradiction** is false for every assignment. \(P\land\neg P\) is an example.

A **contingent** formula is true for some assignments and false for others, such as \(P\land Q\).

A formula with n distinct proposition letters has \(2^n\) truth assignments: two choices for each letter. For three letters, the eight rows should include every T/F triple once.

This is an exhaustive finite check, not a few illustrative examples. A completed, correct truth table establishes the formula's behaviour for every assignment to its proposition letters.

### Guided practice

- **1.G2:** Make the truth table for \(P\land\neg P\), and classify it.

## 1.6 Logical structure and actual truth

A truth table treats the proposition letters as independently assignable inputs. Actual claims may have additional relationships.

Let P mean “n is divisible by 4” and Q mean “n is even.” Not every truth assignment is possible for an integer n: P true with Q false cannot occur. The connective's truth table still defines how it works; mathematics supplies constraints on which rows describe a particular situation.

In code, `and`, `or`, and `not` often resemble these operations, but languages may use short-circuit evaluation or return non-Boolean values. This book's logical formulas have Boolean truth values. Do not infer a programming language's detailed behaviour from the notation alone.

## Chapter summary

Propositions have truth values. Negation, conjunction, and disjunction have precise definitions. State whether “or” is inclusive, preserve grouping, and distinguish exhaustive truth-table proof from sampling a larger or infinite domain.

## Independent exercises

### A. Fluency

- **1.01:** With P true and Q false, evaluate \(P\land Q\) and \(P\lor Q\).
- **1.02:** With P false and Q false, evaluate \(\neg(P\lor Q)\).
- **1.03:** With P true and Q true, evaluate \(P\oplus Q\).
- **1.04:** Negate \(x\ge7\) for a fixed real x.
- **1.05:** How many rows does a truth table with four proposition letters require?
- **1.06:** Evaluate \((P\lor Q)\land\neg Q\) when P is true and Q false.

### B. Understanding

- **1.07:** Why is a false arithmetic claim still a proposition?
- **1.08:** Explain inclusive versus exclusive or using two conditions that are both true.
- **1.09:** Why can a complete truth table prove something that three successful numerical examples usually cannot?

### C. Error analysis

- **1.10:** A learner negates \(x<4\) as \(x>4\). Correct the boundary.
- **1.11:** A learner says \(P\lor Q\) is false when both inputs are true. Which operation have they confused it with?

### D. Applications

- **1.12:** Let A mean “permission granted” and B mean “file exists.” Translate “the file exists and permission is not granted.”
- **1.13:** A rule accepts “a password or a security key, or both.” Which connective fits?
- **1.14:** A rule accepts exactly one of two options. Evaluate acceptance when both are selected.

### E. Transfer and review

- **1.15:** Make the final truth column of \(\neg P\lor Q\), in row order TT, TF, FT, FF.
- **1.16:** Classify \(P\lor\neg P\).
- **1.17:** Classify \((P\land Q)\land\neg P\).
- **1.18:** Give an assignment showing \(\neg(P\lor Q)\) differs from \(\neg P\lor Q\).
- **1.19:** Is “\(x+1=3\)” a proposition without any further specification of x? Explain.

### F. Optional challenge

- **1.20:** Use a complete truth table to show that \(\neg(P\land Q)\) and \(\neg P\lor\neg Q\) agree in every case.



---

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



---

# 3. Predicates, Quantifiers, and Precise Negation

**Starting point:** Connectives, implications, and logical equivalence.

**Destination:** State exactly which objects a claim covers, negate quantified statements correctly, and distinguish a shared witness from one that depends on the input.

## Readiness check

- **3.R1:** Negate \(x>5\) for a fixed real x.
- **3.R2:** Give the one truth assignment refuting \(P\Rightarrow Q\).
- **3.R3:** What does “at least one” allow: one only, or possibly several?

Review Chapters 1–2 as needed.

## 3.1 Predicates need a domain

A **predicate** is a statement-form containing variables, such as \(P(n)\): “n is even.”

Specifying n makes a proposition. A **quantifier** can also turn it into a proposition by stating how many allowed values satisfy it.

\[
\forall x\in D,\ P(x)
\]

means “for every x in domain D, P(x).”

\[
\exists x\in D,\ P(x)
\]

means “there exists at least one x in D for which P(x).”

A value establishing an existential claim is a **witness**. A value refuting a universal claim is a **counterexample**.

### Worked example: the domain changes the answer

\(\exists x\in\mathbb R,\ x^2=2\) is true, with witness \(\sqrt2\).

\(\exists x\in\mathbb Z,\ x^2=2\) is false: integer squares near 2 are 1 and 4.

The symbols did not change except for the domain, but the truth did.

## 3.2 Universal and existential claims require different work

To prove \(\forall x\in D,\ P(x)\), take an **arbitrary** allowed x and show the property. Checking one specially convenient x is not enough unless D contains only that x.

To prove \(\exists x\in D,\ P(x)\), one valid witness is enough. It need not be unique.

To refute \(\exists x\in D,\ P(x)\), show that **every** allowed value fails. One failed candidate does not do that.

### Worked example: integers and successors

\(\forall n\in\mathbb Z,\ \exists m\in\mathbb Z,\ m>n\) is true. Given any n, choose \(m=n+1\).

The choice of m depends on n. That dependence is permitted by the quantifier order.

### Guided practice

- **3.G1:** Over the integers, decide whether each is true: (a) \(\forall n,\exists m,\ m=n+2\); (b) \(\exists m,\forall n,\ m=n+2\). Justify.

## 3.3 Negating a quantifier

Failure of “every” means “at least one failure.” Failure of “there exists” means “every candidate fails”:

\[
\neg(\forall x\in D,\ P(x))\equiv\exists x\in D,\ \neg P(x),
\]

\[
\neg(\exists x\in D,\ P(x))\equiv\forall x\in D,\ \neg P(x).
\]

### Worked example: a test specification

Original: “Every submitted file passes the check.”

Negation: “At least one submitted file does not pass.”

“No submitted file passes” is stronger and is not the correct negation.

### Worked example: negate an implication inside a universal statement

Original: \(\forall n\in\mathbb Z,\ (n>0\Rightarrow n^2>n)\).

Negation:

\[
\exists n\in\mathbb Z,\ (n>0\land n^2\le n).
\]

The original is actually false at n = 1. The counterexample meets the positive premise and fails the strict conclusion.

## 3.4 Order matters

Compare:

\[
\forall x\ \exists y\ R(x,y)
\quad\text{and}\quad
\exists y\ \forall x\ R(x,y).
\]

The first permits a different y for each x. The second requires one y that works for every x.

On \(D=\{1,2,3\}\), let \(R(x,y)\) mean \(x=y\). For every x, choose y = x, so the first is true. No single y equals all three inputs, so the second is false.

:::figure quantifier-grid
The diagonal entries are true for x = y. Every row has a witness, but no one column works for all rows.
:::

Two consecutive universal quantifiers may be swapped, and two consecutive existential quantifiers may be swapped, when the domains are independent. A universal and an existential generally may not.

### Guided practice

- **3.G2:** Negate “For every real x there exists a real y with \(y>x\),” preserving quantifier order correctly.

## 3.5 Exactly one requires existence and uniqueness

“There exists exactly one x satisfying P(x)” means:

1. Some x satisfies P.
2. Any two satisfying values are equal.

For \(x+3=8\) over the reals, x = 5 exists, and subtracting 3 from any purported solution forces it to be 5.

For \(x^2=4\), solutions exist but are not unique: 2 and \(-2\).

Finding one answer does not prove uniqueness. Proving that at most one answer is possible does not prove existence. Both obligations matter.

## 3.6 Empty domains and vacuous truth

A universal statement over an empty set is true: there is no allowed counterexample. An existential statement over an empty set is false: there is no witness.

“Every integer strictly between 2 and 3 is even” is vacuously true because there are no such integers. It does not claim that one exists.

Similarly, “every element of A has property P” does not imply A is nonempty. If existence matters to a specification, state it separately.

In programming, checking that all entries of an empty list pass a test may return true. That is consistent with universal quantification, but may not match the business requirement “there is at least one valid entry.”

## 3.7 Free variables and scope

In \(\forall x\in\mathbb R,\ x<y\), x is bound by the quantifier but y is **free**. The truth still depends on y, unless it too is fixed or quantified.

The **scope** of a quantifier is the expression it governs. Parentheses and explicit domains prevent accidental changes of meaning.

Precise notation helps, but writing a clear sentence is often better than stacking symbols whose dependencies you have not understood.

## Chapter summary

State the domain. Universal claims need arbitrary-case coverage; existential claims need witnesses. Negation swaps quantifiers and negates the inner condition. Quantifier order controls dependence, and uniqueness needs both existence and at-most-one reasoning.

## Independent exercises

### A. Fluency

- **3.01:** Translate “Every integer has an integer successor” with quantifiers.
- **3.02:** Negate \(\forall x\in D,\ P(x)\).
- **3.03:** Negate \(\exists x\in D,\ P(x)\).
- **3.04:** Negate “Some real x satisfies \(x^2<0\).”
- **3.05:** Give a witness for \(\exists n\in\mathbb Z,\ n^2=9\).
- **3.06:** Give a counterexample to \(\forall n\in\mathbb N,\ n>0\).

### B. Understanding

- **3.07:** Why is one failed candidate insufficient to refute an existential claim?
- **3.08:** Explain why \(\forall x\exists y\) may allow different witnesses.
- **3.09:** Distinguish exactly one from at least one.

### C. Error analysis

- **3.10:** A learner negates “every server responds” as “no server responds.” Correct it.
- **3.11:** A learner finds x = 2 for \(x^2=4\) and claims uniqueness over the reals. Identify the missing case.

### D. Applications

- **3.12:** Translate “Every user has at least one assigned role,” using a relation \(R(u,r)\).
- **3.13:** Translate “There is one role assigned to every user.” Must this mean exactly one such role?
- **3.14:** A validator accepts an empty collection because every element passes. Explain why this may satisfy its logical rule but fail an intended nonempty-input requirement.

### E. Transfer and review

- **3.15:** Negate \(\forall x\in D,\exists y\in E,\ R(x,y)\).
- **3.16:** Negate \(\exists x\in D,\forall y\in E,\ R(x,y)\).
- **3.17:** Is \(\forall x\in\mathbb R,\exists y\in\mathbb R,\ y=x^2\) true? Give the witness rule.
- **3.18:** Is \(\exists y\in\mathbb R,\forall x\in\mathbb R,\ y=x^2\) true? Justify using two inputs.
- **3.19:** Explain the truth values of universal and existential claims over an empty domain.

### F. Optional challenge

- **3.20:** Negate “For every integer n, if n is even then there exists an integer k with \(n=2k\).” Put the negation in words and symbols, with no negation outside a quantifier or implication.



---

# 4. Sets, Membership, and Set Algebra

**Starting point:** Quantifiers, connectives, and finite counting.

**Destination:** Distinguish elements from subsets, calculate set operations, and prove set identities through membership.

## Readiness check

- **4.R1:** Negate “P and Q.”
- **4.R2:** What does “at least one of P,Q” mean?
- **4.R3:** List the even integers from 0 to 6 inclusive.

Review Chapters 1–3 if needed.

## 4.1 A set records membership, not order or repetition

A **set** is a collection of distinct elements. We write \(x\in A\) when x belongs to A, and \(x\notin A\) when it does not.

\[
\{1,2,3\}=\{3,1,2\}=\{1,1,2,3\}.
\]

Order and repeated listings do not change the set. A list or sequence is a different object: order and repetition may matter.

The **cardinality** \(\lvert A\rvert\) of a finite set is its number of elements. Thus \(\lvert\{1,1,2\}\rvert=2\).

The **empty set** \(\varnothing\) has no elements and cardinality zero. The set \(\{\varnothing\}\) contains one element, namely the empty set, so its cardinality is one.

### Worked example: set-builder notation

\[
A=\{n\in\mathbb Z:0\le n<5\}
\]

means the set of integers satisfying the condition after the colon. Thus \(A=\{0,1,2,3,4\}\).

The domain before the colon matters: using real numbers would include infinitely many values such as 0.5.

## 4.2 Subsets and equality

\[
A\subseteq B
\]

means every element of A is an element of B:

\[
\forall x,\ x\in A\Rightarrow x\in B.
\]

A **proper subset**, \(A\subsetneq B\), is a subset that is not equal to B.

Every set is a subset of itself. The empty set is a subset of every set, because it contains no counterexample to the membership implication.

Equality of sets is mutual inclusion:

\[
A=B\quad\text{exactly when}\quad A\subseteq B\text{ and }B\subseteq A.
\]

The element 2 and the set \(\{2\}\) are different objects. In \(A=\{1,2,3\}\), \(2\in A\) and \(\{2\}\subseteq A\). Do not substitute \(\in\) and \(\subseteq\) indiscriminately.

### Guided practice

- **4.G1:** For \(A=\{1,2,3\}\), decide: (a) \(2\in A\); (b) \(\{2\}\subseteq A\); (c) \(\varnothing\subseteq A\); (d) \(\varnothing\in A\).

## 4.3 Union, intersection, and difference

- \(A\cup B\): elements in A **or** B.
- \(A\cap B\): elements in A **and** B.
- \(A\setminus B\): elements in A but not B.

### Worked example

For \(A=\{1,2,3\}\), \(B=\{3,4\}\):

\[
A\cup B=\{1,2,3,4\},\quad A\cap B=\{3\},
\]

\[
A\setminus B=\{1,2\},\quad B\setminus A=\{4\}.
\]

Difference is not commutative.

Sets are **disjoint** when their intersection is empty. Distinct is not the same as disjoint: A and B above differ but share 3.

:::figure set-regions
The overlap represents membership in both sets. The union includes either circle; the difference A minus B excludes the overlap.
:::

## 4.4 Complements need a universe

If U is a specified universe and \(A\subseteq U\), its complement is:

\[
A^c=U\setminus A.
\]

For \(U=\{1,2,3,4,5\}\) and \(A=\{1,3\}\), \(A^c=\{2,4,5\}\).

Changing U changes the complement. There is no context-free list of “everything not in A” that we should silently use.

De Morgan's laws become:

\[
(A\cup B)^c=A^c\cap B^c,\qquad
(A\cap B)^c=A^c\cup B^c.
\]

The same universe must be used throughout.

### Worked example: prove the first law

Take an arbitrary \(x\in U\). Then:

\[
x\in(A\cup B)^c
\]

means x is in neither A nor B. That is equivalent to \(x\in A^c\) and \(x\in B^c\), exactly \(x\in A^c\cap B^c\).

The two sets have identical membership conditions, so they are equal. A shaded diagram illustrates the result; the membership argument covers every allowed element.

### Guided practice

- **4.G2:** Let \(U=\{1,2,3,4,5,6\}\), \(A=\{1,2,3\}\), \(B=\{3,4\}\). Find \((A\cup B)^c\) and \(A^c\cap B^c\).

## 4.5 Cartesian products and power sets

The **Cartesian product** \(A\times B\) consists of ordered pairs \((a,b)\) with \(a\in A,b\in B\).

For \(A=\{1,2\}\), \(B=\{x,y\}\):

\[
A\times B=\{(1,x),(1,y),(2,x),(2,y)\}.
\]

Pair order matters. \(A\times B\) and \(B\times A\) need not be the same set.

The **power set** \(\mathcal P(A)\) is the set of all subsets of A.

For \(A=\{a,b\}\):

\[
\mathcal P(A)=\{\varnothing,\{a\},\{b\},\{a,b\}\}.
\]

A finite n-element set has \(2^n\) subsets: independently include or exclude each element. For the empty set, there is still one subset, itself, so \(\mathcal P(\varnothing)=\{\varnothing\}\).

:::figure subset-choices
Two independent include/exclude choices generate the four subsets of {a, b}, including the empty and full subsets.
:::

## 4.6 Sets in computing

A set can represent users with a permission, files matching a filter, or states reachable by an operation.

Intersection represents satisfying both membership conditions; union represents satisfying at least one. A complement must be relative to the intended universe—such as all current users, not all possible identifiers.

Set notation also helps separate a mathematical specification from a data structure. An implementation may store a set in an array or hash table, but duplicate array entries do not create new set members.

## Chapter summary

Separate membership from inclusion and sets from lists. Set operations correspond to logical connectives. State complement universes, prove equality by membership or both inclusions, and distinguish the empty set from a set containing it.

## Independent exercises

### A. Fluency

- **4.01:** Find \(\lvert\{2,2,4,6\}\rvert\).
- **4.02:** For \(A=\{1,2,4\},B=\{2,3,4\}\), find union and intersection.
- **4.03:** For those sets, find \(A\setminus B\) and \(B\setminus A\).
- **4.04:** With \(U=\{0,1,2,3,4\}\), find the complement of \(\{0,2,4\}\).
- **4.05:** List \(\mathcal P(\{a\})\).
- **4.06:** List \(\{1,2\}\times\{0\}\).

### B. Understanding

- **4.07:** Why is the empty set a subset of every set?
- **4.08:** Distinguish \(\varnothing\) and \(\{\varnothing\}\).
- **4.09:** Why does set difference generally depend on order?

### C. Error analysis

- **4.10:** A learner counts \(\{1,1,2,3\}\) as four elements. Correct it.
- **4.11:** A learner gives \(A^c\) without specifying or knowing a universe. Explain the missing information.

### D. Applications

- **4.12:** Users A = {Ada, Bayo} can read; users B = {Bayo, Chidi} can write. Who can do both?
- **4.13:** Using those sets, who can read or write, including both?
- **4.14:** A system has three independent on/off permissions. How many possible permission subsets exist?

### E. Transfer and review

- **4.15:** List the power set of \(\{a,b\}\).
- **4.16:** State the cardinalities of \(\mathcal P(\varnothing)\) and \(\varnothing\).
- **4.17:** Are \(\{1,2\}\) and \(\{2,3\}\) disjoint?
- **4.18:** Prove \(A\cap B\subseteq A\).
- **4.19:** Give sets showing \(A\cup B\ne A\cap B\) in general.

### F. Optional challenge

- **4.20:** Prove \(A\setminus(B\cup C)=(A\setminus B)\cap(A\setminus C)\) by following an arbitrary element's membership.



---

# 5. Relations, Equivalence, Order, and Functions

**Starting point:** Sets, Cartesian products, quantifiers, and functions.

**Destination:** Recognise different kinds of relationships, build equivalence classes, and distinguish injective, surjective, and bijective functions.

## Readiness check

- **5.R1:** List \(\{0,1\}\times\{0,1\}\).
- **5.R2:** What does \(A\subseteq B\) mean?
- **5.R3:** Can a function give one input two different outputs?

Review Chapter 4 or Volume 3 if needed.

## 5.1 A relation is a set of allowed pairs

A **relation from A to B** is a subset of \(A\times B\). Writing \(aRb\) means \((a,b)\) belongs to that relation.

On \(A=\{1,2,3\}\), “less than” consists of pairs \((1,2),(1,3),(2,3)\).

A relation **on A** is a subset of \(A\times A\). It need not assign any partner to every element, and it may assign several. That makes a general relation more flexible than a function.

Properties of a relation on A:

| Property | Definition |
|---|---|
| Reflexive | Every a satisfies \(aRa\) |
| Symmetric | \(aRb\Rightarrow bRa\) |
| Antisymmetric | \(aRb\land bRa\Rightarrow a=b\) |
| Transitive | \(aRb\land bRc\Rightarrow aRc\) |

Each condition quantifies over all relevant elements. One successful pair or triple does not establish it.

“Symmetric” and “antisymmetric” are not logical opposites. Equality has both properties. Antisymmetry permits both directions when the elements are equal.

## 5.2 Equivalence relations organise sameness

An **equivalence relation** is reflexive, symmetric, and transitive. It formalises “the same according to this criterion,” not necessarily literal equality.

### Worked example: equal remainder on division by 3

On the integers, define \(a\sim b\) when \(a-b\) is a multiple of 3.

- Reflexive: \(a-a=0=3(0)\).
- Symmetric: if \(a-b=3k\), then \(b-a=3(-k)\).
- Transitive: if \(a-b=3k\) and \(b-c=3l\), then \(a-c=3(k+l)\).

The **equivalence class** \([a]\) contains every element related to a. Here there are three classes, represented by 0,1,2.

:::figure equivalence-classes
The same remainder places integers in the same class. The displayed numbers 0–8 illustrate three classes that continue infinitely.
:::

The classes form a **partition**: nonempty, pairwise disjoint parts whose union is the whole set. Two equivalence classes are either equal or disjoint. If they share a member, symmetry and transitivity connect every member of one to the other.

### Guided practice

- **5.G1:** On \(\{0,1,2,3,4,5\}\), relate two numbers when they have the same parity. List the classes and check the equivalence properties.

## 5.3 Partial orders permit incomparable elements

A **partial order** is reflexive, antisymmetric, and transitive.

Numerical \(\le\) is an example. Set inclusion \(\subseteq\) is another.

On \(\mathcal P(\{a,b\})\), the sets {a} and {b} are incomparable: neither contains the other. A partial order need not compare every pair.

A **total order** additionally makes every pair comparable. Ordinary \(\le\) on integers is total.

:::figure subset-order
This Hasse diagram puts larger sets higher. Upward paths represent inclusion; self-relations and redundant transitive edges are omitted.
:::

A **Hasse diagram** is shorthand for a finite partial order: it draws only immediate upward relationships. The absence of a self-loop does not mean the order is not reflexive.

The strict relation \(<\) is not reflexive, so it is not a partial order under this non-strict definition. It is a corresponding **strict order**. State which convention you mean.

## 5.4 A function is a special relation

A function \(f:A\to B\) assigns each input in A exactly one output in B.

- **Injective:** different inputs have different outputs.
- **Surjective:** every element of the stated codomain B is attained.
- **Bijective:** both injective and surjective.

### Worked example: \(f(n)=n+1\), from \(\mathbb N\) to \(\mathbb N\)

It is injective: \(n+1=m+1\) forces n = m.

It is not surjective: zero has no preimage. Choosing codomain \(\{1,2,3,\ldots\}\) instead makes it surjective as well.

The rule alone does not determine surjectivity; the codomain matters.

### Worked example: a surjection that merges inputs

Let \(g(n)=\lfloor n/2\rfloor\), from \(\mathbb N\) to \(\mathbb N\). The **floor** \(\lfloor t\rfloor\) is the greatest integer at most t.

Every m is reached by input 2m, so g is onto. But g(0) = g(1) = 0, so it is not one-to-one.

### Guided practice

- **5.G2:** For \(f:\mathbb Z\to\mathbb Z,\ f(n)=2n\), decide injectivity and surjectivity, giving proofs or counterexamples.

## 5.5 Bijections compare sizes and support inverses

For finite sets, a bijection pairs every element of one set with exactly one of the other. Thus the sets have equal cardinality.

If finite A and B have the same size, a function \(A\to B\) is injective exactly when it is surjective. No collisions means no codomain places remain unused; covering every place leaves no room for collisions.

This fails without finiteness: the successor function above is injective but not onto \(\mathbb N\).

An injective function has an inverse defined on its **range**. To have an inverse defined on the entire stated codomain B, the function must also be onto B.

For a bijection, \(f^{-1}(f(a))=a\) for every a in A, and \(f(f^{-1}(b))=b\) for every b in B.

## 5.6 Composition preserves structure when justified

If \(f:A\to B\) and \(g:B\to C\) are injective, then \(g\circ f\) is injective. Indeed:

\[
g(f(a_1))=g(f(a_2))
\Rightarrow f(a_1)=f(a_2)
\Rightarrow a_1=a_2.
\]

Each implication names the injectivity used. This is a model of a short structural proof.

If both functions are onto their stated codomains, the composition is onto: choose a preimage under g, then one under f.

Applications include identifiers, encodings, database relations, and dependency orders. Similar-looking names do not guarantee the same mathematical property; inspect the actual definition.

## Chapter summary

Relations are sets of pairs. Equivalence relations partition; partial orders organise comparison. Functions add total single-valued assignment, while injection, surjection, and bijection describe how inputs and outputs match.

## Independent exercises

### A. Fluency

- **5.01:** List the relation \(<\) on \(\{1,2,3\}\).
- **5.02:** Is equality on \(\{1,2\}\) reflexive, symmetric, and transitive?
- **5.03:** List the parity classes of \(\{0,1,2,3\}\).
- **5.04:** Is \(<\) on integers reflexive?
- **5.05:** Evaluate \(\lfloor7/2\rfloor\).
- **5.06:** For \(f(n)=n+1\) on \(\mathbb N\), identify an unattained codomain element.

### B. Understanding

- **5.07:** Why are symmetric and antisymmetric not opposites?
- **5.08:** Explain incomparable elements in the subset order.
- **5.09:** Why must a surjectivity claim specify a codomain?

### C. Error analysis

- **5.10:** A learner calls “is a friend of” an equivalence relation because it is symmetric. What else is needed, and why might it fail?
- **5.11:** A learner says \(f(x)=x^2\) from reals to reals is bijective. Identify both failures.

### D. Applications

- **5.12:** An encoding assigns distinct codes to distinct users but leaves unused codes. Which function property holds, and which may fail?
- **5.13:** Two records are related if they have the same customer ID. Assuming exact ID equality, is this an equivalence relation?
- **5.14:** Under subset inclusion, are permission sets {read} and {write} comparable?

### E. Transfer and review

- **5.15:** Is \(f:\mathbb Z\to\mathbb Z,\ f(n)=n-4\) bijective? Give its inverse.
- **5.16:** Is \(f:\mathbb R\to[0,\infty),\ f(x)=x^2\) onto? Is it injective?
- **5.17:** On \(\{1,2\}\), let \(R=\{(1,1),(2,2),(1,2)\}\). Is it a partial order?
- **5.18:** Give two different sets in \(\mathcal P(\{a,b\})\) that are incomparable.
- **5.19:** Prove that the composition of two surjections is surjective.

### F. Optional challenge

- **5.20:** If \(g\circ f\) is injective, prove f is injective. Must g be injective on its entire domain? Give a finite counterexample if not.



---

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



---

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



---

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



---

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



---

# 10. Divisibility, Primes, and the Euclidean Algorithm

**Starting point:** Integer arithmetic, proof methods, and strong induction.

**Destination:** Reason about divisibility, calculate gcd efficiently, recover Bézout coefficients, and distinguish prime-factorisation existence from uniqueness.

## Readiness check

- **10.R1:** Divide 29 by 6, giving quotient and remainder.
- **10.R2:** List the positive divisors of 18.
- **10.R3:** State what \(a\mid b\) means.

Review integer grouping or Chapter 6 as needed.

## 10.1 Divisibility is an integer-witness claim

\[
a\mid b\quad\text{means}\quad b=ak\text{ for some integer }k.
\]

Thus 3 divides −12 with witness −4. A positive divisor does not require a positive quotient.

Every integer divides zero because \(0=a(0)\). Under this definition, zero divides only zero. We will normally use nonzero or positive divisors when discussing quotients and gcd.

If \(a\mid b\) and \(b\mid c\), then \(a\mid c\): write b = ak and c = bl to obtain c = a(kl).

If \(a\mid b\) and \(a\mid c\), a divides every integer combination ub + vc. This follows from \(ub+vc=a(uk+vl)\).

## 10.2 Division with remainder

For an integer a and positive integer b, there are unique integers q,r such that:

\[
a=bq+r,\qquad0\le r<b.
\]

q is the quotient and r the remainder. The positive-divisor condition and remainder interval fix the convention.

### Worked example: a negative dividend

\[
-17=5(-4)+3.
\]

So the remainder is 3, not −2 under our convention.

Uniqueness: if \(bq+r=bq'+r'\), then \(b(q-q')=r'-r\). The right side has magnitude less than b, so the only possible multiple of b is zero. Thus r = r′ and q = q′.

Existence can be justified by taking \(q=\lfloor a/b\rfloor\), which places the remaining amount in the stated interval.

### Guided practice

- **10.G1:** Divide −23 by 7 using the nonnegative-remainder convention, and check the equation.

## 10.3 Greatest common divisors

For nonnegative integers a,b not both zero, \(\gcd(a,b)\) is their greatest positive common divisor.

\(\gcd(0,b)=b\) for b > 0. We leave \(\gcd(0,0)\) outside this book's definition.

If \(a=bq+r\), a and b have exactly the same common divisors as b and r:

- A divisor of a and b divides \(r=a-bq\).
- A divisor of b and r divides \(a=bq+r\).

Therefore:

\[
\gcd(a,b)=\gcd(b,r).
\]

### Worked example: gcd of 252 and 198

\[
252=198+54,\quad198=3(54)+36,
\]

\[
54=36+18,\quad36=2(18)+0.
\]

The last nonzero remainder is 18, so the gcd is 18.

:::figure euclidean-chain
Each remainder step preserves the common divisors. The positive remainders strictly decrease, so the procedure reaches zero.
:::

This **Euclidean algorithm** avoids listing all factors. Termination follows from a decreasing nonnegative integer remainder, not from merely observing a few examples stop.

### Guided practice

- **10.G2:** Find \(\gcd(84,30)\) by the Euclidean algorithm.

## 10.4 Bézout's identity comes from reversing the steps

The gcd can be written as an integer combination:

\[
\gcd(a,b)=ua+vb
\]

for some integers u,v. This is **Bézout's identity**.

For the worked example:

\[
18=54-36=54-(198-3\cdot54)=4\cdot54-198,
\]

and \(54=252-198\), so:

\[
18=4(252)-5(198).
\]

Back-substitution produces coefficients; it does not require guessing them.

Two integers are **coprime** when their gcd is 1. Coprime does not mean that either integer is prime: 8 and 15 are coprime composites.

## 10.5 A prime divisor cannot hide in both factors

If prime p divides ab, then p divides a or p divides b. This is **Euclid's lemma**.

If p does not divide a, then \(\gcd(p,a)=1\), because a prime's only positive divisors are 1 and p. Bézout gives up + va = 1. Multiply by b:

\[
upb+vab=b.
\]

Both left terms are divisible by p, so p divides b.

The statement fails for arbitrary composite divisors: 6 divides \(2\cdot3\), but divides neither factor.

Strong induction in Chapter 7 established prime-factorisation existence for every integer n ≥ 2. Euclid's lemma supplies uniqueness: in two prime products for n, a prime in the first must divide a prime in the second, hence equal it. Cancel that matching prime and repeat. The multisets of prime factors agree.

## 10.6 Infinitely many primes

Suppose a finite list \(p_1,\ldots,p_k\) contained every prime. Consider:

\[
N=p_1p_2\cdots p_k+1.
\]

N > 1 has a prime divisor. None of the listed primes divides N, since each would leave remainder 1. Contradiction.

The proof does **not** say N itself is always prime. It needs only a prime divisor outside the proposed complete list.

:::figure prime-factor-tree
The factorisation 84 = 2 × 2 × 3 × 7 has prime leaves. Existence and uniqueness are separate claims with separate arguments.
:::

To test whether n ≥ 2 is prime by trial division, it is enough to test possible divisors through \(\sqrt n\). If n = ab is composite, both factors cannot exceed \(\sqrt n\), or their product would exceed n.

## Chapter summary

Divisibility uses integer witnesses. Division has a precise remainder convention. Euclid preserves gcd and terminates; reversing it gives Bézout coefficients. Euclid's lemma supports unique factorisation and later modular inverses.

## Independent exercises

### A. Fluency

- **10.01:** Does 4 divide −20? Give the integer witness.
- **10.02:** Divide 47 by 9.
- **10.03:** Divide −14 by 5 with nonnegative remainder.
- **10.04:** Find \(\gcd(48,18)\) by Euclid.
- **10.05:** Find \(\gcd(0,7)\).
- **10.06:** Prime-factorise 90.

### B. Understanding

- **10.07:** Why do a,b and b,r have the same gcd when a = bq + r?
- **10.08:** Why does decreasing positive remainder prove Euclid terminates?
- **10.09:** Does coprime mean both numbers are prime?

### C. Error analysis

- **10.10:** A learner reports remainder −2 for −17 divided by 5. Correct it under our convention.
- **10.11:** A learner says a divisor of ab must divide a or b, even when the divisor is composite. Give a counterexample.

### D. Applications

- **10.12:** Use 84 identical red items and 30 identical blue items to form the greatest number of identical complete packs. Find pack count and contents.
- **10.13:** Find integer u,v with \(1=5u+3v\), using Euclid or inspection.
- **10.14:** To trial-test 97 for primality, which prime divisors need checking, and what is the result?

### E. Transfer and review

- **10.15:** Find \(\gcd(105,42)\).
- **10.16:** Express 6 as an integer combination of 84 and 30.
- **10.17:** Explain why a common divisor of a,b divides a − b.
- **10.18:** Are 8 and 15 coprime?
- **10.19:** Verify that \(2\cdot3\cdot5\cdot7\cdot11\cdot13+1=30,031=59\cdot509\). What does this correct about the infinite-primes proof?

### F. Optional challenge

- **10.20:** Prove that if \(\gcd(a,b)=1\) and \(a\mid bc\), then \(a\mid c\), using Bézout. Assume positive a,b and integer c.



---

# 11. Modular Arithmetic and Finite Encodings

**Starting point:** Remainders, gcd, Bézout, and equivalence relations.

**Destination:** Calculate with congruences, justify cancellation, solve modular equations, and understand the limits of simple encodings.

## Readiness check

- **11.R1:** Find the remainder of 29 on division by 7.
- **11.R2:** Find \(\gcd(5,26)\).
- **11.R3:** Find integers u,v with \(1=3u+7v\).

Review Chapter 10 if needed.

## 11.1 Congruent does not mean equal

For positive modulus m:

\[
a\equiv b\pmod m\quad\text{means}\quad m\mid(a-b).
\]

It is equivalent to a,b having the same remainder upon division by m. Thus \(17\equiv5\pmod{12}\), although 17 ≠ 5.

The standard residues are \(0,1,\ldots,m-1\). Negative values are represented by their nonnegative remainders: \(-1\equiv6\pmod7\).

Congruence is an equivalence relation, just like the remainder classes in Chapter 5. Arithmetic operates on these classes rather than on one specially chosen representative.

:::figure modular-clock
On a seven-position clock, adding 3 to residue 5 reaches residue 1. Passing the last residue wraps to zero.
:::

## 11.2 Reduce after operations

If \(a\equiv b\pmod m\) and \(c\equiv d\pmod m\), then:

\[
a+c\equiv b+d,\qquad ac\equiv bd\pmod m.
\]

For multiplication, \(ac-bd=a(c-d)+d(a-b)\), divisible by m. This proves the rule.

Subtraction and nonnegative integer powers also preserve congruence.

### Worked example: reduce a product

\[
38\cdot47\equiv3\cdot5=15\equiv1\pmod7.
\]

Reducing early keeps the intermediate numbers small without changing the final residue.

### Guided practice

- **11.G1:** Find the residues modulo 9 of \(47+68\) and \(47\cdot68\), reducing before calculating.

## 11.3 Fast powers by repeated squaring

To compute \(3^{13}\pmod7\), note \(13=8+4+1\). Square repeatedly:

\[
3^2\equiv2,\quad3^4\equiv4,\quad3^8\equiv2\pmod7.
\]

Then \(3^{13}\equiv2\cdot4\cdot3=24\equiv3\pmod7\).

The method uses a number of squarings proportional to the number of binary exponent digits, rather than multiplying thirteen copies individually. Chapter 15 makes such efficiency comparisons precise.

The exponent here is nonnegative. Negative powers require an inverse and cannot be assumed to exist for every residue.

## 11.4 Inverses exist exactly for coprime residues

A **multiplicative inverse** of a modulo m is a residue u satisfying:

\[
au\equiv1\pmod m.
\]

Such an inverse exists exactly when \(\gcd(a,m)=1\), for m > 1.

If gcd = 1, Bézout supplies ua + vm = 1, hence au ≡ 1. Conversely, if au − 1 = km, every common divisor of a,m divides 1, so the gcd is 1.

### Worked example: inverse of 5 modulo 26

\[
26=5(5)+1,\qquad1=26-5(5).
\]

Thus −5, or standard residue 21, is an inverse: \(5(21)=105\equiv1\pmod{26}\).

To solve \(5x\equiv7\pmod{26}\), multiply by 21:

\[
x\equiv147\equiv17\pmod{26}.
\]

### Guided practice

- **11.G2:** Find an inverse of 3 modulo 7, then solve \(3x\equiv5\pmod7\).

## 11.5 Cancellation has a condition

From \(ax\equiv ay\pmod m\), cancelling a modulo the same m is valid if a is invertible, equivalently coprime to m.

Without that condition it can fail. Modulo 6:

\[
2(1)\equiv2(4)\pmod6,
\]

but \(1\not\equiv4\pmod6\).

To solve \(2x\equiv2\pmod6\), the integer statement is \(6\mid2(x-1)\), equivalent to \(3\mid(x-1)\). Thus x ≡ 1 modulo 3, giving residues **1 and 4 modulo 6**.

Do not confuse “one class modulo 3” with “one class modulo 6.”

## 11.6 A toy reversible encoding

Encode letters A,…,Z as residues 0,…,25. Define:

\[
c\equiv5p+3\pmod{26}.
\]

Multiplication by 5 is invertible, so decoding is:

\[
p\equiv21(c-3)\pmod{26}.
\]

For H, p = 7. Then c ≡ 38 ≡ 12, the letter M. Decode: \(21(12-3)=189\equiv7\).

:::figure affine-encoding
The forward and inverse calculations return the same message residue. This shows reversibility, not modern cryptographic security.
:::

This **affine cipher** is a teaching example and is easy to break. Reversibility is not security. Real cryptography needs carefully analysed schemes, threat models, and correct implementations—not merely an unfamiliar-looking arithmetic rule.

Modular arithmetic also supports clocks, cyclic arrays, checksums, and remainder-based grouping. A checksum may detect some errors without detecting all of them.

## 11.7 Two simultaneous remainder conditions

Solve \(x\equiv2\pmod3,\ x\equiv3\pmod5\).

Write x = 2 + 3k. Then \(2+3k\equiv3\pmod5\), so \(3k\equiv1\pmod5\). Inverse 2 gives k ≡ 2 modulo 5, hence:

\[
x\equiv8\pmod{15}.
\]

The **Chinese remainder principle** for coprime positive moduli guarantees one class modulo their product. Uniqueness follows because the difference of two solutions is divisible by both moduli, hence by their product when they are coprime.

For existence with moduli m,n > 1 and desired residues a,b, Bézout gives integers u,v with um + vn = 1. Set \(x=b(um)+a(vn)\). Modulo m, the first term vanishes and vn is congruent to 1, so x is congruent to a. Modulo n, the second term vanishes and um is congruent to 1, so x is congruent to b. If either modulus is 1, its condition is automatic.

For non-coprime moduli, compatibility matters: x even and x odd modulo 2 cannot both hold. Do not apply the coprime conclusion unconditionally.

## Chapter summary

Congruence records equal remainders, not ordinary equality. Reduce during arithmetic, use inverses only when gcd permits them, and preserve the modulus when interpreting solution classes. A reversible encoding is not automatically secure.

## Independent exercises

### A. Fluency

- **11.01:** Find the standard residue of −3 modulo 7.
- **11.02:** Find \(29+45\pmod8\).
- **11.03:** Find \(17\cdot23\pmod5\).
- **11.04:** Find \(2^5\pmod7\).
- **11.05:** Find the inverse of 2 modulo 9.
- **11.06:** Solve \(2x\equiv7\pmod9\).

### B. Understanding

- **11.07:** Why does \(17\equiv5\pmod{12}\) not claim ordinary equality?
- **11.08:** Explain why gcd 1 guarantees a modular inverse.
- **11.09:** Does an invertible encoding automatically provide security?

### C. Error analysis

- **11.10:** A learner cancels 2 from \(2x\equiv2\pmod6\) and gives only x ≡ 1 modulo 6. Complete the solution.
- **11.11:** A learner claims 4 has an inverse modulo 10. Explain the obstruction.

### D. Applications

- **11.12:** A cyclic array has length 8. Advancing 5 positions from index 6 gives which index?
- **11.13:** Using \(c\equiv5p+3\pmod{26}\), encode p = 4.
- **11.14:** Decode c = 12 using the inverse affine formula.

### E. Transfer and review

- **11.15:** Find \(3^{13}\pmod7\) by repeated squaring.
- **11.16:** Solve \(3x\equiv1\pmod{10}\).
- **11.17:** Solve x ≡ 1 modulo 2 and x ≡ 2 modulo 3, giving a class modulo 6.
- **11.18:** Are x ≡ 0 modulo 4 and x ≡ 1 modulo 2 compatible?
- **11.19:** Prove that congruence modulo m is transitive.

### F. Optional challenge

- **11.20:** For positive coprime m,n, prove that two simultaneous solutions to the same residue conditions modulo m and n differ by a multiple of mn. Use the coprime cancellation lemma from Chapter 10.



---

# 12. Graphs, Paths, and Connectivity

**Starting point:** Sets, relations, counting, and proof by cases.

**Destination:** Model networks precisely, distinguish paths from trails, use degree counting, and recognise Euler-route conditions.

## Readiness check

- **12.R1:** Evaluate \(\binom52\).
- **12.R2:** What is an unordered pair of distinct elements?
- **12.R3:** If every edge has two endpoints, how many endpoint incidences do 7 edges contribute?

Review sets and counting if needed.

## 12.1 A graph records connections

A **graph** \(G=(V,E)\) has a set V of **vertices** and a set E of **edges**. In a simple undirected graph, each edge is an unordered pair of distinct vertices, with no duplicate edges.

Unless stated otherwise, this book's graphs are finite, simple, and undirected. A **loop** joins a vertex to itself; **parallel edges** repeat a connection. Those belong to other graph models.

A **directed graph** has ordered edges or arrows. “A sends data to B” need not imply the reverse.

The drawing is not the graph itself. Edge lengths and crossing lines mean nothing unless specified. A crossing creates a vertex only when it is designated as one.

### Worked example: a four-vertex graph

Let \(V=\{A,B,C,D\}\) and edges AB, BC, CD, DA, AC. This is a square boundary with one diagonal.

:::figure graph-degrees
Every edge contributes to the degree of both endpoints. Vertices A and C have degree 3; B and D have degree 2.
:::

Vertices joined by an edge are **adjacent**. The **degree** of a vertex is its number of incident edges. An **isolated** vertex has degree zero.

## 12.2 The handshaking lemma

Every edge contributes 2 to the total degree, so:

\[
\sum_{v\in V}\deg(v)=2\lvert E\rvert.
\]

In the example, \(3+2+3+2=10=2(5)\).

Consequently the number of odd-degree vertices is even. Even-degree contributions have even sum; an odd number of odd contributions would make the total odd, contradicting the formula.

This is a **double-counting proof**: count the same endpoint incidences by vertices and by edges.

### Guided practice

- **12.G1:** A graph has degrees 3,3,2,2,2. How many edges? Could a graph have degrees 3,3,3,2? Explain.

## 12.3 Walk, trail, path, and cycle

A **walk** is a sequence of vertices with an edge between successive entries.

- A **trail** repeats no edge.
- A **path** repeats no vertex.
- A **cycle** is a closed route of at least three edges with no repeated vertices except the matching start/end.

A walk can repeat both vertices and edges. A trail may revisit vertices. These distinctions matter in route problems.

In the worked graph, A–B–C–D–A–C is a trail using every edge once, but is not a path because A and C repeat.

A graph is **connected** if every pair of vertices has a path between them. Its **connected components** are maximal connected vertex groups.

The distance between connected vertices in an unweighted graph is the smallest number of edges in a path, not the geometric length in the drawing.

### Worked example: shortest connection

From B to D in the example, B–A–D and B–C–D each use two edges. There is no direct BD edge, so the distance is 2.

## 12.4 Euler routes use every edge

An **Euler trail** uses every edge exactly once. An **Euler circuit** is an Euler trail returning to its starting vertex.

For a finite undirected graph with at least one edge, all vertices of positive degree must lie in one component for either route to exist.

Under that connectivity condition:

- An Euler circuit exists exactly when every degree is even.
- An open Euler trail exists exactly when exactly two degrees are odd; its endpoints are those vertices.

Why the parity condition? Every intermediate visit pairs an arrival edge with a departure edge. A closed route pairs every used incident edge. An open route leaves one unpaired edge at each of its two ends.

### Why the condition is also sufficient

When all degrees are even, follow unused edges until you cannot continue. You cannot get stuck away from the start: arriving would leave an unused departure whenever the number of used incident edges is odd. Thus you obtain a closed trail.

If edges remain, connectivity gives a vertex on the existing trail from which an unused-edge excursion can begin. Follow another closed trail and splice it into the first. Repeating exhausts the finite edge set.

With two odd vertices, temporarily add an edge between them, allowing a parallel edge if needed. The resulting even-degree multigraph has a circuit by the same argument. Remove the extra edge to obtain the desired open trail.

This is a constructive proof, not merely a degree test observed on examples.

### Guided practice

- **12.G2:** For the square-plus-diagonal graph, identify valid Euler-trail endpoints and give a full trail.

## 12.5 Hamilton routes ask a different question

A **Hamilton path** visits every vertex exactly once. A **Hamilton cycle** visits every vertex once and returns to the start.

Euler questions concern edges; Hamilton questions concern vertices. Their criteria are not interchangeable.

The square-plus-diagonal graph has a Hamilton cycle A–B–C–D–A, although that cycle ignores the diagonal. Its Euler trail must use the diagonal too.

There is no equally simple general degree-parity criterion for Hamilton cycles. Do not turn an Euler theorem into a claim about all route problems.

## 12.6 Representations and model choices

An **adjacency list** stores each vertex's neighbours. An **adjacency matrix** has a 1 at row u, column v when an edge joins them, otherwise 0.

For a simple undirected graph, the matrix is symmetric and its diagonal is zero. A directed graph need not have either property.

A complete graph \(K_n\) joins every pair, with \(\binom n2=n(n-1)/2\) edges.

Computing applications include networks, dependency structures, social links, and state transitions. Choose directed versus undirected edges, weights, and permitted repeated edges according to the actual problem.

## Chapter summary

Specify the graph model. Degrees support double counting; paths explain connectivity; Euler and Hamilton routes solve different problems. A representation records the structure but does not supply unstated distance or direction assumptions.

## Independent exercises

### A. Fluency

- **12.01:** How many edges has \(K_5\)?
- **12.02:** Degrees are 2,2,2,2. How many edges?
- **12.03:** In edges AB, BC, CA, CD, find degree of C.
- **12.04:** In that graph, find distance from A to D.
- **12.05:** Is A–B–C–A a path under our definition? Is it a cycle?
- **12.06:** Can a graph have exactly three odd-degree vertices?

### B. Understanding

- **12.07:** Why does total degree equal twice the edge count?
- **12.08:** Distinguish an Euler trail and a Hamilton path.
- **12.09:** Why does an edge crossing in a drawing not automatically create a vertex?

### C. Error analysis

- **12.10:** A learner says even degrees alone guarantee an Euler circuit, ignoring disconnected edge-containing components. Give a counterexample.
- **12.11:** A learner calls A–B–C–A a path because no edge repeats. Which concept fits that reasoning?

### D. Applications

- **12.12:** A mutual-acquaintance network has 8 people, each knowing 3 others. How many acquaintance pairs?
- **12.13:** A one-way link A→B is modelled as undirected. What false capability could this introduce?
- **12.14:** A connected graph has exactly two odd vertices U,V. Where must an open Euler trail start and end?

### E. Transfer and review

- **12.15:** Give an Euler circuit in a triangle A–B–C–A.
- **12.16:** Does the path graph A–B–C–D have an Euler trail? Give one.
- **12.17:** How many connected components has edge set {AB, CD} on vertices {A,B,C,D,E}?
- **12.18:** State two matrix properties of a simple undirected graph.
- **12.19:** Prove the number of odd-degree vertices is even.

### F. Optional challenge

- **12.20:** Prove that in every simple graph with n ≥ 2 vertices, two vertices have equal degree. Explain why degrees 0 and n − 1 cannot both occur.



---

# 13. Trees, Hierarchies, and Spanning Connections

**Starting point:** Graphs, paths, cycles, counting, and induction.

**Destination:** Prove basic tree properties, read rooted and binary trees, and distinguish hierarchy, spanning connectivity, and minimum cost.

## Readiness check

- **13.R1:** What makes an undirected graph connected?
- **13.R2:** What is a cycle?
- **13.R3:** How many edges has a path on four vertices?

Review Chapter 12 as needed.

## 13.1 A tree has no redundant route

A **tree** is a nonempty connected simple undirected graph with no cycle. A **forest** is an acyclic graph that may have multiple components.

In a tree, every two vertices have exactly one path between them:

- Connectivity gives at least one.
- If there were two distinct simple paths, follow their first divergence until they rejoin; those sections would form a cycle.

Conversely, a graph with exactly one path between every two vertices is connected and cannot contain a cycle, because a cycle would supply two routes.

This uniqueness is why trees model branching rather than general networks with alternative routes.

:::figure rooted-tree
The seven-vertex tree has six edges. Choosing R as the root creates parent–child roles without changing its undirected connections.
:::

## 13.2 Leaves support induction

A **leaf** in a tree with at least two vertices has degree 1.

Every such finite tree has a leaf. Take a longest path. An endpoint cannot have another neighbour outside the path, or it could be extended. It cannot have another neighbour on the path, or there would be a cycle. Thus the endpoint has degree 1.

The same argument applies to both endpoints, so there are at least two leaves.

### Worked example: a tree with n vertices has n − 1 edges

Base n = 1: there are zero edges.

For a larger tree, remove a leaf and its one edge. The remaining graph is connected—paths between remaining vertices never need a leaf as an internal point—and acyclic. It is a tree on n − 1 vertices.

By induction it has n − 2 edges. Restore the removed edge to obtain n − 1.

The single-vertex tree is a useful boundary case. In rooted terminology its root has no children and is a leaf, though its undirected degree is 0.

### Guided practice

- **13.G1:** A tree has 12 vertices. How many edges? If it has 7 leaves, how many vertices are not leaves?

## 13.3 Spanning trees retain connectivity

A **spanning tree** of a connected graph includes every vertex and some of its edges, forming a tree.

To obtain one, remove an edge from any cycle. The alternate route around the cycle preserves connectivity. Repeating stops because the graph has finitely many edges, leaving a connected acyclic graph.

An edge whose removal disconnects a graph is a **bridge**. Every tree edge is a bridge, because there is no alternate path.

For a connected simple graph on n vertices, n − 1 edges are therefore the minimum needed for connectivity. A graph with n − 1 edges is not necessarily a tree if connectivity is not given: a triangle and an isolated vertex have 4 vertices, 3 edges, and are disconnected.

### Worked example: a square with one diagonal

The graph has 4 vertices and 5 edges. A spanning tree keeps 3 appropriate edges, such as AB, BC, CD. Keeping the triangle AB, BC, AC would leave D disconnected and would not be a spanning tree.

## 13.4 Roots create hierarchy

Choose one vertex as a **root**. Each other vertex's **parent** is its neighbour on the unique path towards the root. Its other farther neighbours are its **children**.

An **ancestor** lies on the route to the root. **Depth** is the number of edges from the root. The tree's **height** is the greatest depth.

The root has depth 0. A root-to-leaf path of three edges has depth 3 at that leaf, not 4.

A **binary tree** is a rooted tree in which each vertex has at most two children. A **full binary tree** has exactly two children at every internal, non-leaf vertex.

These are not the same as “every undirected degree is at most 2”: a non-root internal binary-tree vertex may have two children plus a parent, giving degree 3.

### Guided practice

- **13.G2:** In the diagram's tree, R has children A,B; A has C,D; B has E,F. Find height, leaf count, internal count, and degree of A.

## 13.5 Count a full binary tree two ways

Let I be the number of internal vertices and L the leaves. Each internal vertex has two child edges, so total edges = 2I.

The tree has I + L vertices, so it also has I + L − 1 edges. Equate:

\[
2I=I+L-1,\qquad L=I+1.
\]

Thus a full binary tree has \(2I+1\) vertices. “Full” does not imply equal leaf depths or minimum height.

At depth d, an arbitrary binary tree has at most \(2^d\) vertices, so height h gives at most:

\[
1+2+\cdots+2^h=2^{h+1}-1.
\]

Equality requires every level through h to be filled. A long one-child chain can instead have height n − 1.

:::figure binary-levels
The levels of a filled binary tree hold 1, 2, and 4 vertices. Height counts edges from the root, so this tree has height 2.
:::

## 13.6 Weighted connections need an extra objective

A **weighted graph** gives each edge a cost. A **minimum spanning tree** is a spanning tree of least total edge weight.

Any spanning tree has n − 1 edges, but different choices can have different costs.

For a triangle with edge costs AB = 1, BC = 2, AC = 5, keeping AB and BC costs 3, while AB and AC costs 6. Both are spanning trees; only the cheaper is minimum.

A local “pick the cheapest-looking edge” idea needs a proof before becoming a correct general algorithm. Chapter 16 develops the habit of separating a promising procedure from its justification.

## 13.7 Where trees help—and where they do not

Trees represent directory hierarchies, syntax, recursive calls, decisions, and minimal connectivity.

A system with shared subexpressions or multiple parents may need a directed acyclic graph rather than a tree. A network needing redundant routes is deliberately not a tree.

The model's structure should follow the relationships, not the fact that a tree diagram is visually convenient.

## Chapter summary

A tree is connected and acyclic, with unique paths and n − 1 edges. Rooting creates hierarchy; binary conditions constrain children, not all degrees. Spanning connectivity and minimum cost are separate requirements.

## Independent exercises

### A. Fluency

- **13.01:** A tree has 9 vertices. Find its edge count.
- **13.02:** A tree has 14 edges. Find its vertex count.
- **13.03:** A root-to-vertex path contains 4 edges. Find its depth.
- **13.04:** A full binary tree has 6 internal vertices. Find leaves and total vertices.
- **13.05:** Find the maximum vertices of a binary tree of height 3.
- **13.06:** Find the height of a one-child chain with 5 vertices rooted at an endpoint.

### B. Understanding

- **13.07:** Why does a tree have only one path between two vertices?
- **13.08:** Why is every edge of a tree a bridge?
- **13.09:** Why does removing a cycle edge preserve connectivity?

### C. Error analysis

- **13.10:** A learner concludes “n − 1 edges means tree” without connectivity. Give a counterexample.
- **13.11:** A learner says every binary-tree vertex has undirected degree at most 2. Correct it.

### D. Applications

- **13.12:** Connect 20 sites with a tree-shaped network. How many links?
- **13.13:** A decision tree is full binary with 8 leaves. Find internal vertices.
- **13.14:** In a triangle with weights 2,3,10, find a minimum spanning-tree cost.

### E. Transfer and review

- **13.15:** Does a single isolated vertex count as a tree?
- **13.16:** In the tree R–A, R–B, A–C, identify C's parent and depth.
- **13.17:** Prove a forest with n vertices and c components has n − c edges.
- **13.18:** What is the maximum number of vertices at depth 5 in a binary tree?
- **13.19:** Can a full binary tree have 10 total vertices? Explain.

### F. Optional challenge

- **13.20:** Prove that adding one edge between two previously nonadjacent vertices of a tree creates exactly one cycle.



---

# 14. Recursive Definitions and Recurrences

**Starting point:** Functions, sequences, induction, and trees.

**Destination:** Define recursive objects unambiguously, calculate recurrence terms, and connect recursive work with induction and call trees.

## Readiness check

- **14.R1:** Evaluate \(4!\).
- **14.R2:** Find the 5th term of a sequence starting at 2 and adding 3 each time.
- **14.R3:** How many children may a binary-tree vertex have?

Review counting or Chapter 13 if needed.

## 14.1 A recursive rule needs a starting point

A **recursive definition** describes an object using smaller or earlier objects, with base cases to start the process.

Factorial is:

\[
0!=1,\qquad n!=n(n-1)!\quad(n\ge1).
\]

To compute 4!, reduce to \(4\cdot3!\), then \(4\cdot3\cdot2!\), until reaching 0!. The argument decreases through nonnegative integers, so the process stops.

A rule such as “f(n) = f(n) + 1” is not a useful recursive definition of a number: it supplies neither a consistent equation nor a decreasing dependency.

Two obligations are distinct:

- **Definition:** does the rule determine a unique object?
- **Procedure:** will the proposed evaluation method reach a base case?

## 14.2 Recurrences describe sequences

A **recurrence relation** links sequence terms. Initial values select a particular sequence.

### Worked example: \(a_0=2,\ a_{n+1}=a_n+3\)

Terms are 2,5,8,11,…. The explicit formula is \(a_n=2+3n\).

Verify by induction: it holds at zero; substituting the hypothesis into the recurrence gives \(a_{k+1}=2+3k+3=2+3(k+1)\).

The indexing differs from a sequence whose first term is named \(a_1\). Always identify the starting index.

### Worked example: doubling

For \(b_0=3,\ b_{n+1}=2b_n\), the formula is \(b_n=3\cdot2^n\).

### Guided practice

- **14.G1:** Given \(a_0=5,\ a_{n+1}=a_n+4\), list \(a_1,a_2,a_3\), conjecture a formula, and verify it by induction.

## 14.3 A nonhomogeneous first-order recurrence

### Worked example: \(a_0=0,\ a_{n+1}=2a_n+1\)

The terms 0,1,3,7,15 suggest \(a_n=2^n-1\).

Let \(b_n=a_n+1\). Then:

\[
b_{n+1}=a_{n+1}+1=2a_n+2=2b_n.
\]

With \(b_0=1\), we get \(b_n=2^n\), hence \(a_n=2^n-1\).

This change of variable removes the constant term. A derivation suggests the answer; induction provides a straightforward independent verification.

## 14.4 Fibonacci numbers need two bases

Define:

\[
F_0=0,\quad F_1=1,\quad
F_n=F_{n-1}+F_{n-2}\quad(n\ge2).
\]

The first terms are 0,1,1,2,3,5,8,13.

Two previous terms are needed, so two initial values are needed. “Each term is the sum of the previous two” without initial values describes many sequences.

Naively evaluating F(5) recursively asks for F(4) and F(3); evaluating F(4) asks for F(3) again. The mathematical sequence has no ambiguity, but the computational method repeats work.

:::figure fibonacci-dependencies
Several recursive routes request the same earlier Fibonacci value. Reusing each computed value avoids duplicated evaluation.
:::

**Memoisation** stores previously computed answers. An iterative alternative keeps just the latest two values. Correctness comes from the recurrence; efficiency also depends on how it is evaluated.

We do not need a closed formula to calculate, prove properties of, or implement this sequence.

## 14.5 Structural recursion and induction

Recursive objects need not be numbers. Define a binary expression tree:

- A leaf holding a number is an expression tree.
- A node holding an operation with two expression-tree children is an expression tree.

Evaluation recursively evaluates the children and combines their values.

To prove a property of every such finite tree, **structural induction** follows the construction:

1. Prove it for a leaf.
2. Assuming it for the children, prove it for the parent node.

For example, counting every node by “1 plus the child counts” is correct because the root and child subtrees are disjoint and exhaust the tree.

The procedure terminates on finite trees because each recursive call moves to a smaller subtree.

## 14.6 Recurrences can count algorithmic work

Let T(n) be an operation count in a specified model, not elapsed seconds.

### Worked example: one-step reduction

If \(T(0)=0,\ T(n)=T(n-1)+3\), then T(n) = 3n. Expanding repeatedly gives three new operations for each decrease.

### Worked example: divide into two halves

For n a positive power of 2, suppose:

\[
T(1)=1,\qquad T(n)=2T(n/2)+n\quad(n\ge2).
\]

At level 0, the nonrecursive work is n. At level 1, two subproblems of size n/2 also contribute n. This continues until size 1.

There are \(\log_2 n\) internal levels and n leaves of cost 1, so:

\[
T(n)=n\log_2n+n.
\]

:::figure recurrence-levels
Each level contributes 8 operations in the n = 8 example. Three internal levels and one leaf level give total 32.
:::

The stated recurrence applies to powers of 2. For other inputs, specify rounding and base cases before claiming an exact formula.

### Guided practice

- **14.G2:** Compute T(2), T(4), and T(8) from this recurrence, then compare with \(n\log_2n+n\).

## 14.7 Recursion is not automatically efficient—or unsafe

Recursion can expose an object's structure clearly. But naive repeated evaluation can be costly, and deep recursion can exceed a language's call-stack limit.

An iterative implementation may compute the same mathematical recurrence. A recursive implementation may be efficient with caching or balanced subproblems.

Assess correctness, termination, and resource use separately. “Recursive” alone answers none of those three questions.

## Chapter summary

State all base values and index domains. Derive or conjecture explicit formulas, then verify them. Follow recursive structure for proofs, and distinguish a recurrence's mathematical meaning from a particular implementation's repeated work.

## Independent exercises

### A. Fluency

- **14.01:** Use the factorial recurrence to calculate 5!.
- **14.02:** For \(a_0=1,\ a_{n+1}=a_n+2\), find \(a_3\).
- **14.03:** For \(b_0=2,\ b_{n+1}=3b_n\), find \(b_3\).
- **14.04:** Find \(F_6\) with \(F_0=0,F_1=1\).
- **14.05:** For \(T(0)=0,T(n)=T(n-1)+2\), find T(4).
- **14.06:** For \(a_0=0,a_{n+1}=2a_n+1\), find \(a_4\).

### B. Understanding

- **14.07:** Why does a recurrence need enough initial values?
- **14.08:** Distinguish a sequence from an algorithm evaluating it.
- **14.09:** Why does recursion on a finite proper subtree terminate?

### C. Error analysis

- **14.10:** A learner defines factorial only by \(n!=n(n-1)!\), with no base. What is missing?
- **14.11:** A learner claims the exact formula for \(2T(n/2)+n\) automatically covers every positive integer n. What must be specified?

### D. Applications

- **14.12:** A process begins with 10 units and adds 5 per step. Write a recurrence indexed from zero and an explicit formula.
- **14.13:** A branching process begins with one object and doubles each generation. Write the generation-n count.
- **14.14:** Name the technique that avoids recalculating the same Fibonacci input by storing earlier results.

### E. Transfer and review

- **14.15:** Prove \(a_n=1+2n\) for the recurrence in 14.02.
- **14.16:** Verify \(a_n=2^n-1\) satisfies \(a_0=0,a_{n+1}=2a_n+1\).
- **14.17:** For the divide-and-conquer recurrence, find T(16).
- **14.18:** An expression-tree leaf count obeys L(leaf) = 1 and L(node) = sum of child leaf counts. Explain why this correctly counts leaves.
- **14.19:** Does a closed formula always have to be known before a recurrence can be useful?

### F. Optional challenge

- **14.20:** Define \(S(0)=0,\ S(n)=S(n-1)+n\) for n ≥ 1. Derive and prove an explicit formula using an earlier theorem or induction.



---

# 15. Algorithms, Growth, and Efficiency

**Starting point:** Functions, logarithms, counting, and recurrences.

**Destination:** Specify input size and an operation model, compare growth rates, and interpret asymptotic bounds without confusing them with stopwatch predictions.

## Readiness check

- **15.R1:** Evaluate \(1+2+\cdots+5\).
- **15.R2:** Solve \(2^k=32\).
- **15.R3:** How many ordered pairs does a set of n elements have, allowing repeated entries?

Review counting, logarithms, or Chapter 14 if needed.

## 15.1 An algorithm is a precise procedure

An **algorithm** gives unambiguous steps for solving a specified class of problems. To evaluate one, ask:

- What inputs are allowed?
- What result must it return?
- Why does it stop and give that result?
- How much work and memory does it need?

This chapter concentrates on resources. Chapter 16 addresses correctness.

The **input size** must be defined. For a list it is often the number n of entries. For an integer it may be its number of binary digits, not its numerical value.

We also need a **cost model**. Counting list comparisons as constant-cost operations is useful when entries are fixed-size numbers. Comparing arbitrarily long strings or multiplying huge integers may require a different model.

## 15.2 Count operations before classifying growth

### Worked example: linear search

To find a target in a list, inspect entries from the beginning until a match appears or the list ends.

For n entries:

- First-entry match: one equality comparison.
- Last-entry match or absent target: n comparisons.
- Empty list: zero comparisons.

The worst-case count is n. An average-case statement needs a probability model for target location and absence. “About half” is not justified without assumptions.

### Worked example: all unordered pairs

To compare every pair of distinct entries once:

```text
for i = 0, ..., n-1:
    for j = i+1, ..., n-1:
        compare entries i and j
```

Here indices start at zero. The comparison count is

\[
(n-1)+(n-2)+\cdots+1=\frac{n(n-1)}2.
\]

The inner loop does not always run n times. Nested loops are not automatically quadratic: their ranges and dependencies determine the count.

### Guided practice

- **15.G1:** One loop runs n times and a second, separate loop runs n times. How many unit-cost actions occur? How would nesting those full loops change the count?

## 15.3 Big O is an eventual upper bound

For nonnegative functions, \(f(n)\in O(g(n))\) means there exist constants C > 0 and \(n_0\) such that

\[
f(n)\le Cg(n)\qquad\text{for every integer }n\ge n_0.
\]

We often write \(f(n)=O(g(n))\), but this is conventional bound notation, not ordinary equality between two numbers.

### Worked example: \(3n+7\in O(n)\)

For n ≥ 1, \(3n+7\le10n\). Choose C = 10 and \(n_0=1\).

Likewise \(n(n-1)/2\in O(n^2)\). Constants and lower-order terms do not change the eventual growth class.

An upper bound need not be tight: n is also O(n²). Therefore “the algorithm is O(n²)” alone does not establish that it genuinely requires quadratic work.

**Big Omega**, \(\Omega(g(n))\), gives an eventual constant-multiple lower bound. **Big Theta**, \(\Theta(g(n))\), gives both upper and lower bounds.

For n ≥ 2,

\[
\frac{n^2}{4}\le\frac{n(n-1)}2\le\frac{n^2}{2},
\]

so the pair-comparison count is \(\Theta(n^2)\).

## 15.4 Halving produces logarithms

**Binary search** requires a sorted list and an order compatible with its comparisons. Inspect the middle entry; if it is not the target, discard the half that cannot contain the target.

After k halvings, a surviving interval has size at most approximately \(n/2^k\). Reaching constant size requires k proportional to \(\log_2 n\). A standard implementation therefore uses O(log n) iterations for n ≥ 2, or O(log(n + 1)) when including tiny inputs.

:::figure search-halving
Each comparison discards a large part of the candidate interval. For an eight-entry list, repeated halving leaves intervals of size at most 4, 2, and 1.
:::

This explains the growth, not an exact comparison count for every implementation. Rounding, equality tests, and boundary handling affect constants.

Sortedness matters. Binary search on an unsorted list can discard the target. If sorting is needed for one search, its cost must be included; if many searches reuse an already sorted structure, the tradeoff changes.

### Guided practice

- **15.G2:** How many exact halvings reduce 1,024 candidates to one? How many sequential inspections might an absent-target linear search need?

## 15.5 Growth families and practical scale

Common bounds include constant, logarithmic, linear, \(n\log n\), quadratic, and exponential growth.

| n | n | n² | \(2^n\) |
|---|---|---|---|
| 5 | 5 | 25 | 32 |
| 10 | 10 | 100 | 1,024 |
| 20 | 20 | 400 | 1,048,576 |

:::figure growth-counts
Doubling n doubles a linear count and quadruples a quadratic count. An exponential count can grow much faster still.
:::

Exponential exhaustive search may still be reasonable for small n. A better growth class may still lose at small sizes because of constants, memory access, or implementation overhead.

Logarithm bases greater than 1 differ by constant factors, so their asymptotic classes agree. This does not permit replacing \(\log n\) with n or ignoring an exponential base.

## 15.6 Space and representation matter

An algorithm may use O(n) extra memory to store results or O(1) extra memory for a fixed number of machine-word variables. These claims must state what is being counted.

Memoised Fibonacci evaluation uses O(n) recurrence additions, but its numbers grow in bit length. Calling the full arbitrary-precision computation “linear time” without naming the unit-cost arithmetic model hides that cost.

Similarly, trial division through \(\sqrt N\) is not polynomial in the bit length of N merely because its bound looks like a square root. A b-bit number can be nearly \(2^b\).

Asymptotic analysis helps compare scalable behaviour. Measurements help assess a concrete implementation. Neither replaces the other.

## Chapter summary

Define input size, counted operation, and case. Derive counts from actual loop ranges. Big O gives upper bounds; Theta identifies tight growth. Correctness prerequisites, data representation, and setup work remain part of a responsible comparison.

## Independent exercises

### A. Fluency

- **15.01:** Count actions in a loop executing n times.
- **15.02:** Count actions in two nested loops each executing n times.
- **15.03:** Count unordered distinct pairs for n = 8.
- **15.04:** How many halvings take 64 to 1?
- **15.05:** Give a tight growth class for \(7n+2\).
- **15.06:** Give a tight growth class for \(n^2+3n\).

### B. Understanding

- **15.07:** Why must an average search cost specify a probability model?
- **15.08:** Why can a linear function also have a quadratic upper bound?
- **15.09:** Why does binary search need sorted input?

### C. Error analysis

- **15.10:** A learner calls two consecutive n-step loops quadratic. Correct the count.
- **15.11:** A learner concludes an O(n) implementation is always faster than an O(n²) implementation. Explain the missing qualifications.

### D. Applications

- **15.12:** A linear search examines an absent target in 500 entries. How many entry-equality tests?
- **15.13:** Compare all unordered pairs of 100 records. How many pairs?
- **15.14:** How many exact halvings reduce 4,096 candidates to one?

### E. Transfer and review

- **15.15:** Prove \(5n+9\in O(n)\) with explicit constants.
- **15.16:** Prove \(n^2+n\in\Theta(n^2)\) for n ≥ 1.
- **15.17:** A loop executes i actions at stage i, for i = 1,…,n. Find its total.
- **15.18:** What setup cost might be hidden when comparing binary search with linear search on an initially unsorted list?
- **15.19:** Why can counting huge-integer additions differ from counting bit operations?

### F. Optional challenge

- **15.20:** Prove \(n^2\notin O(n)\) directly from the definition.



---

# 16. Algorithm Correctness and Mathematical Problem-Solving

**Starting point:** Implication, induction, invariants, graphs, and algorithm costs.

**Destination:** State preconditions and postconditions, prove a loop's partial correctness and termination separately, and assemble mathematical tools into reliable solutions.

## Readiness check

- **16.R1:** Distinguish an invariant from a decreasing measure.
- **16.R2:** What makes a universal implication false?
- **16.R3:** Evaluate the sum of an empty collection of numbers using the additive identity.

Review Chapters 2 and 7 if needed.

## 16.1 A program needs a specification

A **precondition** states what must hold before execution. A **postcondition** states what must hold when it finishes.

**Partial correctness** means: if the precondition holds and execution terminates, the postcondition holds.

**Total correctness** adds termination for every allowed input.

An infinite loop can satisfy a partial-correctness implication without producing an answer. A terminating program can consistently produce the wrong answer. Both obligations matter.

These proofs concern the stated model. Mathematical integers do not overflow, but fixed-width machine integers can. A proof for exact arithmetic does not silently establish the behaviour of an overflowing implementation.

## 16.2 A complete loop proof: list summation

**Precondition:** A is a finite list of n numbers; additions use exact arithmetic.

**Postcondition:** return the sum of all entries, with empty sum zero.

```text
s = 0
i = 0
while i < n:
    s = s + A[i]
    i = i + 1
return s
```

The list is indexed 0 through n − 1. Assignment replaces the old value; it is not an algebraic equality asserting a number equals itself plus one.

Use this **loop invariant**, evaluated just before the condition is tested:

\[
0\le i\le n,\qquad
s=\sum_{j=0}^{i-1} A[j].
\]

It says s is the sum of the already processed prefix. When i = 0, that prefix is empty.

:::figure prefix-invariant
The shaded prefix has already been accumulated in s. The next iteration adds A[i] and extends that prefix by one entry.
:::

### Initialisation

At i = 0, s = 0 is the empty sum, and \(0\le0\le n\). The invariant holds.

### Maintenance

Assume the invariant and i < n. Then A[i] is a valid entry. Adding it makes s the sum through position i. Incrementing i makes that precisely the new processed prefix. The bound i ≤ n is preserved.

### Exit

When the condition is false, i ≥ n. Combined with i ≤ n, this gives i = n. The invariant then says s is the sum of all entries, establishing the postcondition.

### Termination

The measure n − i is a nonnegative integer, and decreases by one each iteration. Therefore the loop stops.

The proof also covers n = 0: no iteration occurs and zero is returned.

### Guided practice

- **16.G1:** Trace the algorithm on [3, −1, 4]. Record (i,s) before each condition test and check the invariant.

## 16.3 Finding a maximum: change the precondition

An empty list has no largest entry, so require n ≥ 1.

```text
best = A[0]
i = 1
while i < n:
    if A[i] > best:
        best = A[i]
    i = i + 1
return best
```

Assume a total order on entries, excluding problematic values such as unordered NaNs unless handled explicitly.

Invariant: \(1\le i\le n\), and best is the largest entry among positions 0 through i − 1.

Initially the one-entry prefix has maximum A[0]. In each iteration, comparing the next entry either keeps the old maximum or replaces it with the larger new entry. On exit i = n, the entire list is covered. The measure n − i proves termination.

Initialising best to zero would fail on an all-negative list. The initial value must represent an actual processed prefix, not a convenient guess.

### Guided practice

- **16.G2:** Trace this maximum algorithm on [−8, −3, −10]. Explain why initialising best to zero would give a wrong result.

## 16.4 Euclid as an invariant-based algorithm

For nonnegative integers a,b not both zero:

```text
x = a
y = b
while y != 0:
    r = x mod y
    x = y
    y = r
return x
```

The remainder operation is used only with y > 0. The assignments use the saved remainder r.

Invariant: x,y are nonnegative, not both zero, and

\[
\gcd(x,y)=\gcd(a,b).
\]

Chapter 10 proved the preservation step \(\gcd(x,y)=\gcd(y,r)\). At exit y = 0, the invariant implies x > 0 and \(\gcd(x,0)=x\), so the returned value is the requested gcd.

While the loop runs, the next y is a nonnegative remainder strictly smaller than its previous positive value. This proves termination.

An invariant alone would not establish that the loop ever exits; the decreasing remainder does.

## 16.5 Graph exploration: a frontier of unfinished work

To discover vertices reachable from a starting vertex:

1. Mark the start discovered and place it in a work collection.
2. While that collection is nonempty, remove a vertex.
3. For each undiscovered neighbour, mark it immediately and add it.

An unweighted graph explored using a first-in, first-out **queue** gives breadth-first search. A queue removes the oldest pending entry. A stack instead removes the newest.

:::figure graph-frontier
From S, the first layer is A and B, then C and D. A queue explores in nondecreasing distance layers.
:::

Why does the discovery procedure terminate on a finite graph? Marking on insertion adds each vertex at most once, so only finitely many removals and neighbour scans occur.

Why are discovered vertices reachable? Initially the start is reachable; each new discovery has an edge from a reachable vertex.

Why is every reachable vertex eventually discovered? If a reachable vertex were missed, take a path to it and the first undiscovered vertex on that path. Its predecessor was discovered and eventually processed, which would discover it—a contradiction.

The shortest-distance property of breadth-first search needs the queue's layer order. Reachability alone does not prove that an arbitrary exploration returns shortest paths.

## 16.6 Testing supports—but does not replace—the argument

Useful tests include:

- Empty and one-element inputs, when allowed.
- Boundary values and negative numbers.
- Repeated values and ties.
- Inputs satisfying the precondition and deliberately violating it.
- Cases targeting a suspected broken invariant.

Testing a finite sample does not prove an infinite-domain claim. Exhaustive testing can establish a finite specification if all allowed cases are covered and the checking machinery is trustworthy.

Proofs can have mistaken models or gaps; programs can implement a different algorithm from the one proved. Combining proofs, tests, and code review is stronger than treating any one method as infallible.

## 16.7 A reusable problem-solving workflow

1. **Define:** specify the objects, domains, and requested conclusion.
2. **Explore:** calculate small examples and boundary cases.
3. **Conjecture:** state a claim precise enough to refute.
4. **Choose structure:** use cases, induction, a bijection, a graph, or an invariant.
5. **Justify:** establish every needed direction and condition.
6. **Check:** challenge the reasoning and compare against tests.
7. **Communicate:** explain why the result answers the original question.

Exploration and proof are collaborators. Exploration discovers patterns; proof establishes their reach and limits.

## Chapter summary

A specification defines success. Invariants connect intermediate states to that goal; exit conditions yield postconditions; decreasing measures establish termination. Match the proof's arithmetic and data assumptions to the implementation.

## Independent exercises

### A. Fluency

- **16.01:** What value does the sum algorithm return on []?
- **16.02:** What value does it return on [2,5,−3]?
- **16.03:** In a prefix sum loop with n = 8 and i = 3, what is the decreasing measure n − i?
- **16.04:** What maximum is returned for [−5,−2,−9]?
- **16.05:** What precondition is needed by the stated maximum algorithm concerning list length?
- **16.06:** At summation-loop exit, which equality follows from i ≤ n and not i < n?

### B. Understanding

- **16.07:** Distinguish partial and total correctness.
- **16.08:** What are initialisation, maintenance, and exit reasoning used to establish?
- **16.09:** Why must machine overflow be considered separately from an exact-integer proof?

### C. Error analysis

- **16.10:** A maximum algorithm starts best = 0. Give an allowed nonempty list making it wrong.
- **16.11:** A faulty summation loop starts i = 0, s = 0, but its body does nothing. The prefix invariant stays true. Which correctness obligation fails on a nonempty input?

### D. Applications

- **16.12:** State a prefix invariant for counting positive entries in a list.
- **16.13:** For Euclid starting at (48,18), list its successive (x,y) states through termination.
- **16.14:** Why should graph discovery mark a vertex when adding it, rather than allowing unlimited repeated additions?

### E. Transfer and review

- **16.15:** A loop starts i = 0 and increments i by 1 while i < n. Give a termination measure and explain why it works.
- **16.16:** Does a correct reachability exploration automatically establish shortest path lengths? Explain.
- **16.17:** What does a violated precondition mean for the promised postcondition?
- **16.18:** Give three distinct kinds of boundary tests for a maximum-list implementation.
- **16.19:** Explain why an invariant must be strong enough, together with exit, to establish the desired postcondition.

### F. Optional challenge

- **16.20:** Modify summation into a loop returning the number of positive entries. State its precondition, invariant, exit argument, and termination measure.



---

# Quick Reference · Glossary and Symbols

## Logical language

| Symbol | Meaning |
|---|---|
| \(\neg P\) | Not P |
| \(P\land Q\) | Both P and Q |
| \(P\lor Q\) | At least one, including both |
| \(P\oplus Q\) | Exactly one |
| \(P\Rightarrow Q\) | False only when P is true and Q false |
| \(P\Leftrightarrow Q\) | Same truth value |
| \(\forall x\in D\) | For every allowed x |
| \(\exists x\in D\) | For at least one allowed x |

The contrapositive of \(P\Rightarrow Q\) is \(\neg Q\Rightarrow\neg P\). The converse is \(Q\Rightarrow P\), not generally equivalent.

Negating a quantifier swaps universal and existential, then negates its condition. Preserve order.

## Sets and functions

Membership \(x\in A\) differs from inclusion \(A\subseteq B\).

Union \(\cup\) means or; intersection \(\cap\) means and; difference \(A\setminus B\) excludes B. Complements require a universe.

An equivalence relation is reflexive, symmetric, and transitive. A partial order is reflexive, antisymmetric, and transitive.

An injection has no input collisions; a surjection covers its stated codomain; a bijection has both properties.

## Counting

\[
P(n,k)=\frac{n!}{(n-k)!},\qquad
\binom nk=\frac{n!}{k!(n-k)!}\quad(0\le k\le n).
\]

There are \(2^n\) subsets of an n-element set. Add disjoint cases; multiply successive choices with the stated branch counts.

\[
|A\cup B|=|A|+|B|-|A\cap B|.
\]

N objects in k ≥ 1 boxes force a box with at least \(\lceil N/k\rceil\) objects.

## Integers

\(a\mid b\) means b = ak for some integer k.

For positive b, division is \(a=bq+r\), with \(0\le r<b\).

Euclid: \(\gcd(a,b)=\gcd(b,a\bmod b)\) while b > 0.

Bézout: \(\gcd(a,b)=ua+vb\) for integer coefficients, when a,b are nonnegative and not both zero.

\(a\equiv b\pmod m\) means m divides a − b. For m > 1, an inverse of a exists exactly when \(\gcd(a,m)=1\).

## Graphs and trees

Unless specified: finite, simple, undirected graphs.

Total degree is twice the number of edges. The number of odd-degree vertices is even.

A path repeats no vertices; a trail repeats no edges. Euler routes cover edges; Hamilton routes cover vertices.

A tree is nonempty, connected, and acyclic. On n vertices it has n − 1 edges and unique paths.

A full binary tree has L = I + 1 leaves when it has I internal vertices. Height is measured in edges from the root.

## Proof and algorithms

Induction requires a base and a general propagation step. Strong induction permits all earlier cases.

An invariant is preserved; a strictly decreasing nonnegative integer measure proves termination.

Partial correctness: correct result if the allowed execution terminates. Total correctness additionally establishes termination.

Big O gives an eventual upper bound; Omega a lower bound; Theta both. State input size, operation model, and best/worst/average case.

## Before accepting an argument

Check domains, existence, zero cases, strict boundaries, all required directions, and whether the conclusion follows from the premises actually established.

One counterexample can refute a universal claim. Examples do not generally prove an infinite claim. A genuinely exhaustive finite check can be a proof.


---

# Worked Solutions


---

## Chapter 1



**1.R1** **True:** the sum is 12.

**1.R2** **No.** Zero or any negative integer is a counterexample.

**1.R3** Three checks cover three cases. “Every integer” includes infinitely many other values unless a general argument covers them.

**1.G1** In the stated order: \(\boxed{\text{T,F,T,T}}\).

**1.G2** For P true, \(\neg P\) is false; for P false, \(\neg P\) is true. The conjunction is false in both rows, so it is a **contradiction**.

**1.01** \(\boxed{\text{F,T}}\).

**1.02** P or Q is false, so its negation is \(\boxed{\text{T}}\).

**1.03** \(\boxed{\text{F}}\): exactly one is required.

**1.04** \(\boxed{x<7}\).

**1.05** \(2^4=\boxed{16}\).

**1.06** T and T gives \(\boxed{\text{T}}\).

**1.07** Being a proposition requires a definite truth value, not truth. “Two is odd” is a false proposition.

**1.08** When both conditions hold, inclusive or is true and exclusive or is false.

**1.09** The table covers every assignment in the finite Boolean problem. Three numerical examples generally leave allowed inputs unchecked.

**1.10** \(\boxed{x\ge4}\). The equality case must be included.

**1.11** **Exclusive or.** Inclusive or remains true when both inputs are true.

**1.12** \(\boxed{B\land\neg A}\).

**1.13** **Inclusive or**, \(\lor\).

**1.14** **Not accepted**: exclusive or is false at TT.

**1.15** \(\boxed{\text{T,F,T,T}}\).

**1.16** A **tautology**.

**1.17** A **contradiction**: it requires P and not P simultaneously.

**1.18** For P false, Q true, the first is false while the second is true.

**1.19** It is an open condition or predicate, not yet a proposition with a specified truth value. Giving x a value or quantifying it makes a definite claim.

**1.20** In order TT, TF, FT, FF:

| Assignment | \(\neg(P\land Q)\) | \(\neg P\lor\neg Q\) |
|---|---|---|
| TT | F | F |
| TF | T | T |
| FT | T | T |
| FF | T | T |

The columns agree in every possible case.


---

## Chapter 2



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


---

## Chapter 3



**3.R1** \(\boxed{x\le5}\).

**3.R2** P true, Q false.

**3.R3** It allows **one or more**.

**3.G1** (a) True: choose \(m=n+2\). (b) False: n = 0 would force m = 2, while n = 1 would force m = 3.

**3.G2** “There exists a real x such that every real y satisfies \(y\le x\).” Symbolically, \(\boxed{\exists x\in\mathbb R,\forall y\in\mathbb R,\ y\le x}\).

**3.01** \(\boxed{\forall n\in\mathbb Z,\exists m\in\mathbb Z,\ m=n+1}\).

**3.02** \(\boxed{\exists x\in D,\neg P(x)}\).

**3.03** \(\boxed{\forall x\in D,\neg P(x)}\).

**3.04** \(\boxed{\forall x\in\mathbb R,\ x^2\ge0}\).

**3.05** n = **3** or n = **−3** is a valid witness.

**3.06** \(\boxed{n=0}\), under our convention that zero belongs to \(\mathbb N\).

**3.07** Another allowed candidate may work. Refuting existence requires ruling out all candidates.

**3.08** The existential choice occurs after x is fixed. It may therefore depend on that x.

**3.09** Exactly one requires existence and uniqueness. At least one permits several.

**3.10** “At least one server does not respond.”

**3.11** x = **−2** is another real solution.

**3.12** \(\boxed{\forall u\in U,\exists r\in\mathcal R,\ R(u,r)}\), where U is the user domain and \(\mathcal R\) the role domain.

**3.13** \(\boxed{\exists r\in\mathcal R,\forall u\in U,\ R(u,r)}\). Ordinary existential quantification does not assert uniqueness.

**3.14** A universal check has no counterexample on an empty collection. The intended requirement must also assert that the collection is nonempty.

**3.15** \(\boxed{\exists x\in D,\forall y\in E,\neg R(x,y)}\).

**3.16** \(\boxed{\forall x\in D,\exists y\in E,\neg R(x,y)}\).

**3.17** **True:** choose \(y=x^2\) for each x.

**3.18** **False:** x = 0 requires y = 0, while x = 1 requires y = 1.

**3.19** Universal: true, because no counterexample exists. Existential: false, because no witness exists.

**3.20** “There is an even integer n for which no integer k satisfies \(n=2k\).” In symbols:

\[
\boxed{\exists n\in\mathbb Z,\ [n\text{ is even}\land
\forall k\in\mathbb Z,\ n\ne2k]}.
\]

This is the correct negation, although it is false under the definition of evenness.


---

## Chapter 4



**4.R1** \(\neg P\lor\neg Q\).

**4.R2** Inclusive or: one or both may hold.

**4.R3** \(\boxed{\{0,2,4,6\}}\).

**4.G1** \(\boxed{\text{T,T,T,F}}\). The empty set is a subset but is not one of A's listed elements.

**4.G2** Both sets are \(\boxed{\{5,6\}}\).

**4.01** \(\boxed3\), with distinct members 2,4,6.

**4.02** Union \(\boxed{\{1,2,3,4\}}\); intersection \(\boxed{\{2,4\}}\).

**4.03** \(\boxed{\{1\}}\) and \(\boxed{\{3\}}\), respectively.

**4.04** \(\boxed{\{1,3\}}\).

**4.05** \(\boxed{\{\varnothing,\{a\}\}}\).

**4.06** \(\boxed{\{(1,0),(2,0)\}}\).

**4.07** A counterexample would need an element of the empty set that fails membership in the other set. No such element exists.

**4.08** The first has zero elements; the second has one, the empty set.

**4.09** \(A\setminus B\) must come from A, while \(B\setminus A\) must come from B. For A = {1}, B = {2}, the differences are {1} and {2}.

**4.10** Cardinality is **3**, because repeated 1 does not create a new member.

**4.11** The complement is everything in a chosen U but not in A. Without U, its members are undetermined.

**4.12** \(\boxed{\{\text{Bayo}\}}\).

**4.13** \(\boxed{\{\text{Ada, Bayo, Chidi}\}}\).

**4.14** \(2^3=\boxed8\).

**4.15** \(\boxed{\{\varnothing,\{a\},\{b\},\{a,b\}\}}\).

**4.16** \(\boxed{1\text{ and }0}\).

**4.17** **No.** Their intersection is {2}.

**4.18** If \(x\in A\cap B\), then x is in both A and B, hence in A. This proves the inclusion for every element.

**4.19** A = {1}, B = {2} gives union {1,2} and empty intersection.

**4.20** An element of the left side is in A and in neither B nor C. This means it is in A but not B, and in A but not C—exactly membership of both sets on the right. The equivalence works in both directions, so the sets are equal.


---

## Chapter 5



**5.R1** \(\{(0,0),(0,1),(1,0),(1,1)\}\).

**5.R2** Every member of A is also a member of B.

**5.R3** **No**; a function is single-valued at each allowed input.

**5.G1** Classes \(\{0,2,4\}\) and \(\{1,3,5\}\). Each number has its own parity; parity equality is symmetric and transitive, so all three equivalence properties hold.

**5.G2** **Injective:** 2n = 2m implies n = m. **Not onto:** odd integers have no preimage.

**5.01** \(\{(1,2),(1,3),(2,3)\}\).

**5.02** **Yes to all three.** Every element equals itself; equality reverses and chains.

**5.03** \(\boxed{\{0,2\},\{1,3\}}\).

**5.04** **No.** No integer satisfies n < n.

**5.05** \(\boxed3\).

**5.06** \(\boxed0\).

**5.07** Equality is both. Antisymmetry forbids two-way links only between distinct elements; symmetry demands reversals.

**5.08** Neither set contains the other. A partial order need not place one below the other.

**5.09** “Onto” means covering that target set. The same rule can cover its range but fail to cover a larger codomain.

**5.10** Reflexivity and transitivity are also required. A friend of a friend need not be a friend, and friendship may not include oneself.

**5.11** It merges 2 and −2, so is not injective. It never attains negative outputs, so is not onto \(\mathbb R\).

**5.12** **Injectivity** holds; **surjectivity** onto the whole code space may fail.

**5.13** **Yes.** Equality of IDs is reflexive, symmetric, and transitive, so it partitions the records.

**5.14** **No.** Each contains an element missing from the other.

**5.15** **Yes.** Every output m has unique input \(m+4\); inverse \(\boxed{f^{-1}(m)=m+4}\).

**5.16** Onto: every \(y\ge0\) has preimage \(\sqrt y\). Not injective: 1 and −1 both give 1.

**5.17** **Yes.** It is reflexive, has no two-way pair between distinct elements, and all possible chains respect transitivity.

**5.18** \(\boxed{\{a\}\text{ and }\{b\}}\).

**5.19** Given any c in C, surjectivity of g gives b in B with g(b) = c. Surjectivity of f gives a in A with f(a) = b. Then \(g(f(a))=c\).

**5.20** If f(a) = f(b), applying g gives equal composition outputs, hence a = b. So f is injective. But take A = {1}, B = {u,v}, C = {0}, with f(1) = u and g(u) = g(v) = 0. The composition on a singleton is injective, while g is not.


---

## Chapter 6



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


---

## Chapter 7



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


---

## Chapter 8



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


---

## Chapter 9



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


---

## Chapter 10



**10.R1** \(29=6(4)+5\): quotient 4, remainder 5.

**10.R2** \(\{1,2,3,6,9,18\}\).

**10.R3** There is an integer k with b = ak.

**10.G1** \(-23=7(-4)+5\). Quotient \(\boxed{-4}\), remainder \(\boxed5\).

**10.G2** \(84=2(30)+24,\ 30=24+6,\ 24=4(6)\). Gcd \(\boxed6\).

**10.01** **Yes**, since \(-20=4(-5)\).

**10.02** \(47=9(5)+2\).

**10.03** \(-14=5(-3)+1\).

**10.04** \(48=2(18)+12,\ 18=12+6,\ 12=2(6)\), giving \(\boxed6\).

**10.05** \(\boxed7\).

**10.06** \(\boxed{2\cdot3^2\cdot5}\).

**10.07** Each common divisor divides the other's remainder combination, so the positive common-divisor sets coincide.

**10.08** A strictly descending sequence of nonnegative integers cannot continue forever.

**10.09** **No.** For example, 8 and 15 share only divisor 1.

**10.10** \(-17=5(-4)+3\), so the remainder is \(\boxed3\).

**10.11** \(6\mid2\cdot3\), but 6 divides neither 2 nor 3.

**10.12** Gcd 6 gives **6 packs**, each with **14 red and 5 blue** items.

**10.13** \(\boxed{u=-1,v=2}\), since −5 + 6 = 1.

**10.14** Primes at most \(\sqrt{97}<10\): **2,3,5,7**. None divides 97, so it is prime.

**10.15** \(105=2(42)+21\), \(42=2(21)\), so \(\boxed{21}\).

**10.16** \(6=30-24=30-(84-2\cdot30)=\boxed{-84+3\cdot30}\).

**10.17** If a = dk and b = dl, then a − b = d(k − l).

**10.18** **Yes**, gcd 1.

**10.19** The products both give 30,031. Thus “product of listed primes plus one is always prime” is false. The proof needs a new prime **divisor**, not primality of the whole new number.

**10.20** Bézout gives ua + vb = 1. Multiply by c: \(uac+vbc=c\). Both left terms are divisible by a, the second using the hypothesis. Thus a divides c.


---

## Chapter 11



**11.R1** \(29=4(7)+1\), so \(\boxed1\).

**11.R2** \(\boxed1\).

**11.R3** \(\boxed{u=-2,v=1}\): −6 + 7 = 1.

**11.G1** Modulo 9, 47 ≡ 2 and 68 ≡ 5. Sum ≡ \(\boxed7\); product ≡ 10 ≡ \(\boxed1\).

**11.G2** Inverse of 3 is 5, since 15 ≡ 1. Thus \(x\equiv25\equiv\boxed4\pmod7\).

**11.01** \(\boxed4\).

**11.02** \(74\equiv\boxed2\pmod8\).

**11.03** \(2\cdot3=6\equiv\boxed1\pmod5\).

**11.04** \(32\equiv\boxed4\pmod7\).

**11.05** \(\boxed5\), since 2·5 = 10 ≡ 1.

**11.06** Multiply by 5: x ≡ 35 ≡ \(\boxed8\pmod9\).

**11.07** It states their difference is divisible by 12. The integers themselves are different.

**11.08** Bézout writes 1 = ua + vm, so au leaves remainder 1 modulo m.

**11.09** **No.** An adversary may recover the rule or key easily; the affine cipher is an example.

**11.10** x ≡ 1 modulo 3, giving \(\boxed{x\equiv1\text{ or }4\pmod6}\).

**11.11** \(\gcd(4,10)=2\ne1\). Every 4u is even, so it cannot differ from 1 by an even multiple of 10.

**11.12** \((6+5)\bmod8=\boxed3\).

**11.13** \(5(4)+3=\boxed{23}\).

**11.14** \(21(12-3)=189\equiv\boxed7\pmod{26}\).

**11.15** \(3^2\equiv2,\ 3^4\equiv4,\ 3^8\equiv2\). Product for exponent 8 + 4 + 1 is 24 ≡ \(\boxed3\).

**11.16** Inverse of 3 is 7: \(\boxed{x\equiv7\pmod{10}}\).

**11.17** Among residues 0–5, only \(\boxed5\) is odd and congruent to 2 modulo 3. Thus x ≡ 5 modulo 6.

**11.18** **No.** A multiple of 4 is even and cannot be odd.

**11.19** If m divides a − b and b − c, it divides their sum a − c.

**11.20** Let the solution difference be d. Since m divides d, write d = mk. Also n divides mk. Coprimality and Chapter 10's lemma give n divides k, say k = nl. Thus d = mnl.


---

## Chapter 12



**12.R1** \(\boxed{10}\).

**12.R2** A two-element set such as {A,B}, where swapping the written order changes nothing.

**12.R3** \(\boxed{14}\).

**12.G1** Total degree 12 gives \(\boxed6\) edges. The second sequence sums to 11, impossible because total degree must be even.

**12.G2** Endpoints A and C. One trail is \(\boxed{A-B-C-D-A-C}\), using each of the five edges once.

**12.01** \(\binom52=\boxed{10}\).

**12.02** Total 8, so \(\boxed4\) edges.

**12.03** C meets B,A,D, so \(\boxed3\).

**12.04** A–C–D uses two edges, and AD is absent: \(\boxed2\).

**12.05** Not a path because A repeats; it is a cycle.

**12.06** **No**, the odd-degree count must be even.

**12.07** Each edge has two distinct endpoints and is counted once at each.

**12.08** The former uses every edge once; the latter visits every vertex once.

**12.09** Graph vertices are specified objects. A drawing's incidental crossing is not in the vertex set unless declared.

**12.10** Two disjoint triangles have only degree-2 vertices, but no route can cover edges in both components.

**12.11** A **trail** repeats no edges. This example is also a cycle.

**12.12** Total degree \(8(3)=24\); pairs \(24/2=\boxed{12}\).

**12.13** It would allow a B-to-A traversal or transmission not provided by the one-way link.

**12.14** Start at one of U,V and end at the other.

**12.15** \(\boxed{A-B-C-A}\).

**12.16** **Yes**, \(\boxed{A-B-C-D}\).

**12.17** \(\boxed3\): {A,B}, {C,D}, and isolated {E}.

**12.18** The matrix is symmetric and has a zero diagonal.

**12.19** The total degree is even. Even-degree vertices contribute an even sum, so the sum of odd degrees is even. A sum of odd integers is even only when their count is even.

**12.20** Degrees lie from 0 to n − 1, but those two extremes cannot coexist: a degree-(n − 1) vertex would connect to a supposedly isolated vertex. Thus at most n − 1 degree values occur among n vertices, forcing a repetition.


---

## Chapter 13



**13.R1** Every pair of vertices is joined by a path.

**13.R2** A closed route with no repeated vertices except its matching first/last vertex, of at least three edges in our simple-graph convention.

**13.R3** \(\boxed3\).

**13.G1** Edges \(\boxed{11}\); non-leaves \(12-7=\boxed5\).

**13.G2** Height \(\boxed2\); leaves \(\boxed4\); internal vertices \(\boxed3\); degree of A \(\boxed3\).

**13.01** \(\boxed8\).

**13.02** \(\boxed{15}\).

**13.03** \(\boxed4\).

**13.04** L = 7; total \(6+7=\boxed{13}\).

**13.05** \(2^4-1=\boxed{15}\).

**13.06** \(\boxed4\).

**13.07** Two distinct paths would contain a cycle between their divergence and rejoining points.

**13.08** Removing it breaks the unique path between its endpoints.

**13.09** The rest of the cycle supplies an alternate route between that edge's endpoints.

**13.10** A triangle plus an isolated vertex has n = 4 and 3 edges but is not connected.

**13.11** A non-root internal vertex may have two children and a parent, giving degree 3.

**13.12** \(20-1=\boxed{19}\).

**13.13** I = L − 1 = \(\boxed7\).

**13.14** Keep the two cheaper edges; any two triangle edges connect all vertices. Cost \(\boxed5\).

**13.15** **Yes**, it is nonempty, connected, and acyclic.

**13.16** Parent **A**, depth \(\boxed2\).

**13.17** Each component is a tree with \(n_i-1\) edges. Summing over c components gives \(\sum n_i-c=n-c\).

**13.18** \(2^5=\boxed{32}\).

**13.19** **No.** A full binary tree has odd total \(2I+1\).

**13.20** The original tree has one path between the chosen endpoints. The new edge closes it into a cycle. Any cycle must use the new edge because the original had none; removing that edge leaves the unique original path, so no second cycle is possible.


---

## Chapter 14



**14.R1** \(\boxed{24}\).

**14.R2** Starting term is position 1, so term 5 is \(2+4(3)=\boxed{14}\).

**14.R3** At most **2**.

**14.G1** Terms \(\boxed{9,13,17}\); formula \(\boxed{a_n=5+4n}\). It holds at n = 0; adding 4 changes the k formula into the k + 1 formula.

**14.G2** \(T(2)=2(1)+2=\boxed4\), T(4) = 2(4) + 4 = \(\boxed{12}\), T(8) = 2(12) + 8 = \(\boxed{32}\). The explicit formula gives the same values.

**14.01** \(5\cdot4\cdot3\cdot2\cdot1=\boxed{120}\).

**14.02** 1,3,5,7, so \(\boxed{a_3=7}\).

**14.03** \(2\cdot3^3=\boxed{54}\).

**14.04** \(F_6=\boxed8\).

**14.05** \(2(4)=\boxed8\).

**14.06** \(2^4-1=\boxed{15}\).

**14.07** The rule links values but may leave their starting scale or offset undetermined. Fibonacci's two-step dependence requires two starting values.

**14.08** The sequence is the collection of defined values. Different algorithms can compute them with different amounts of work and memory.

**14.09** Each call has fewer nodes. A strictly decreasing nonnegative node count reaches a base case.

**14.10** A base such as \(0!=1\), plus the domain \(n\ge1\) for the recursive step.

**14.11** Specify how n/2 is rounded and where recursion stops. Those choices affect exact counts.

**14.12** \(a_0=10,\ a_{n+1}=a_n+5\); \(\boxed{a_n=10+5n}\).

**14.13** \(\boxed{2^n}\), starting generation n = 0.

**14.14** **Memoisation**.

**14.15** Base a₀ = 1. If \(a_k=1+2k\), then \(a_{k+1}=a_k+2=1+2(k+1)\). Induction completes it.

**14.16** At zero, \(2^0-1=0\). Substitution gives \(2(2^n-1)+1=2^{n+1}-1\), exactly the next value.

**14.17** \(16(4)+16=\boxed{80}\).

**14.18** A leaf contributes one. At an internal node, the child subtrees have disjoint leaf sets whose union is the parent's leaf set. Structural induction justifies summing their counts.

**14.19** **No.** Recurrences support computation, structural proofs, and bounds without closed forms.

**14.20** The recurrence sums 1 through n, so \(\boxed{S(n)=n(n+1)/2}\). Base zero gives 0. Adding n + 1 to \(n(n+1)/2\) gives \((n+1)(n+2)/2\), proving the step.


---

## Chapter 15



**15.R1** \(\boxed{15}\).

**15.R2** \(\boxed{k=5}\).

**15.R3** \(\boxed{n^2}\).

**15.G1** Separate loops take \(\boxed{2n}\) actions; fully nested loops take \(\boxed{n^2}\).

**15.G2** \(\boxed{10}\) halvings; linear search may require \(\boxed{1,024}\) inspections.

**15.01** \(\boxed n\).

**15.02** \(\boxed{n^2}\).

**15.03** \(8(7)/2=\boxed{28}\).

**15.04** \(\boxed6\).

**15.05** \(\boxed{\Theta(n)}\).

**15.06** \(\boxed{\Theta(n^2)}\).

**15.07** Expected work depends on how often each location or an absent target occurs. Different distributions give different averages.

**15.08** For n ≥ 1, \(n\le n^2\). Big O permits loose upper bounds.

**15.09** The ordering justifies discarding one half. Without it, the discarded half may contain the target.

**15.10** The count is \(n+n=\boxed{2n}\), hence linear.

**15.11** Bounds concern eventual growth, may not be tight, and omit constants. Input size, implementation, and cost model also matter.

**15.12** \(\boxed{500}\).

**15.13** \(100(99)/2=\boxed{4,950}\).

**15.14** \(\boxed{12}\), since \(4,096=2^{12}\).

**15.15** For n ≥ 1, \(5n+9\le14n\). Choose \(\boxed{C=14,n_0=1}\).

**15.16** For n ≥ 1, \(n^2\le n^2+n\le2n^2\). Constants 1 and 2 give both bounds.

**15.17** \(\boxed{n(n+1)/2}\), hence \(\Theta(n^2)\).

**15.18** Sorting, constructing an ordered data structure, or maintaining it after updates.

**15.19** An addition's cost depends on operand bit length; it is not necessarily one fixed-cost machine operation.

**15.20** If \(n^2\le Cn\) for all n ≥ \(n_0\), then n ≤ C for every positive n in that range. Choose an integer \(n>\max(C,n_0)\). This contradicts the inequality, so no such constants exist.


---

## Chapter 16



**16.R1** An invariant stays true; a nonnegative integer measure strictly decreases while the loop continues and proves termination.

**16.R2** A case meeting the premise and failing the conclusion.

**16.R3** \(\boxed0\), so adding an empty collection changes no total.

**16.G1** States are \(\boxed{(0,0),(1,3),(2,2),(3,6)}\). Each s equals the sum of the first i entries. The final result is 6.

**16.G2** Before tests: (i,best) = (1,−8), (2,−3), (3,−3). Result −3. Starting at zero would keep zero, which is not the maximum and is not even a list entry.

**16.01** \(\boxed0\).

**16.02** \(\boxed4\).

**16.03** \(\boxed5\).

**16.04** \(\boxed{-2}\).

**16.05** \(\boxed{n\ge1}\).

**16.06** \(\boxed{i=n}\).

**16.07** Partial correctness guarantees the result if execution stops under the precondition. Total correctness also guarantees stopping.

**16.08** They establish that the invariant starts true, remains true at every loop test, and yields the required result on exit.

**16.09** Fixed-width arithmetic can wrap or fail, invalidating algebraic steps that hold for mathematical integers.

**16.10** For example, \(\boxed{[-4,-2]}\). Zero remains stored but the correct maximum is −2.

**16.11** **Termination** fails: i remains zero and i < n stays true. The preserved empty-prefix invariant does not guarantee progress.

**16.12** \(0\le i\le n\), and count equals the number of j with \(0\le j<i\) and A[j] > 0.

**16.13** \(\boxed{(48,18),(18,12),(12,6),(6,0)}\).

**16.14** Immediate marking prevents multiple paths or cycles from endlessly scheduling the same vertex. It supports the bound of one insertion per vertex.

**16.15** n − i is initially nonnegative and decreases by one each iteration; it cannot decrease strictly forever in the nonnegative integers.

**16.16** **No.** Discovery proves existence of a route. Shortest-distance claims require additional structure, such as the queue-layer property of breadth-first search.

**16.17** The specification makes no guarantee for that input unless behaviour outside the precondition is separately specified.

**16.18** A one-element list; an all-negative list; a list with tied maxima. An empty list should also be tested for the implementation's specified rejection or special handling.

**16.19** Preserving a weak fact such as i ≥ 0 may be true without saying anything about the returned sum. The invariant must relate the computed state to the requested result.

**16.20** For a finite list of ordered numbers, initialise count = 0 and i = 0. While i < n, increment count if A[i] > 0, then increment i. Invariant: \(0\le i\le n\) and count is the number of positive entries in the first i positions. It holds for the empty prefix; processing the next entry updates the count exactly when needed. At exit i = n, the count covers the whole list. The measure n − i proves termination.
