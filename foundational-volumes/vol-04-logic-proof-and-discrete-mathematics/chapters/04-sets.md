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

<!-- SOLUTIONS -->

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
