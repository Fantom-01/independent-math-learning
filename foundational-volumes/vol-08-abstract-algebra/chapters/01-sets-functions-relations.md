# 1. Sets, Functions, Relations, and Equivalence Classes

**Starting point:** Sets, functions, proof language, and modular arithmetic from Volumes 4–5; matrices are reviewed where needed.

**Destination:** Describe a set with an operation, decide whether it is closed, recognise an equivalence relation and its classes, and leave a clean foundation for groups.

## Readiness check

- **1.R1:** Is \(f:\mathbb Z\to\mathbb Z\), \(f(x)=2x\), injective? Surjective?
- **1.R2:** Compute \(17\bmod 5\) and \(-3\bmod 5\) as remainders in \(\{0,1,2,3,4\}\).
- **1.R3:** List the elements of \(\{x\in\mathbb Z_6:2x=0\}\) in \(\mathbb Z_6=\{0,1,2,3,4,5\}\) with addition mod \(6\).

Review set-builder notation and the definitions of injective and surjective if needed.

## 1.1 Sets, subsets, and set operations

A **set** is a collection of distinct elements. We write \(a\in A\) when \(a\) is an element of \(A\), and \(A\subseteq B\) when every element of \(A\) lies in \(B\). The empty set is written \(\varnothing\). A set is **finite** when its elements can be counted; its **cardinality** \(|A|\) is the number of its elements.

Set-builder notation describes a set by a rule:

\[
\{x\in\mathbb Z : x\text{ is even}\}=\{\ldots,-2,0,2,4,\ldots\}.
\]

The union \(A\cup B\) collects elements in either set; the intersection \(A\cap B\) collects elements in both; the complement \(A^{c}\) (relative to a stated universe) collects those outside \(A\). Two finite sets have the same cardinality exactly when a bijection pairs their elements.

### Worked example: reading a set-builder description

Let \(A=\{x\in\mathbb Z:2\mid x\}\) and \(B=\{x\in\mathbb Z:3\mid x\}\). Then \(A\cap B\) consists of integers divisible by both \(2\) and \(3\), hence by \(6\): \(A\cap B=\{x:6\mid x\}\). And \(A\cup B\) consists of integers divisible by \(2\) or by \(3\) (or both). Membership is tested element by element; a single integer, say \(6\), can belong to several sets at once.

## 1.2 Functions: domain, codomain, injective, surjective, bijective

A **function** \(f:A\to B\) assigns to every \(a\in A\) exactly one element \(f(a)\in B\). The set \(A\) is the **domain**, \(B\) is the **codomain**, and the image \(f(A)=\{f(a):a\in A\}\subseteq B\) is the set of outputs actually attained.

- \(f\) is **injective** (one-to-one) when \(f(a)=f(a')\) implies \(a=a'\): distinct inputs never collide.
- \(f\) is **surjective** (onto) when every \(b\in B\) equals \(f(a)\) for some \(a\): the image fills the codomain.
- \(f\) is **bijective** when it is both; then it has an inverse function \(f^{-1}:B\to A\).

:::figure function-mapping
Each input has exactly one output. Injectivity forbids collisions; surjectivity demands that every codomain element is hit. These are separate properties.
:::

### Worked example: both, one, or neither

The map \(f:\mathbb Z\to\mathbb Z\), \(f(x)=2x\), is injective because \(2x=2x'\) gives \(x=x'\), but not surjective: \(1\) is never hit. The map \(g:\mathbb Z\to\{0,2,4,\ldots\}\), \(g(x)=2|x|\), is surjective onto the even non-negative integers but not injective, since \(g(1)=g(-1)=2\). Changing the codomain changes surjectivity even when the formula stays the same — always state the codomain.

Composition is defined when the middle sets match: if \(f:A\to B\) and \(g:B\to C\), then \((g\circ f)(a)=g(f(a))\). The identity map \(\mathrm{id}_A(a)=a\) satisfies \(\mathrm{id}\circ f=f\circ\mathrm{id}=f\). A function whose codomain is a set with structure may or may not respect that structure; Chapter 5 makes that question precise as a homomorphism.

## 1.3 Relations and their properties

A **relation** on a set \(A\) is a subset \(R\subseteq A\times A\). We write \(a\,R\,b\) when \((a,b)\in R\). Three properties recur:

- **Reflexive:** \(a\,R\,a\) for every \(a\in A\).
- **Symmetric:** \(a\,R\,b\) implies \(b\,R\,a\).
- **Transitive:** \(a\,R\,b\) and \(b\,R\,c\) imply \(a\,R\,c\).

A relation with all three is an **equivalence relation**. The **equivalence class** of \(a\) is

\[
[a]=\{x\in A : x\,R\,a\}.
\]

Two elements are in the same class exactly when they are related, and distinct classes are disjoint.

### Worked example: congruence mod \(m\)

On \(\mathbb Z\), define \(a\sim b\) when \(m\mid(a-b)\). Reflexivity: \(m\mid(a-a)=0\). Symmetry: if \(m\mid(a-b)\) then \(m\mid(b-a)=-(a-b)\). Transitivity: if \(a-b\) and \(b-c\) are multiples of \(m\), so is their sum \(a-c\). Hence \(\sim\) is an equivalence relation. Its classes \([0],[1],\ldots,[m-1]\) partition \(\mathbb Z\): every integer lies in exactly one class, namely the class of its remainder. This single example underlies modular arithmetic throughout the book.

:::figure equivalence-partition
Congruence mod \(4\) partitions the integers into four classes. Picking one representative from each class gives the set \(\mathbb Z_4=\{0,1,2,3\}\).
:::

## 1.4 Partitions

A **partition** of \(A\) is a collection of non-empty, pairwise disjoint subsets whose union is \(A\). Equivalence relations and partitions are two views of one idea: the classes of a relation partition the set, and from a partition we recover a relation ("in the same block"). Counting classes therefore counts blocks; Chapter 4 uses this to count cosets.

Boundary case: the relation "equals" has singleton classes and the finest partition; the relation "always related" has one class, the coarsest partition. Both are genuine equivalence relations.

## 1.5 Binary operations and closure

A **binary operation** on a set \(A\) is a function \(*:A\times A\to A\). (Strictly we need codomain \(A\): the operation must be **closed** — the result of combining two elements of \(A\) must again lie in \(A\).) We often write \(a+b\) or \(ab\) or \(a\cdot b\) for the operation, with the intended operation understood from context.

Closure is the first thing to check and the most commonly skipped. Addition mod \(6\) is closed on \(\mathbb Z_6\) because remainders are taken; ordinary subtraction is not closed on the natural numbers, since \(2-5\) leaves the set. Matrix multiplication is closed on square matrices of a fixed size but not on matrices of mixed sizes.

### Worked example: closure can fail quietly

Let \(A=\{1,2,3\}\) with \(a*b=a+b\). Then \(2*3=5\notin A\): not closed, so \(*\) is not a binary operation on \(A\) at all. The same formula on \(\mathbb Z\) is fine. Closure is a property of a set *together with* a formula, never of the formula alone.

## 1.6 Operations that come from functions and matrices

Two rich sources of operations appear again and again.

**Composition of functions.** On the set of all bijections \(X\to X\), composition is a binary operation: a composite of bijections is a bijection. Chapter 6 studies this group in detail.

**Matrix multiplication.** Square \(n\times n\) real matrices multiply closedly: \((AB)_{ij}=\sum_k A_{ik}B_{kj}\). Matrix addition is closed on all matrices of a fixed shape. Chapter 3 turns the invertible matrices into a group and Chapter 9 into a ring.

### Worked example: matrices do not commute

Let \(A=\begin{pmatrix}1&0\\0&0\end{pmatrix}\) and \(B=\begin{pmatrix}0&1\\0&0\end{pmatrix}\). Then \(AB=\begin{pmatrix}0&1\\0&0\end{pmatrix}\) while \(BA=\begin{pmatrix}0&0\\0&0\end{pmatrix}\). Matrix multiplication is associative but **not commutative** in general. Assuming commutativity by habit is a recurring error source in this volume; check it, never presume it.

## 1.7 Common mistakes

- Declaring a map surjective without naming the codomain.
- Calling a relation an equivalence relation after checking two of the three properties.
- Assuming an operation is closed because the formula "usually" stays in the set.
- Writing \([a]=[b]\) and \(a=b\): classes can be equal while representatives differ.
- Assuming commutativity for matrix multiplication or function composition.

## Guided practice

- **1.G1:** Decide whether \(f:\mathbb R\to\mathbb R\), \(f(x)=x^2\), is injective, surjective, both, or neither. Justify each verdict with an element or an argument.
- **1.G2:** Show that "has the same remainder mod \(3\)" partitions \(\{0,1,2,3,4,5,6,7,8\}\) into three classes, and list them.

## Chapter summary

A function needs a domain and codomain before injectivity or surjectivity make sense. An equivalence relation is reflexive, symmetric, and transitive; its classes partition the set. A binary operation must be closed on the stated set. Composition and matrix multiplication are the running examples of non-commutative operations. Every later "check the axioms" argument in this book is an extension of the checks rehearsed here.

## Independent exercises

### A. Fluency

- **1.01:** List the equivalence classes of congruence mod \(4\) intersected with \(\{0,1,\ldots,11\}\).
- **1.02:** Is \(f:\{1,2,3\}\to\{1,2,3\}\), \(f(1)=2,f(2)=2,f(3)=3\), injective, surjective, both, or neither?
- **1.03:** Compute \(|\{x\in\mathbb Z_{12}:3\mid x\}|\) listing the set first.
- **1.04:** Give an example of a relation on \(\{a,b,c\}\) that is reflexive and symmetric but not transitive.
- **1.05:** Show that subtraction is not closed on \(\mathbb N=\{0,1,2,\ldots\}\).
- **1.06:** Compute \(AB\) and \(BA\) for \(A=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), \(B=\begin{pmatrix}1&1\\0&1\end{pmatrix}\).

### B. Understanding

- **1.07:** Explain why changing the codomain can change surjectivity but never injectivity.
- **1.08:** Why do distinct equivalence classes never share an element? Prove it in two sentences.
- **1.09:** A learner says "\(2\sim 5\pmod 3\) so \(2=5\) in \(\mathbb Z_3\)." Correct the statement precisely.

### C. Error analysis

- **1.10:** A learner checks reflexivity and symmetry of a relation and concludes it is an equivalence relation. Give a concrete counterexample on a three-element set.
- **1.11:** A learner claims addition is a binary operation on \(\{1,2,3,4\}\) "because addition always works." Refute with one computation.

### D. Applications

- **1.12:** Clock arithmetic: compute \(9+5\) and \(9\cdot5\) in \(\mathbb Z_{12}\) using remainders.
- **1.13:** A booking system codes weekdays by residues mod \(7\). If today is residue \(3\), what residue is it in \(10\) days?
- **1.14:** Parity: show "same parity" is an equivalence relation on \(\mathbb Z\) and list its two classes.

### E. Transfer and review

- **1.15:** Prove that the inverse of a composition satisfies \((g\circ f)^{-1}=f^{-1}\circ g^{-1}\) for bijections \(f,g\).
- **1.16:** How many equivalence classes does congruence mod \(n\) have on \(\mathbb Z\)? How many elements does each contain?
- **1.17:** Let \(R\) on \(\mathbb Z\) be "\(a-b\) is even". Show \(R\) is an equivalence relation using the three properties.
- **1.18:** Give a partition of \(\{1,2,3,4\}\) into two blocks and write the corresponding equivalence relation.
- **1.19:** A map \(f:\mathbb Z\to\mathbb Z\) satisfies \(f(x+1)=f(x)+1\) and \(f(0)=0\). Determine \(f(5)\) and \(f(-3)\).

### F. Optional challenge

- **1.20:** Show that if \(R\) and \(S\) are equivalence relations, then \(R\cap S\) is an equivalence relation. Is \(R\cup S\) necessarily one? Justify with an example or proof.

<!-- SOLUTIONS -->

**1.R1** Injective: \(2x=2x'\) gives \(x=x'\). Not surjective: no \(x\) has \(2x=1\). So \(\boxed{\text{injective only}}\).

**1.R2** \(17=3\cdot5+2\), so \(\boxed{2}\). \(-3\equiv\boxed{2}\pmod5\) since \(-3+5=2\).

**1.R3** Test: \(2\cdot0=0\), \(2\cdot3=6\equiv0\). So \(\boxed{\{0,3\}}\).

**1.G1** Not injective: \(f(1)=f(-1)=1\). Surjective: for \(y\ge0\), \(x=\sqrt y\) works, but for \(y<0\) no real \(x\) works. So \(\boxed{\text{neither}}\): codomain \(\mathbb R\) contains negative numbers that are never hit.

**1.G2** Classes by remainder mod \(3\): \(\boxed{\{0,3,6\},\{1,4,7\},\{2,5,8\}}\).

**1.01** Remainder \(0\): \(\{0,4,8\}\); remainder \(1\): \(\{1,5,9\}\); remainder \(2\): \(\{2,6,10\}\); remainder \(3\): \(\boxed{\{3,7,11\}}\).

**1.02** Not injective (\(f(1)=f(2)\)). Not surjective (\(1\) is missed). \(\boxed{\text{neither}}\).

**1.03** The set is \(\{0,3,6,9\}\), so \(\boxed{4}\).

**1.04** Let \(R\) relate \(a\sim b\) and \(b\sim c\) (plus reflexivity and symmetry) but not \(a\sim c\). Then \(a\,R\,b\) and \(b\,R\,c\) but not \(a\,R\,c\).

**1.05** \(2-5=-3\notin\mathbb N\), so subtraction is not closed on \(\mathbb N\).

**1.06** \(AB=\begin{pmatrix}0&1\\1&1\end{pmatrix}\) and \(BA=\begin{pmatrix}1&1\\1&0\end{pmatrix}\); they differ, so \(\boxed{AB\ne BA}\).

**1.07** Injectivity only compares inputs and outputs: \(f(a)=f(a')\Rightarrow a=a'\), which does not mention elements of the codomain that are never hit. Surjectivity quantifies over the whole codomain, so enlarging the codomain can destroy it.

**1.08** If \(x\) lay in both \([a]\) and \([b]\), then \(a\sim x\sim b\), so \(a\sim b\) by symmetry and transitivity, forcing \([a]=[b]\). Hence distinct classes are disjoint.

**1.09** Correct statement: \(2\) and \(5\) lie in the same class \(\boxed{[2]=[5]}\) in \(\mathbb Z_3\); the representatives \(2\) and \(5\) are different integers, and in \(\mathbb Z_3=\{0,1,2\}\) both are represented by the residue \(2\).

**1.10** Counterexample: on \(\{a,b,c\}\) let \(R\) be reflexive and symmetric with \(a\,R\,b\), \(b\,R\,c\), but not \(a\,R\,c\). Transitivity fails, so \(R\) is not an equivalence relation despite the two checked properties.

**1.11** \(3+4=7\notin\{1,2,3,4\}\); addition is not closed there, hence not a binary operation on that set.

**1.12** \(9+5=14\equiv\boxed{2}\pmod{12}\); \(9\cdot5=45=3\cdot12+9\equiv\boxed{9}\pmod{12}\).

**1.13** \(3+10=13\equiv\boxed{6}\pmod7\).

**1.14** Reflexive: \(a-a=0\) even. Symmetric: \(a-b\) even iff \(b-a\) even. Transitive: sum of two evens is even. Classes: \(\boxed{\text{evens and odds}}\).

**1.15** For any \(x\): \((g\circ f)(f^{-1}(g^{-1}(x)))=g(g^{-1}(x))=x\), and similarly in the other order, so \(f^{-1}\circ g^{-1}\) is the two-sided inverse of \(g\circ f\).

**1.16** Exactly \(\boxed{n}\) classes \([0],\ldots,[n-1]\); each is infinite: \([r]=\{r,r\pm n,r\pm2n,\ldots\}\).

**1.17** \(a-a=0\) even (reflexive); \(a-b\) even iff \(b-a=-(a-b)\) even (symmetric); \((a-b)+(b-c)=a-c\), sum of evens is even (transitive).

**1.18** Blocks \(\{1,2\},\{3,4\}\): \(x\sim y\) exactly when \(x,y\) are in the same block.

**1.19** Iterating from \(f(0)=0\): \(f(1)=1,\ldots,\boxed{f(5)=5}\); going backwards, \(f(-1)=-1\), so \(\boxed{f(-3)=-3}\).

**1.20** \(R\cap S\) is reflexive, symmetric, transitive because each property is inherited by intersecting. \(R\cup S\) need not be transitive: on \(\{a,b,c\}\), let \(R\) identify \(a,b\) and \(S\) identify \(b,c\) (plus reflexivity); then \(a\,(R\cup S)\,b\) and \(b\,(R\cup S)\,c\) but \(a\) is related to \(c\) by neither.
