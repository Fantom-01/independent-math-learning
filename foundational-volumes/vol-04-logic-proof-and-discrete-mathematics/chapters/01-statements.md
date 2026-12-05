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

<!-- SOLUTIONS -->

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
