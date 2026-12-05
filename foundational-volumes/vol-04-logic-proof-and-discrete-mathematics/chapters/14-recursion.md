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

<!-- SOLUTIONS -->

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
