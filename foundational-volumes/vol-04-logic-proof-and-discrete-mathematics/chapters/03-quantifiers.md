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

<!-- SOLUTIONS -->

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
