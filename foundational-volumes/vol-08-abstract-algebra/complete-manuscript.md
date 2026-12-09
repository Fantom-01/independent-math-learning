# Abstract Algebra

**Volume 8 · Mathematics for Independent Learners**

## How to use this book

Abstract algebra studies sets equipped with operations and the laws those operations obey. A group has one operation with inverses; a ring has two operations linked by distributivity; a field additionally inverts every non-zero element. The same three questions recur at every level: *is it closed? which axioms hold, with what witnesses when they fail? and which maps respect the structure?*

The book begins with sets, functions, and equivalence relations, builds the arithmetic of \(\mathbb Z\) and \(\mathbb Z_n\), and only then names groups. That order matters: cosets are equivalence classes, \(\mathbb Z_n\) is a quotient, and normal subgroups are kernels — the first two chapters are the vocabulary for everything after.

### Prerequisites

Use sets, functions, relations, and proof technique from Volumes 4–5; matrices and complex numbers from Volume 5; elementary arithmetic and algebra from Volumes 1–3. Be comfortable with function notation, inverse functions, matrix multiplication, and the difference between an example and a general argument.

No prior abstract algebra is assumed. You do **not** need calculus for this volume.

### The route through the book

- **Chapters 1–2:** sets, functions, relations, equivalence classes, operations and closure; divisibility, the Euclidean algorithm, primes, modular arithmetic.
- **Chapters 3–5:** groups and their many examples; subgroups, cyclic groups, cosets, Lagrange's theorem (and its failing converse); homomorphisms, kernels, normal subgroups, quotient groups, the first isomorphism theorem.
- **Chapters 6–8:** permutations, parity, and the alternating group; group actions, orbits, stabilisers, Burnside's lemma, Cayley's theorem; direct products, finite abelian structure and Sylow's theorems (stated).
- **Chapters 9–11:** rings, domains, fields, characteristic, polynomial rings; ideals, quotient rings, maximal and prime ideals; polynomial roots, irreducibility over \(\mathbb Q\) (rational-root, Eisenstein, mod-\(p\) tests), unique factorisation.
- **Chapters 12–14:** field extensions, degree, minimal polynomials, \(\mathbb F_{p^n}\) (existence stated); finite fields \(\mathbb F_4,\mathbb F_8\), discrete logarithms, Hamming codes; applications: RSA, Diffie–Hellman (sketched), symmetry and crystallography, coding, algebraic complexity.
- **Chapters 15–16:** structure and classification themes (mini-classifications, invariants); synthesis: comparison table, proof-strategy guide, common-errors catalogue, labelled bridges to Galois and representation theory (toured, not developed).

### How to study

Read a worked example with a pencil. Before each step, ask: *which axiom, which definition, which stated theorem justifies this?* For a group or ring claim, check closure first, then each axiom with witnesses. For a map, verify operation preservation for all inputs from the formula — a single numeric check never proves a homomorphism.

Keep three discipline questions in view:

- **Equality or isomorphism?** \(G/N\) is a set of cosets; claims about it use \(\cong\), never \(=\) to \(G\) or \(H\).
- **Proved or stated?** Sylow's theorems, simplicity of \(A_n\) (\(n\ge5\)), finite abelian structure, existence/uniqueness of \(\mathbb F_{p^n}\), Gauss's lemma, and the crystallographic restriction are **stated, not proved** in this book and are labelled wherever used.
- **In which ring?** Irreducibility, roots, and inverses depend on the coefficient ring. Name it every time.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return.

For example, **4.R1** is a readiness check, **4.G1** is guided practice, and **4.12** is Independent Exercise 12 of Chapter 4. Multipart questions retain one label. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

Try a problem before reading its solution. Afterwards, reconstruct the reasoning without copying. A correct answer with unjustified steps is not equivalent to an explanation.

### Conventions

- Composition of functions and permutations is **right-to-left**: \((gh)(x)=g(h(x))\). Cycle notation lists images in order: \((1\,2\,3)\) sends \(1\mapsto2\), \(2\mapsto3\), \(3\mapsto1\).
- Additive notation (\(+\) with identity \(0\)) is used for abelian groups such as \(\mathbb Z_n\); multiplicative notation elsewhere. State which you are using.
- \(\mathbb Z_n\) means residues \(\{0,\ldots,n-1\}\) with operations mod \(n\); \(\mathbb Z_n^{\times}\) is its unit group. \(\mathbb F_p=\mathbb Z_p\) for prime \(p\); \(\mathbb F_{p^n}\) is *a* field with \(p^n\) elements (unique up to isomorphism, stated).
- Rings in this book have a unity \(1\ne0\) unless explicitly stated otherwise. Commutativity is stated when assumed; matrix rings are the standing non-commutative example.
- Left cosets are \(gH\); right cosets are \(Hg\). They coincide for all \(g\) exactly when \(H\) is normal — say which side you mean until then.
- Exact fractions, radicals, and finite-field expressions stay exact. Decimal approximations are labelled as such.

### Exact mathematics and computational checks

Finite examples (Cayley tables, \(S_n\) computations, \(\mathbb F_8\) power tables) are verified exactly, by hand steps and by the accompanying scripts. The scripts check group axioms for listed examples, element orders, coset counts, homomorphism properties on the stated finite sets, polynomial factorisations, and finite-field arithmetic. They do not prove general theorems, and they do not check the prose.

Several deep theorems are stated and used without proof, always labelled: Sylow's theorems, simplicity of \(A_n\) for \(n\ge5\), the structure of finite abelian groups, existence/uniqueness of \(\mathbb F_{p^n}\), Gauss's lemma, the shape of the classification of finite simple groups, and the crystallographic restriction. Their hypotheses are stated because applying them without those hypotheses produces false conclusions (for instance, a subgroup of order \(6\) in \(A_4\)).

### What this volume does—and does not—promise

The book gives a substantial first course in groups, rings, and fields: subgroups, quotients, actions, permutations, ideals, polynomial factorisation, field extensions, finite fields, and applications to cryptography and codes. It prepares for Galois theory, representation theory, and commutative algebra.

It does not prove Sylow's theorems, the simplicity of \(A_n\), the structure theorem for finite abelian groups, or the classification of finite simple groups; it does not develop Galois theory, representation theory, or cryptographic security proofs. Those are later subjects. The aim is independent reasoning: know what a calculation means, which axioms justify it, and how to check whether its answer solves the actual problem.


---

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



---

# 2. Integers: Divisibility, the GCD, Primes, and Modular Arithmetic

**Starting point:** Chapter 1; division with remainder from Volumes 1–2.

**Destination:** Use divisibility, the Euclidean algorithm, Bézout's identity, and modular inverses fluently — the arithmetic engine behind groups, RSA, and finite fields.

## Readiness check

- **2.R1:** Divide \(100\) by \(7\) with remainder.
- **2.R2:** List the positive divisors of \(12\).
- **2.R3:** Solve \(2x\equiv4\pmod6\) for \(x\in\{0,1,2,3,4,5\}\); how many solutions are there?

## 2.1 Divisibility and division with remainder

For integers \(a,b\) with \(b\ne0\), write \(a=bq+r\) with \(0\le r<|b|\): the **division algorithm**. The remainder \(r\) is unique. We say \(b\mid a\) ("\(b\) divides \(a\)") when \(r=0\), i.e. \(a=bq\) for some integer \(q\). Note \(b\mid a\) with \(a\ne0\) forces \(|b|\le|a|\), and every integer divides \(0\).

### Worked example: remainder of a negative number

Divide \(-17\) by \(5\): \(-17=(-4)\cdot5+3\), and \(0\le3<5\), so the remainder is \(\boxed{3}\), not \(-2\). The quotient is \(-4\). Keeping remainders in \(\{0,\ldots,|b|-1\}\) is what makes congruence classes well-defined.

## 2.2 The greatest common divisor and Euclid's algorithm

The **greatest common divisor** \(\gcd(a,b)\) is the largest positive integer dividing both \(a\) and \(b\) (with \(\gcd(a,0)=|a|\)). Euclid's algorithm repeatedly replaces \((a,b)\) by \((b,a\bmod b)\) until a remainder \(0\) appears; the last non-zero remainder is the gcd. It works because any common divisor of \(a\) and \(b\) also divides \(a-bq\).

### Worked example: \(\gcd(252,105)\)

\[
252=2\cdot105+42,\quad 105=2\cdot42+21,\quad 42=2\cdot21+0.
\]

Hence \(\gcd(252,105)=\boxed{21}\). Check: \(252=21\cdot12\) and \(105=21\cdot5\), and \(\gcd(12,5)=1\).

## 2.3 Bézout's identity and linear combinations

**Bézout's identity:** there exist integers \(u,v\) with

\[
ua+vb=\gcd(a,b).
\]

Read the Euclidean algorithm backwards to find \(u,v\) when needed. A direct consequence: \(a\) and \(b\) are **coprime** (\(\gcd=1\)) exactly when \(1\) is an integer linear combination of them.

### Worked example: inverting \(7\) mod \(11\)

We want \(7x\equiv1\pmod{11}\), i.e. integers \(x,y\) with \(7x+11y=1\). Back-substituting: \(11=1\cdot7+4\), \(7=1\cdot4+3\), \(4=1\cdot3+1\), so \(1=4-3=4-(7-4)=2\cdot4-7=2(11-7)-7=2\cdot11-3\cdot7\). Thus \(-3\cdot7\equiv1\pmod{11}\), and \(7^{-1}\equiv\boxed{8}\pmod{11}\) (indeed \(7\cdot8=56=5\cdot11+1\)). Since \(11\) is prime, every non-zero residue has an inverse mod \(11\).

## 2.4 Primes and unique factorisation

A **prime** is an integer \(p>1\) whose only positive divisors are \(1\) and \(p\). Euclid proved infinitely many primes exist. The **fundamental theorem of arithmetic** states that every integer \(>1\) factors into primes uniquely, up to order. Unique factorisation is what makes "the" gcd and "the" prime factorisation well-defined, and Chapter 11 will prove the polynomial analogue over \(\mathbb Q\).

A useful test: if \(p\) is prime and \(p\mid ab\), then \(p\mid a\) or \(p\mid b\) (**Euclid's lemma**). It follows from Bézout: if \(p\nmid a\), then \(\gcd(p,a)=1\), so \(up+va=1\) for some integers \(u,v\); multiplying by \(b\) gives \(b=upb+vab\), and \(p\) divides both terms on the right (the second because \(p\mid ab\)), so \(p\mid b\). Exercise 2.15 asks for the full proof.

## 2.5 Modular arithmetic and \(\mathbb Z_n\)

For \(n\ge1\), \(\mathbb Z_n=\{0,1,\ldots,n-1\}\) with addition and multiplication mod \(n\) is a **ring** (Chapter 9 verifies the axioms): closed, associative, commutative, with \(0\) and \(1\). Congruence is an equivalence relation (Chapter 1), so \(a+b\) and \(ab\) in \(\mathbb Z_n\) never depend on chosen representatives.

:::figure modular-clock
The residues mod \(12\) arranged as a clock. Addition is rotation; multiplication is rotation after scaling.
:::

## 2.6 Units mod \(n\) and Euler's theorem

The **units** of \(\mathbb Z_n\) are the residues coprime to \(n\): \(a\) has an inverse mod \(n\) exactly when \(\gcd(a,n)=1\). Their number is Euler's totient \(\varphi(n)\). **Euler's theorem:** if \(\gcd(a,n)=1\) then \(a^{\varphi(n)}\equiv1\pmod n\). When \(n=p\) is prime, \(\varphi(p)=p-1\), giving **Fermat's little theorem**: \(a^{p-1}\equiv1\pmod p\) for \(p\nmid a\), and \(a^p\equiv a\pmod p\) for all \(a\).

### Worked example: a large power mod \(11\)

Compute \(7^{2026}\bmod 11\). By Fermat, \(7^{10}\equiv1\). Since \(2026=202\cdot10+6\), \(7^{2026}\equiv7^6=117649\). Now \(117649\bmod11\): \(7^2=49\equiv5\), \(7^3\equiv35\equiv2\), \(7^6\equiv2^2=4\). So \(\boxed{4}\). Reducing the exponent first is the whole trick — and the seed of RSA (Chapter 14).

## 2.7 Solving linear congruences

\(ax\equiv b\pmod n\) has a solution exactly when \(\gcd(a,n)\mid b\); then there are exactly \(\gcd(a,n)\) solutions mod \(n\). The case \(b=0\) shows zero divisors (Chapter 9): \(2x\equiv0\pmod6\) has solutions \(x\equiv0,3\), so \(2\) is not cancellable mod \(6\).

## 2.8 Common mistakes

- Giving remainder \(-2\) for \(-17\bmod5\) (remainders are taken in \(\{0,\ldots,4\}\)).
- Claiming every non-zero residue mod \(n\) is invertible; only units are.
- Cancelling \(2\) mod \(6\): \(2\cdot1\equiv2\cdot4\) but \(1\not\equiv4\).
- Forgetting that a prime divisor of a product divides one factor — that is Euclid's lemma, and it needs primality.

## Guided practice

- **2.G1:** Find \(\gcd(1071,462)\) by Euclid's algorithm, with all steps.
- **2.G2:** Find \(5^{-1}\bmod 36\) using Bézout, and verify by multiplication.

## Chapter summary

Divisibility, the Euclidean algorithm, and Bézout's identity turn the integers into a computational playground with exact answers. Units mod \(n\) are the coprime residues; Euler's theorem reduces large powers. \(\mathbb Z_n\) is the first ring of the book and \(\mathbb Z_n^{\times}\) the first non-trivial group — both return in Chapter 3.

## Independent exercises

### A. Fluency

- **2.01:** Divide \(-17\) by \(5\) with remainder in \(\{0,\ldots,4\}\).
- **2.02:** Compute \(\gcd(252,105)\).
- **2.03:** Find integers \(u,v\) with \(7u+11v=1\).
- **2.04:** Compute \(7^{2026}\bmod 11\).
- **2.05:** List the units of \(\mathbb Z_{12}\) and verify there are \(\varphi(12)=4\) of them.
- **2.06:** Solve \(2x\equiv4\pmod6\) in \(\mathbb Z_6\); count the solutions.

### B. Understanding

- **2.07:** Why does Euclid's algorithm terminate?
- **2.08:** Explain why \(a^{\varphi(n)}\equiv1\pmod n\) needs \(\gcd(a,n)=1\), with a counterexample when it fails.
- **2.09:** A learner finds \(3^{-1}\bmod{12}\) by solving \(3x\equiv1\pmod{12}\). Show no solution exists and explain via Bézout.

### C. Error analysis

- **2.10:** A learner cancels \(2\) from \(2\cdot1\equiv2\cdot4\pmod6\) to get \(1\equiv4\). Identify the false step.
- **2.11:** A learner gives the remainder of \(-17\) divided by \(5\) as \(-2\). Correct it and state the convention violated.

### D. Applications

- **2.12:** A clock shows \(9\); what time is it \(100\) hours later? Compute mod \(12\).
- **2.13:** Check digit idea: a code requires \(x\equiv3\pmod{11}\) and \(x\equiv2\pmod5\). Find the smallest positive \(x\) (hint: list \(x=3,14,25,\ldots\) and check each mod \(5\)).
- **2.14:** Using Fermat, prove \(a^{11}\equiv a\pmod{11}\) for every integer \(a\) when \(a\equiv0\) is handled separately.

### E. Transfer and review

- **2.15:** Prove Euclid's lemma: if \(p\) prime, \(p\mid ab\), \(p\nmid a\), then \(p\mid b\).
- **2.16:** Show there are exactly \(\gcd(a,n)\) solutions to \(ax\equiv0\pmod n\).
- **2.17:** Factor \(360\) into primes and compute \(\varphi(360)\) from \(360=2^3\cdot3^2\cdot5\).
- **2.18:** Prove \(100\) has remainder \(1\) mod \(9\) using \(10\equiv1\pmod9\); state the general digit-sum rule it implies.
- **2.19:** Find \(\gcd(1071,462)\) and integers \(u,v\) with \(1071u+462v=\gcd\).

### F. Optional challenge

- **2.20:** Wilson's theorem (no proof required, verify for \(p=5,7\)): \((p-1)!\equiv-1\pmod p\). Check \(p=7\) by computing \(6!\bmod7\) stepwise.



---

# 3. Groups: Axioms and a Zoo of Examples

**Starting point:** Chapters 1–2; matrices and complex numbers from Volume 5.

**Destination:** Verify the group axioms explicitly for the standard examples, distinguish abelian from non-abelian, and read a Cayley table.

## Readiness check

- **3.R1:** In \(\mathbb Z_7\) under addition, what is the inverse of \(5\)?
- **3.R2:** For \(A=\begin{pmatrix}1&2\\0&1\end{pmatrix}\), compute \(A^2\).
- **3.R3:** Is multiplication mod \(6\) a group operation on \(\mathbb Z_6\)? Name one axiom that fails.

## 3.1 The group axioms

A **group** is a non-empty set \(G\) with a binary operation \(\cdot\) (written \(ab\) when no confusion arises) satisfying:

1. **Closure:** \(ab\in G\) for all \(a,b\in G\) (built into "binary operation on \(G\)").
2. **Associativity:** \((ab)c=a(bc)\) for all \(a,b,c\in G\).
3. **Identity:** there exists \(e\in G\) with \(ea=ae=a\) for all \(a\in G\).
4. **Inverses:** for each \(a\in G\) there exists \(a^{-1}\in G\) with \(aa^{-1}=a^{-1}a=e\).

**Proposition (proved or derived).** The identity and inverses are unique. Proof: if \(e,e'\) are identities, \(e=ee'=e'\); if \(a^{-1},a'\) are inverses, \(a^{-1}=a^{-1}(aa')=(a^{-1}a)a'=a'\). Uniqueness arguments like this — insert the identity, regroup — recur throughout the book.

A group is **abelian** (commutative) when \(ab=ba\) for all \(a,b\), and **non-abelian** otherwise. The **order** \(|G|\) is the number of elements (possibly infinite).

### Worked example: \((\mathbb Z,+)\) is a group

Closure and associativity are inherited from integer arithmetic. Identity: \(0\). Inverse of \(n\): \(-n\). Commutative, so abelian. The **trivial group** \(\{e\}\) with \(e\cdot e=e\) is a group — the boundary case every definition must accommodate.

## 3.2 Additive notation and \(\mathbb Z\) versus \(\mathbb Z_n\)

When a group is abelian and familiar, write the operation as \(+\) and the identity as \(0\), inverses as \(-a\). Thus \((\mathbb Z_n,+)\): identity \(0\), inverse of \(a\) is \(n-a\) (for \(a\ne0\)). Addition mod \(n\) is associative because remainder-taking respects representatives. Every \(\mathbb Z_n\) is abelian — a fact that will *fail* for multiplication mod \(n\), where inverses may not exist.

:::figure cayley-z4
The Cayley table of \((\mathbb Z_4,+)\). Each row and column contains every element exactly once (a Latin square) — a necessary feature of any finite group table, used as a quick check.
:::

A **Cayley table** lists \(ab\) for every pair in row-then-column order. For a group, each symbol appears exactly once in every row and column; a repeated symbol in a row proves the operation is not a group operation (inverses would be violated).

## 3.3 Units: multiplicative groups

For a commutative ring \(R\), the units \(R^{\times}\) under multiplication form an abelian group (Chapter 9). Examples:

- \(\mathbb Q^{\times}=\mathbb Q\setminus\{0\}\) under multiplication: identity \(1\), inverse of \(a\) is \(1/a\).
- \(\mathbb Z_6^{\times}=\{1,5\}\): \(5\cdot5=25\equiv1\). Here \(2,3,4\) are *not* units — no inverse mod \(6\) exists (they share a factor with \(6\)).
- \(\mathbb Z_p^{\times}\) for prime \(p\): every non-zero residue is a unit (Bézout, Chapter 2), so \(\mathbb Z_p^{\times}\) has \(p-1\) elements.

### Worked example: \((\mathbb Z_6^{\times},\cdot)\)

Elements \(\{1,5\}\). Table: \(1\cdot1=1\), \(1\cdot5=5\), \(5\cdot1=5\), \(5\cdot5=25\equiv1\pmod6\). Identity \(1\); \(5\) is its own inverse. Order \(2\), abelian. Note the carrier set is a *subset* of \(\mathbb Z_6\) — a group need not be the whole ambient set.

## 3.4 Permutation groups \(S_n\)

Let \(S_n\) be the set of bijections \(\{1,\ldots,n\}\to\{1,\ldots,n\}\) under composition. \(|S_n|=n!\). Identity: the identity map. Inverses: inverse functions. Associativity: inherited from function composition. For \(n\ge3\), \(S_n\) is **non-abelian**: in \(S_3\), with the convention that maps compose right-to-left, \((12)(23)=(123)\) while \((23)(12)=(132)\). Chapter 6 develops cycle notation in full; the point here is that composition order matters.

## 3.5 The dihedral group \(D_4\)

The symmetries of a square form a group \(D_4\) of order \(8\): rotations \(1,r,r^2,r^3\) and reflections \(s,rs,r^2s,r^3s\), where \(r\) is a quarter-turn and \(s\) a flip. Relations: \(r^4=1\), \(s^2=1\), \(srs=r^{-1}\). Non-commutativity is visible: rotating then flipping a marked square differs from flipping then rotating. Dihedral groups \(D_n\) (order \(2n\)) generalise this to regular \(n\)-gons.

:::figure dihedral-square
The square's symmetry group. A rotation followed by a reflection is not a reflection followed by a rotation — geometry forces non-commutativity.
:::

## 3.6 Matrix groups and roots of unity

- **\(GL_2(\mathbb R)\):** invertible \(2\times2\) real matrices under multiplication. Identity \(I\); inverse \(A^{-1}\) exists exactly when \(\det A\ne0\). Non-abelian. Subgroups include rotation matrices \(SO(2)\) (abelian) and shear matrices.
- **Roots of unity:** for fixed \(n\), the complex \(n\)-th roots of unity \(\{e^{2\pi i k/n}:k=0,\ldots,n-1\}\) under multiplication form a cyclic group of order \(n\), isomorphic (Chapter 5) to \(\mathbb Z_n\) under addition. The isomorphism sends \(e^{2\pi i/n}\) to \(1\).

### Worked example: a non-group, checked axiom by axiom

Is \((\mathbb Z,+)\) with operation \(a*b=a+b+1\) a group? Closure yes. Associativity: \((a*b)*c=(a+b+1)+c+1=a+b+c+2=a*(b*c)\). Identity: need \(a*e=a+e+1=a\), so \(e=-1\); check \((-1)*a=a\): yes. Inverse of \(a\): need \(a*b=a+b+1=-1\), so \(b=-a-2\). Verdict: a group — isomorphic to \((\mathbb Z,+)\) via \(a\mapsto a+1\). The lesson: verify axioms, do not pattern-match. The identity of a group need not look like \(0\) or \(1\).

## 3.7 Common mistakes

- Checking closure and inverses but forgetting associativity.
- Assuming the identity must be \(0\) or \(1\) (see the worked example).
- Assuming every non-zero element of \(\mathbb Z_n\) has a multiplicative inverse (only units do).
- Writing \(ab=ba\) by habit for permutations or matrices.
- Calling a finite table a group without checking a repeated symbol in some row.

## Guided practice

- **3.G1:** Verify \((\mathbb Z_5^{\times},\cdot)\) is a group by listing inverses; state its order.
- **3.G2:** In \(D_4\) with \(r^4=1\), \(s^2=1\), \(sr=r^{-1}s\), compute \((rs)(r^2s)\) and simplify to a rotation or reflection.

## Chapter summary

A group is closure, associativity, identity, and inverses — each checked explicitly. \(\mathbb Z_n\) under addition and \(\mathbb Z_n^{\times}\) under multiplication are different groups on different sets. \(S_n\), \(D_n\), and \(GL_n\) supply the non-abelian examples. Cayley tables give a finite verification tool and a quick falsification test.

## Independent exercises

### A. Fluency

- **3.01:** In \((\mathbb Z_7,+)\), find the additive inverse of \(5\) and of \(0\).
- **3.02:** Compute \(A^2\) for \(A=\begin{pmatrix}1&2\\0&1\end{pmatrix}\).
- **3.03:** Show multiplication mod \(6\) fails a group axiom on all of \(\mathbb Z_6\); name the axiom and a witness.
- **3.04:** List \(\mathbb Z_8^{\times}\), \(|\mathbb Z_8^{\times}|=\varphi(8)\), and each element's inverse.
- **3.05:** In \(S_3\) (right-to-left composition), compute \((12)(23)\) and \((23)(12)\) in cycle notation.
- **3.06:** Write the Cayley table of \((\mathbb Z_3,+)\).

### B. Understanding

- **3.07:** Prove the identity element of a group is unique.
- **3.08:** Explain why \((\mathbb Q_{\ge0},+)\) is not a group although it is closed and associative with identity \(0\).
- **3.09:** A learner says "\(5\) has no inverse mod \(6\), so \(\mathbb Z_6\) under multiplication is nearly a group." Explain why "nearly" is not counted: what exactly fails?

### C. Error analysis

- **3.10:** A learner verifies closure, identity, and inverses for odd integers under addition and declares a group. Find the failing axiom.
- **3.11:** A learner computes \((12)(23)=(23)(12)\) "since multiplication commutes". Disprove by computing both products.

### D. Applications

- **3.12:** A combination lock advances residues mod \(10\) by clicking. Starting at \(7\), apply \(+4\) three times; give the final residue.
- **3.13:** Symmetries of an equilateral triangle: list the six elements of \(D_3\cong S_3\) by description (rotations and reflections).
- **3.14:** The 4th roots of unity \(\{1,i,-1,-i\}\): multiply \(i\cdot(-1)\) and \((-i)\cdot(-i)\); find the group identity and \(i^{-1}\).

### E. Transfer and review

- **3.15:** Prove inverses are unique in a group.
- **3.16:** Show \((\mathbb Z,+)\) with \(a*b=a+b+1\) is a group; find identity and inverse of \(a\) in terms of \(a\).
- **3.17:** Show \(GL_2(\mathbb R)\) is non-abelian by exhibiting two invertible matrices with \(AB\ne BA\).
- **3.18:** Determine whether \((\{1,-1\},\cdot)\) in \(\mathbb R\) is a group; verify or refute axiom by axiom.
- **3.19:** In \(D_4\), using \(srs=r^{-1}\), compute \(s\,r\,s\,r\) and simplify.

### F. Optional challenge

- **3.20:** A finite operation table has a repeated entry in some row. Prove it cannot be a group table. (Hint: cancellation from inverses.)



---

# 4. Subgroups, Cyclic Groups, Cosets, and Lagrange's Theorem

**Starting point:** Chapter 3.

**Destination:** Test subgroups with the one-step criterion, compute element orders and generated subgroups, partition a group into cosets, and state Lagrange's theorem together with its failing converse.

## Readiness check

- **4.R1:** In \(\mathbb Z_{12}\), list the subgroup generated by \(4\).
- **4.R2:** What is the order of \(2\) in \((\mathbb Z_6,+)\)?
- **4.R3:** Is \(\{0,2,4\}\subseteq\mathbb Z_6\) a subgroup under addition? Justify with the one-step test.

## 4.1 Subgroups and the one-step test

A subset \(H\subseteq G\) is a **subgroup** when \(H\) with the restricted operation is itself a group. Every group has at least two subgroups: the trivial group \(\{e\}\) and \(G\) itself.

**One-step test (proved or derived).** Non-empty \(H\subseteq G\) is a subgroup exactly when \(ab^{-1}\in H\) for all \(a,b\in H\). Proof sketch: taking \(a=b\) gives \(e\in H\); taking \(a=e\) gives inverses; then \(ab=a(b^{-1})^{-1}\in H\) gives closure. Associativity is inherited. This test replaces three axiom checks with one — but non-emptiness must be stated.

### Worked example: evens in \(\mathbb Z\)

\(H=\{2k:k\in\mathbb Z\}\subseteq(\mathbb Z,+)\). Non-empty (\(0\in H\)). For \(a,b\in H\), \(a-b\) is even, so \(a+(-b)\in H\). Hence \(H\) is a subgroup. By contrast \(\{1,3,5,\ldots\}\) (odds) fails instantly: \(1+(-1)=0\notin H\), and indeed odds are not closed under addition.

## 4.2 Generated subgroups and cyclic groups

The **subgroup generated** by a set \(S\), written \(\langle S\rangle\), is the smallest subgroup containing \(S\): all products of elements of \(S^{\pm1}\). For one element, \(\langle a\rangle=\{a^k:k\in\mathbb Z\}\). A group (or subgroup) generated by one element is **cyclic**. Finite cyclic groups are exactly \(\mathbb Z_n\) up to isomorphism (Chapter 5); every subgroup of a cyclic group is cyclic.

The **order** of \(a\), written \(|a|\) or \(\operatorname{ord}(a)\), is the smallest positive \(k\) with \(a^k=e\) if it exists, else infinite. In a finite group every element has finite order.

### Worked example: orders in \(\mathbb Z_{12}\)

\(\langle4\rangle=\{0,4,8\}\), order of \(4\) is \(3\). \(\langle6\rangle=\{0,6\}\), order \(2\). \(\langle5\rangle=\{0,5,10,3,8,1,7,2,11,4,9,6\}=\mathbb Z_{12}\): \(5\) generates the whole group, order \(12\), because \(\gcd(5,12)=1\). In \(\mathbb Z_n\), \(a\) has order \(n/\gcd(a,n)\).

:::figure subgroup-lattice-z12
Subgroups of \(\mathbb Z_{12}\) by inclusion. There is exactly one subgroup of each order dividing \(12\) — a special feature of cyclic groups, false in general (next sections).
:::

## 4.3 Cosets: left and right

Let \(H\le G\). For \(g\in G\), the **left coset** is \(gH=\{gh:h\in H\}\); the **right coset** is \(Hg=\{hg:h\in H\}\). Left cosets partition \(G\): every element lies in exactly one, all have the same cardinality as \(H\) (bijection \(h\mapsto gh\)), and two left cosets are equal or disjoint. The number of left cosets — necessarily equal to the number of right cosets — is the **index** \([G:H]\).

:::figure coset-partition
Cosets tile the group. G = Z₄ with H = ⟨2⟩ = {0,2}: cosets {0,2} and {1,3}, each of size |H| = 2, index 2.
:::

When \(H\) is normal (Chapter 5), \(gH=Hg\) for all \(g\) and the distinction collapses. Until then, **state which side** you mean; left and right cosets can genuinely differ (Exercise 4.17).

## 4.4 Lagrange's theorem

**Theorem (proved or derived).** If \(H\le G\) with \(G\) finite, then \(|H|\) divides \(|G|\). Proof: the cosets partition \(G\) into blocks of size \(|H|\), so \([G:H]\cdot|H|=|G|\).

**Corollary.** The order of every element divides \(|G|\), since \(\langle a\rangle\) is a subgroup. For example, no element of \(S_3\) has order \(6\): such an element would generate all of \(S_3\), but cyclic groups are abelian (Chapter 4, Exercise 4.18) while \(S_3\) is not. Corollaries like this are the workhorse divisibility tests of Chapter 8.

## 4.5 The converse of Lagrange fails

Order dividing \(|G|\) does **not** guarantee a subgroup of that order. Counterexample: \(A_4\), the alternating group of order \(12\) (Chapter 6), has **no subgroup of order \(6\)**. Proof by contradiction (readable now, details in Chapter 6): such an \(H\) would have index \(2\), hence be normal, hence a union of conjugacy classes; but the conjugacy classes of \(A_4\) have sizes \(1,3,4,4\), and no union containing the identity has size \(6\). This is the standard warning: Lagrange gives necessary conditions, not sufficient ones. Sylow's theorems (Chapter 8, stated) give existence for prime-power orders only.

Boundary cases: a group of **prime order \(p\)** is cyclic (any non-identity element generates it, since its order divides \(p\) and exceeds \(1\)). Groups of order \(4\) are either \(\mathbb Z_4\) or \(\mathbb Z_2\times\mathbb Z_2\) (Chapter 15 classifies them).

## 4.6 Common mistakes

- Testing subgroup by closure alone (inverses also needed; see odds example).
- Forgetting to check non-emptiness in the one-step test.
- Assuming a subgroup of order \(d\) exists whenever \(d\mid|G|\) (false: \(A_4\), order \(6\)).
- Confusing left cosets \(gH\) with right cosets \(Hg\) without normality.
- Writing \(a^k=e\) implies \(k\) is *the* order — any multiple works; the order is the smallest positive one.

## Guided practice

- **4.G1:** Use the one-step test to show \(3\mathbb Z=\{3k\}\) is a subgroup of \((\mathbb Z,+)\).
- **4.G2:** In \(\mathbb Z_{12}\), find \(\operatorname{ord}(6)\), \(\operatorname{ord}(4)\), \(\operatorname{ord}(5)\), and \(\langle2\rangle\).

## Chapter summary

The one-step test characterises subgroups. Element orders and generated subgroups organise cyclic structure. Cosets partition \(G\) into equal blocks, proving Lagrange's theorem: subgroup order and element order divide group order. The converse fails (\(A_4\) has no subgroup of order \(6\)) — order conditions are necessary, not sufficient.

## Independent exercises

### A. Fluency

- **4.01:** List \(\langle3\rangle\) in \(\mathbb Z_{12}\) and its order.
- **4.02:** Find \(\operatorname{ord}(2)\) in \((\mathbb Z_6,+)\).
- **4.03:** Is \(\{0,2,4\}\subseteq\mathbb Z_6\) a subgroup under addition? Use the one-step test.
- **4.04:** List the left cosets of \(H=\{0,3\}\le(\mathbb Z_6,+)\).
- **4.05:** In \(\mathbb Z_8^{\times}=\{1,3,5,7\}\), find \(\operatorname{ord}(3)\) under multiplication.
- **4.06:** State Lagrange's theorem and the number of left cosets of an order-\(4\) subgroup of a group of order \(20\).

### B. Understanding

- **4.07:** Explain why every subgroup of a finite group has order dividing \(|G|\) in one sentence about equal blocks.
- **4.08:** Why must a group of prime order \(p\) be cyclic?
- **4.09:** A learner claims a group of order \(12\) must have a subgroup of order \(6\) "by Lagrange". Correct the claim with the \(A_4\) fact.

### C. Error analysis

- **4.10:** A learner tests odds in \(\mathbb Z\) for subgroup and checks only closure under addition. Expose the error twice: closure also fails, and inverses fail.
- **4.11:** A learner says "\(a^6=e\) in \(S_3\) means \(a\) has order \(6\)." Correct using \((123)\).

### D. Applications

- **4.12:** Cosets in \(\mathbb Z_{12}\): with \(H=\langle4\rangle=\{0,4,8\}\), list all cosets and the index.
- **4.13:** Element order test: can \((\mathbb Z_{12},+)\) have an element of order \(5\)? Of order \(4\)? Justify by Lagrange.
- **4.14:** In \(S_3\), list all subgroups and their orders; verify each divides \(6\).

### E. Transfer and review

- **4.15:** Prove: \(H\le G\) iff \(H\) non-empty and \(ab^{-1}\in H\) for all \(a,b\in H\).
- **4.16:** Show every subgroup of \((\mathbb Z,+)\) has the form \(d\mathbb Z=d\langle1\rangle\) for some \(d\ge0\). (Sketch: take least positive element.)
- **4.17:** In \(S_3\), let \(H=\{e,(12)\}\). Compute \( (13)H\) and \(H(13)\); are they equal?
- **4.18:** Prove \(\langle a\rangle\) is cyclic and abelian, and that \(a^k=e\) for \(k=\operatorname{ord}(a)\).
- **4.19:** Find all subgroups of \((\mathbb Z_8,+)\) by order, matching the cyclic pattern.

### F. Optional challenge

- **4.20:** Show a cyclic group of order \(n\) has exactly one subgroup of order \(d\) for each \(d\mid n\). (Hint: unique subgroup generated by multiples.)



---

# 5. Homomorphisms, Kernels, Normal Subgroups, and Quotient Groups

**Starting point:** Chapters 3–4.

**Destination:** Verify that a map preserves the operation before calling it a homomorphism; compute kernel and image; form \(G/N\) and apply the first isomorphism theorem.

## Readiness check

- **5.R1:** For \(\varphi:\mathbb Z\to\mathbb Z_6\), \(\varphi(a)=a\bmod6\), verify \(\varphi(2+3)=\varphi(2)+\varphi(3)\).
- **5.R2:** In \(\mathbb Z_6\), what is \(2+6\mathbb Z\) as a coset \(2+H\) for \(H=\{0,2,4\}\) under addition?
- **5.R3:** Give an example of a map \(\mathbb Z\to\mathbb Z\), \(x\mapsto x+1\), and say which homomorphism equation it violates.

## 5.1 Homomorphisms

A map \(\varphi:G\to H\) between groups is a **homomorphism** when

\[
\varphi(ab)=\varphi(a)\varphi(b)\qquad\text{for all }a,b\in G.
\]

The equation must be verified for all pairs (or proved from a formula), never sampled at one pair and assumed. Immediate consequences (proved or derived): \(\varphi(e_G)=e_H\); \(\varphi(a^{-1})=\varphi(a)^{-1}\); \(\varphi(a^n)=\varphi(a)^n\). Injective homomorphisms are **monomorphisms**, surjective ones **epimorphisms**, bijective ones **isomorphisms** — and groups related by an isomorphism are the *same up to renaming*, never literally equal unless their sets are (Chapter 16 returns to this distinction).

### Worked example: reduction mod \(n\) is a homomorphism

\(\varphi:\mathbb Z\to\mathbb Z_n\), \(\varphi(a)=a\bmod n\). For all \(a,b\): \((a+b)\bmod n=(a\bmod n+b\bmod n)\bmod n\), which is exactly \(\varphi(a+b)=\varphi(a)+\varphi(b)\) in additive notation. The check uses the defining property of remainders, not a numeric sample.

By contrast \(\psi(x)=x+1\) on \(\mathbb Z\) fails: \(\psi(2+3)=6\) but \(\psi(2)+\psi(3)=3+4=7\). One counterexample suffices to refute; proof requires all pairs.

## 5.2 Kernel and image

The **kernel** is \(\ker\varphi=\{a\in G:\varphi(a)=e_H\}\). The **image** \(\operatorname{im}\varphi=\varphi(G)\) is a subgroup of \(H\). \(\varphi\) is injective exactly when \(\ker\varphi=\{e\}\). The kernel is always a **normal subgroup** (next section) — this is why only normal subgroups appear as quotients.

### Worked example: \(\exp\) and \(\log\) as homomorphisms (with a domain warning)

\(\exp:(\mathbb R,+)\to(\mathbb R_{>0},\cdot)\), \(x\mapsto e^x\), is an isomorphism: \(e^{x+y}=e^xe^y\), bijective with inverse \(\log\). Note both operations, both sets, are part of the statement. The map \(x\mapsto e^x\) into all of \(\mathbb R\) under multiplication is still a homomorphism but not surjective — the codomain matters again.

## 5.3 Normal subgroups and quotient groups

\(N\le G\) is **normal**, written \(N\triangleleft G\), when \(gNg^{-1}=N\) for all \(g\in G\), equivalently \(gN=Ng\) for all \(g\) (left cosets equal right cosets), equivalently \(gag^{-1}\in N\) whenever \(a\in N\). Abelian groups have every subgroup normal; \(S_3\) does not: \(\langle(12)\rangle\) is not normal (Exercise 5.18).

For \(N\triangleleft G\), the quotient group \(G/N\) is the set of cosets \(gN\) with operation \((aN)(bN)=(ab)N\). Normality is exactly what makes this well-defined: changing representatives \(a\mapsto an_1\), \(b\mapsto bn_2\) gives \(an_1bn_2N=ab(b^{-1}n_1b)n_2N=abN\) since \(b^{-1}n_1b\in N\).

:::figure quotient-map
The projection \(G\to G/N\). Fibres are cosets; the kernel is \(N\).
:::

### Worked example: \(\mathbb Z/3\mathbb Z\cong\mathbb Z_3\)

\(N=3\mathbb Z\triangleleft(\mathbb Z,+)\) (abelian). Cosets are the remainder classes \([0],[1],[2]\), and \(G/N\) is the group we called \(\mathbb Z_3\). The quotient construction *produces* \(\mathbb Z_n\) rather than assuming it. Isomorphism is not equality: \(\mathbb Z/3\mathbb Z\) and \(\mathbb Z_3\) are different sets with the same structure.

## 5.4 The first isomorphism theorem

**Theorem (proved or derived).** If \(\varphi:G\to H\) is a homomorphism, then \(G/\ker\varphi\cong\operatorname{im}\varphi\), via \(a\ker\varphi\mapsto\varphi(a)\).

### Worked example: \(\mathbb Z_6/\langle2\rangle\) computed two ways

Let \(G=(\mathbb Z_6,+)\), \(H=\langle2\rangle=\{0,2,4\}\), index \(2\), normal (abelian). \(G/H\) has two cosets \(\{0,2,4\},\{1,3,5\}\): order \(2\), so \(G/H\cong\mathbb Z_2\) (the unique group of order \(2\)). Via the theorem: the parity map \(\varphi:\mathbb Z_6\to\mathbb Z_2\) has kernel \(H\) and image all of \(\mathbb Z_2\). Agreement of the two computations is the consistency check of this chapter.

## 5.5 Automorphisms

An **automorphism** is an isomorphism \(G\to G\). The automorphisms form a group \(\operatorname{Aut}(G)\) under composition. For \(\mathbb Z_n\), automorphisms multiply by units: \(x\mapsto ux\) with \(\gcd(u,n)=1\).

## 5.6 Common mistakes

- Declaring a map a homomorphism after checking one pair.
- Confusing \(\ker\varphi=\{e\}\) (injectivity criterion) with surjectivity.
- Forming \(G/N\) for a non-normal \(N\) — coset multiplication is then not well-defined.
- Writing \(G/N=G\) or \(G/N\cong G\) interchangeably: isomorphism is not equality.
- Forgetting left-versus-right cosets when testing normality in non-abelian groups.

## Guided practice

- **5.G1:** Show \(\varphi:\mathbb Z\to\mathbb Z\), \(\varphi(a)=2a\), is a homomorphism with kernel \(\{0\}\); is it surjective?
- **5.G2:** For \(\varphi:\mathbb Z_6\to\mathbb Z_2\) (parity), compute kernel and image, and state the induced isomorphism.

## Chapter summary

A homomorphism must preserve the operation for every pair. Kernel \(\{e\}\) means injective; the kernel is always normal; only normal subgroups yield quotient groups. The first isomorphism theorem identifies \(G/\ker\varphi\) with \(\operatorname{im}\varphi\) — the counting and classification engine for the rest of the book.

## Independent exercises

### A. Fluency

- **5.01:** Verify \(\varphi(a)=a\bmod6:\mathbb Z\to\mathbb Z_6\) is a homomorphism; give its kernel.
- **5.02:** For \(\varphi(x)=x+1\) on \(\mathbb Z\), find \(a,b\) with \(\varphi(a+b)\ne\varphi(a)+\varphi(b)\).
- **5.03:** Compute \(\ker\) and \(\operatorname{im}\) of parity \(\mathbb Z_6\to\mathbb Z_2\).
- **5.04:** Is \(H=\langle(12)\rangle\le S_3\) normal? Test \(gHg^{-1}\) for \(g=(13)\).
- **5.05:** List the cosets of \(N=\{0,2,4\}\le\mathbb Z_6\) and the operation table of \(\mathbb Z_6/N\).
- **5.06:** Show \(\varphi:\mathbb Z\to\mathbb Z\), \(\varphi(a)=2a\), has kernel \(\{0\}\) but is not surjective.

### B. Understanding

- **5.07:** Prove \(\varphi(e_G)=e_H\) for any homomorphism.
- **5.08:** Explain in two sentences why kernels are normal.
- **5.09:** A learner writes \(G/N=G\). Correct the statement and the distinction between equality and isomorphism.

### C. Error analysis

- **5.10:** A learner checks \(\varphi(1+1)=\varphi(1)+\varphi(1)\) for \(\varphi(x)=x+1\) (true) and declares a homomorphism. Refute with a counterexample pair.
- **5.11:** A learner forms \(S_3/\langle(12)\rangle\). Explain why the quotient group operation is not well-defined there.

### D. Applications

- **5.12:** Reduction mod \(5\): compute \(\varphi(7),\varphi(-3)\) for \(\varphi:\mathbb Z\to\mathbb Z_5\) and verify \(\varphi(7\cdot(-3))=\varphi(7)\varphi(-3)\) multiplicatively mod \(5\) (note: statement uses multiplication in \(\mathbb Z_5\)).
- **5.13:** The determinant \(\det:GL_2(\mathbb R)\to\mathbb R^{\times}\) is a homomorphism. Compute \(\det(AB)\) for \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), \(B=\begin{pmatrix}2&0\\0&1\end{pmatrix}\), and \(\det A\cdot\det B\).
- **5.14:** Parity as a homomorphism \(S_n\to\{\pm1\}\) is used in Chapter 6; state its kernel by name.

### E. Transfer and review

- **5.15:** Prove \(\varphi(a^{-1})=\varphi(a)^{-1}\).
- **5.16:** Prove: \(\varphi\) injective iff \(\ker\varphi=\{e\}\).
- **5.17:** Compute \(\mathbb Z_6/\{0,2,4\}\) abstractly via the first isomorphism theorem using parity.
- **5.18:** Show \(\langle(12)\rangle\) is not normal in \(S_3\): conjugate its generator by \((13)\).
- **5.19:** Give an automorphism of \((\mathbb Z,+)\) other than the identity and prove it is one.

### F. Optional challenge

- **5.20:** Show \(\operatorname{Aut}(\mathbb Z_n)\) corresponds to units mod \(n\): \(\operatorname{Aut}(\mathbb Z_n)\cong\mathbb Z_n^{\times}\). (Hint: an automorphism is determined by the image of \(1\).)



---

# 6. Permutations: Cycle Notation, Parity, and the Alternating Group

**Starting point:** Chapters 3 and 5.

**Destination:** Decompose permutations into disjoint cycles, compute orders and parity, use \(A_n\) as a kernel, and state (not prove) the simplicity of \(A_n\) for \(n\ge5\).

## Readiness check

- **6.R1:** Write the bijection \(1\mapsto2,2\mapsto3,3\mapsto1\) on \(\{1,2,3\}\) in cycle notation.
- **6.R2:** Is \((12)\) an even or odd permutation? Write it as a product of transpositions.
- **6.R3:** Compute \((123)(145)\) in \(S_5\) (right-to-left composition), tracking each element.

## 6.1 Cycle notation and decomposition

Every permutation decomposes uniquely (up to order of factors) as a product of **disjoint cycles**: \((1\,2\,3)(4\,5)\) means \(1\to2\to3\to1\) and \(4\to5\to4\), fixing everything else. Disjoint cycles commute. The identity is the empty product (or all \(1\)-cycles). A cycle \((a_1\,\ldots\,a_k)\) is a product of \(k-1\) transpositions: \((a_1a_k)\cdots(a_1a_2)\) — check the order carefully with right-to-left composition.

:::figure permutation-cycle
Disjoint cycles drawn as rings. Each element has exactly one outgoing and one incoming arrow.
:::

### Worked example: order from cycle lengths

The order of a permutation is the least common multiple of its cycle lengths. \((123)(45)\) has cycles of lengths \(3\) and \(2\), so its order is \(\operatorname{lcm}(3,2)=6\): the cube is \((45)\ne e\), the sixth power is \(e\), and no smaller positive power is \(e\). This formula makes orders in \(S_n\) computable at sight.

## 6.2 Sign, parity, and \(A_n\)

The **sign** of a permutation is \(+1\) if it is a product of an even number of transpositions, \(-1\) if odd. Well-definedness (no permutation is both) is a theorem proved by counting inversions mod \(2\); we use it as established and verify the consequences we need. Even permutations form the **alternating group** \(A_n\), the kernel of the sign homomorphism \(\operatorname{sgn}:S_n\to\{\pm1\}\), so \(A_n\triangleleft S_n\) (Chapter 5) and \([S_n:A_n]=2\), \(|A_n|=n!/2\).

:::figure parity
Parity splits \(S_n\) into two halves. Multiplying by a transposition swaps sides.
:::

### Worked example: parity from cycle lengths

A \(k\)-cycle has sign \((-1)^{k-1}\). Hence \((123)\) is even (a \(3\)-cycle: two transpositions), \((12)(34)\) is even (two transpositions), \((12345)\) is even (four transpositions), and a single transposition is odd. In \(S_3\): even permutations are \(e,(123),(132)\); odd are the three transpositions.

## 6.3 Conjugacy in \(S_n\)

Two permutations are **conjugate** in \(S_n\) (same cycle type) exactly when they have the same cycle lengths. Conjugation by \(\tau\) relabels: \(\tau\sigma\tau^{-1}\) is \(\sigma\) with every entry replaced by its image under \(\tau\). In \(A_n\), conjugacy classes can split: a \(S_n\)-class inside \(A_n\) either stays whole or splits in two, depending on whether the cycle lengths are distinct odd numbers. The sizes of these classes are used in Chapter 4's counterexample.

### Worked example: conjugates of \((12)\)

Conjugating \((12)\) by any \(\tau\) gives \((\tau(1)\,\tau(2))\), a transposition. All \(\binom{n}{2}\) transpositions form one \(S_n\)-conjugacy class: cycle type "one \(2\)-cycle" determines the class in \(S_n\). In \(A_4\), the \(3\)-cycles split into two classes of size \(4\) each — the sizes \(1,3,4,4\) behind "no subgroup of order \(6\)" in Chapter 4.

## 6.4 Simplicity of \(A_n\) — stated, not proved

**Theorem (stated, not proved).** For \(n\ge5\), \(A_n\) is **simple**: it has no non-trivial proper normal subgroups. This is a deep theorem; the idea uses \(3\)-cycles and commutators. We record the consequence: \(A_5\) (order \(60\)) is the smallest non-abelian simple group, and simplicity explains why the quintic has no general solution by radicals (Galois theory, Chapter 16) — the *statement* is used here, the proof is not.

Proof-status discipline: in this book, "simple" for \(A_n\), \(n\ge5\), is always labelled stated-not-proved.

## 6.5 Generating sets

\(S_n\) is generated by all transpositions, and indeed by \((12)\) and \((12\ldots n)\) together. \(A_n\) is generated by \(3\)-cycles. These generating statements are used in Chapter 15's mini-classifications.

## 6.6 Common mistakes

- Composing left-to-right in one line and right-to-left in the next: fix a convention and keep it. This book composes right-to-left.
- Saying a \(3\)-cycle is odd because "3 is odd": sign is \((-1)^{k-1}\), so a \(3\)-cycle is even.
- Assuming conjugacy in \(A_n\) matches conjugacy in \(S_n\) (it can split).
- Citing simplicity of \(A_4\): \(A_4\) is **not** simple (the Klein four subgroup \(V_4\triangleleft A_4\)).

## Guided practice

- **6.G1:** Decompose \(\sigma\in S_6\) given by \(1\mapsto4,4\mapsto2,2\mapsto1,3\mapsto6,6\mapsto5,5\mapsto3\) into disjoint cycles; find its order and sign.
- **6.G2:** Compute \((123)(12)\) in \(S_3\), right-to-left, by tracking \(1,2,3\).

## Chapter summary

Disjoint-cycle decomposition gives order (lcm of lengths) and sign \((-1)^{k-1}\) per cycle. \(A_n\) is the sign kernel, index \(2\) in \(S_n\). Conjugacy in \(S_n\) is cycle type. Simplicity of \(A_n\) for \(n\ge5\) is stated without proof and flagged as such everywhere it is used.

## Independent exercises

### A. Fluency

- **6.01:** Write \((123)(45)\in S_5\) as a mapping and find its order.
- **6.02:** Is \((12345)(12)\in S_5\) even or odd? Justify by transposition count.
- **6.03:** Compute \((123)(145)\) in \(S_5\) (right-to-left).
- **6.04:** List the even permutations of \(S_3\) and \(|A_4|\).
- **6.05:** Find the order of \((1234)(56)\) in \(S_6\).
- **6.06:** Conjugate \((12)\) by \((13)\); state the relabelling rule used.

### B. Understanding

- **6.07:** Why do disjoint cycles commute? Explain via tracking elements.
- **6.08:** A learner calls \((123)\) odd "because it moves three elements". Correct the parity rule.
- **6.09:** Explain why \(A_n\triangleleft S_n\) using kernel language from Chapter 5.

### C. Error analysis

- **6.10:** A learner computes \((12)(23)=(132)\) and \((23)(12)=(132)\) "by commutativity". Compute both correctly.
- **6.11:** A learner claims \(A_4\) is simple. Refute by exhibiting a non-trivial proper normal subgroup.

### D. Applications

- **6.12:** A card shuffle cycles positions \((1\,2\,3\,4\,5)\). After how many shuffles is the deck restored? What is the parity of one shuffle?
- **6.13:** Conjugacy classes of \(S_4\): list the cycle types and class sizes \(1,6,3,8,6\) matched to types.
- **6.14:** In \(A_5\), why is there no subgroup of index \(2\)? (Use: index \(2\) implies normal; simplicity forbids proper non-trivial normal subgroups — state the chain, simplicity itself is stated.)

### E. Transfer and review

- **6.15:** Prove the order of a permutation is the lcm of its cycle lengths. (Sketch via disjointness.)
- **6.16:** Show a \(k\)-cycle equals \((a_1a_k)\cdots(a_1a_2)\) (check for \(k=3\) by tracking).
- **6.17:** Show \(|A_n|=n!/2\) from the sign homomorphism.
- **6.18:** In \(S_4\), find an element of order \(4\); determine whether elements of order \(5\) or \(6\) exist in \(S_4\), justifying each answer.
- **6.19:** Split the \(S_4\)-conjugacy class of \(3\)-cycles (size \(8\)) into \(A_4\)-classes: sizes \(4\) and \(4\). Name representatives \((123)\) and \((132)\) conjugacy in \(A_4\) terms.

### F. Optional challenge

- **6.20:** Show \(S_n\) is generated by \((12)\) and \((1\,2\,\ldots\,n)\). (Hint: conjugating \((12)\) by powers of the \(n\)-cycle gives the adjacent transpositions \((i\ i{+}1)\); these generate \(S_n\) since every permutation is a product of transpositions.)



---

# 7. Group Actions, Orbits, Stabilisers, and Cayley's Theorem

**Starting point:** Chapters 3–6.

**Destination:** Define an action, compute orbits and stabilisers, apply orbit–stabiliser and Burnside's lemma to counting problems, and prove Cayley's theorem.

## Readiness check

- **7.R1:** \(S_3\) acts on \(\{1,2,3\}\) by applying the permutation. What is the orbit of \(1\)?
- **7.R2:** In \(D_4\) acting on the square's vertices, how many symmetries fix a given vertex?
- **7.R3:** \(|G|=12\), \(|\operatorname{Stab}(x)|=3\). What is the orbit size? Cite the theorem.

## 7.1 Actions defined

A group \(G\) **acts** on a set \(X\) when each \(g\in G\) gives a bijection \(x\mapsto g\cdot x\) of \(X\) satisfying \(e\cdot x=x\) and \((gh)\cdot x=g\cdot(h\cdot x)\). The action is **faithful** when distinct group elements act differently (the map \(G\to\operatorname{Sym}(X)\) is injective). Left actions are the convention here; right actions \(x\cdot g\) appear in textbooks too — state yours.

### Worked example: \(S_n\) acting on \(\{1,\ldots,n\}\)

\(g\cdot x=g(x)\). axioms: \(e(x)=x\); \((gh)(x)=g(h(x))\). Faithful: a permutation is determined by its values. Transitive (one orbit): for any \(x,y\), a transposition sends \(x\) to \(y\).

## 7.2 Orbits and stabilisers

The **orbit** of \(x\) is \(\operatorname{Orb}(x)=\{g\cdot x:g\in G\}\). The **stabiliser** is \(\operatorname{Stab}(x)=\{g\in G:g\cdot x=x\}\), a subgroup of \(G\) (one-step test: \((gh)\cdot x=g\cdot(h\cdot x)=g\cdot x=x\); inverses similar). Orbits partition \(X\), exactly like equivalence classes of \(a\sim b\iff b=g\cdot a\) for some \(g\).

**Orbit–stabiliser theorem (proved or derived).**

\[
|\operatorname{Orb}(x)|=[G:\operatorname{Stab}(x)]=\frac{|G|}{|\operatorname{Stab}(x)|}.
\]

Proof idea: \(g\cdot x=h\cdot x\iff h^{-1}g\in\operatorname{Stab}(x)\), so orbits correspond bijectively to cosets of the stabiliser (Chapter 4). Distinct orbits may have distinct sizes, but sizes are indices of subgroups.

:::figure orbit-stabiliser
Orbit–stabiliser in one picture: orbit size times stabiliser size equals group size.
:::

### Worked example: \(D_4\) on vertices

\(|D_4|=8\). Action on the four vertices is transitive, so each orbit has size \(4\). Hence each stabiliser has size \(8/4=2\): the identity and the reflection through that vertex (and the diagonal through it). Counting stabilisers directly gives the same \(2\).

## 7.3 Burnside's lemma — counting orbits

**Burnside's lemma (proved or derived).** The number of orbits equals the average number of fixed points:

\[
\#\text{orbits}=\frac{1}{|G|}\sum_{g\in G}|\operatorname{Fix}(g)|,\qquad \operatorname{Fix}(g)=\{x:g\cdot x=x\}.
\]

Proof idea (double counting): count pairs \((g,x)\) with \(g\cdot x=x\) two ways — by group element (giving the sum) and by orbit, using orbit–stabiliser on each orbit (giving \(|G|\times\#\text{orbits}\)). The lemma turns "how many essentially different colourings?" into arithmetic over the group.

### Worked example: two-colour necklaces, \(n=3\) beads up to rotation

\(G=C_3\) (rotations by \(0,120,240\) degrees) acts on 3-bead colourings with 2 colours (\(2^3=8\) colourings). Fix counts: identity fixes \(8\); each non-trivial rotation fixes the \(2\) constant colourings. Orbits \(=(8+2+2)/3=\boxed{4}\): \(000,001,011,111\) up to rotation.

Including reflections (\(D_3\), \(|G|=6\)): each of the \(3\) reflections fixes \(2^2=4\) colourings (the bead on the axis free, the swapped pair equal). Orbits \(=(8+2+2+4+4+4)/6=24/6=\boxed{4}\) — for \(n=3\) rotations and reflections coincide in count (check \(n=4\) in Exercise 7.12 for a difference).

## 7.4 Cayley's theorem

**Theorem (proved or derived).** Every group \(G\) is isomorphic to a subgroup of the symmetric group on its elements: \(G\hookrightarrow S_{|G|}\) via left multiplication, \(a\mapsto L_a\) where \(L_a(x)=ax\). The map is a homomorphism (\(L_{ab}=L_a\circ L_b\)) and injective (\(L_a(e)=a\) recovers \(a\)). Consequence: every finite group property can be studied with permutations; "abstract" groups are concrete permutation groups in disguise. Isomorphism, not equality, again: \(G\) is not literally a subgroup of \(S_{|G|}\), it is isomorphic to one.

### Worked example: \(\mathbb Z_3\) inside \(S_3\)

Left multiplication by \(1\) on \(\{0,1,2\}\) is the cycle \((0\,1\,2)\); by \(2\) is \((0\,2\,1)\). The image \(\{e,(012),(021)\}=A_3\) inside \(S_3\). So \(\mathbb Z_3\cong A_3\le S_3\) by Cayley.

## 7.5 Conjugacy classes as orbits

\(G\) acts on itself by conjugation, \(g\cdot x=gxg^{-1}\). Orbits are **conjugacy classes**; the stabiliser of \(x\) is its centraliser. The class equation \(|G|=|\mathrm{centre}|+\sum\) (non-central class sizes) follows from orbit–stabiliser and is the counting tool behind Chapter 4's \(A_4\) argument and Chapter 8's Sylow proofs (stated there). For \(S_n\) classes are cycle types (Chapter 6).

## 7.6 Common mistakes

- Applying orbit–stabiliser with a non-subgroup "stabiliser" guessed instead of defined.
- Forgetting the identity element's fixed points (\(=|X|\)) in Burnside sums.
- Mixing left-action composition order: \((gh)\cdot x=g\cdot(h\cdot x)\) must hold — verify in examples.
- Reading Cayley's theorem as equality \(G\le S_{|G|}\) rather than isomorphism onto a subgroup.

## Guided practice

- **7.G1:** \(C_4\) rotates a square's vertices. Compute the orbit of one vertex and its stabiliser within \(C_4\).
- **7.G2:** Use Burnside to count 2-colourings of a square's \(4\) vertices up to rotation (\(C_4\)).

## Chapter summary

An action makes a group act on a set compatibly with the operation. Orbits partition \(X\); stabilisers are subgroups; orbit size times stabiliser size equals \(|G|\). Burnside averages fixed-point counts to count orbits. Cayley's theorem embeds every group in a symmetric group via left multiplication.

## Independent exercises

### A. Fluency

- **7.01:** \(S_3\) on \(\{1,2,3\}\): orbit of \(1\) and \(\operatorname{Stab}(1)\), with sizes.
- **7.02:** \(|G|=12\), \(|\operatorname{Stab}(x)|=3\): orbit size.
- **7.03:** Verify \(e\cdot x=x\) and \((gh)\cdot x=g\cdot(h\cdot x)\) for \(S_n\) acting naturally.
- **7.04:** In \(D_4\), stabiliser of a vertex: name its two elements.
- **7.05:** Cayley embedding of \(\mathbb Z_2\): image inside \(S_2\).
- **7.06:** Conjugation action: orbits are called what? Stabiliser of \(x\) is called what?

### B. Understanding

- **7.07:** Prove \(\operatorname{Stab}(x)\) is a subgroup.
- **7.08:** Explain why orbit–stabiliser is a coset-counting statement.
- **7.09:** A learner applies Burnside forgetting the identity term. For the \(n=3\) necklace example, what wrong count results, and what is the error?

### C. Error analysis

- **7.10:** A learner says orbit sizes always equal \(|G|\). Refute with a trivial action (every \(g\) fixes every \(x\)).
- **7.11:** A learner reads Cayley as \(G=S_{|G|}\). Correct with orders: \(|S_{|G|}|=(|G|)!\).

### D. Applications

- **7.12:** Burnside: 2-colourings of \(4\) square vertices up to \(D_4\) (rotations and reflections). Compute fixed counts: identity \(16\); rotations \(90^\circ,270^\circ\): \(2\) each; \(180^\circ\): \(4\); reflections through opposite vertices (\(2\) of them): \(8\) each; through edge midpoints (\(2\)): \(4\) each. Total and orbits?
- **7.13:** Class equation: \(|G|=12\), centre size \(1\) (trivial), class sizes forced by orbit–stabiliser to divide \(12\). If \(A_4\) classes are \(1,3,4,4\), verify the sum.
- **7.14:** Faithfulness: is the \(C_2\) action (half-turn) on a square's vertices faithful? Is the \(D_4\) action? Justify.

### E. Transfer and review

- **7.15:** Prove orbit–stabiliser via the coset bijection.
- **7.16:** Prove Burnside's lemma by double-counting pairs \((g,x)\) with \(g\cdot x=x\).
- **7.17:** Prove Cayley's theorem: \(a\mapsto L_a\) is an injective homomorphism \(G\to S_G\).
- **7.18:** Show every group of order \(6\) has a subgroup of order \(2\) and of order \(3\). (Hint: Lagrange alone does not give existence — that is Cauchy's theorem. Use Sylow's theorems as stated in Chapter 8, and say so explicitly.)
- **7.19:** \(G=S_3\) acts on the \(3\) transpositions by conjugation. Orbits? Orbit sizes? (One orbit of size \(3\).)

### F. Optional challenge

- **7.20:** Show transitivity is equivalent to "one orbit", and that a transitive action on \(n\) points gives \(|\operatorname{Stab}(x)|=|G|/n\) for every \(x\).



---

# 8. Direct Products, Finite Abelian Structure, and Sylow's Theorems (Stated)

**Starting point:** Chapters 4–7.

**Destination:** Multiply groups componentwise, compute orders in products, and use the classification of finite abelian groups and Sylow's theorems — clearly labelled as stated, not proved.

## Readiness check

- **8.R1:** In \(\mathbb Z_2\times\mathbb Z_3\), compute \((1,2)+(1,1)\).
- **8.R2:** What is the order of \((1,1)\) in \(\mathbb Z_2\times\mathbb Z_3\) under componentwise addition? (Hint: try multiples.)
- **8.R3:** \(|G|=12=2^2\cdot3\). According to Sylow (stated below), how many \(3\)-Sylow subgroups can there be, possibly?

## 8.1 Direct products

For groups \(G,H\), the **direct product** \(G\times H\) (written \(G\times H\) for additive notation when both are additive) is the set of pairs with componentwise operation:

\[
(a,b)(c,d)=(ac,bd).
\]

Axiom check is componentwise: associativity, identity \((e_G,e_H)\), inverses \((a^{-1},b^{-1})\). Direct product of abelian groups is abelian; products involving a non-abelian factor are non-abelian. \(|G\times H|=|G|\cdot|H|\). For finitely many factors, and for \(\mathbb Z_n\) decompositions, this is the everyday tool.

:::figure direct-product-grid
Pairs in \(\mathbb Z_4\times\mathbb Z_3\) (grid drawn 4 by 3). Each coordinate evolves independently.
:::

### Worked example: orders in \(\mathbb Z_2\times\mathbb Z_3\)

\((1,1)\): multiples are \((0,0),(1,1),(0,2),(1,0),(0,1),(1,2),(0,0)\ldots\) — the first return to \((0,0)\) is at \(6=\operatorname{lcm}(2,3)\). In general the order of a pair is \(\operatorname{lcm}\) of the coordinate orders. Elements \((1,0)\) and \((0,1)\) have orders \(2\) and \(3\).

## 8.2 When is a product cyclic?

**Criterion (proved or derived).** \(\mathbb Z_m\times\mathbb Z_n\) is cyclic exactly when \(\gcd(m,n)=1\); then it is isomorphic to \(\mathbb Z_{mn}\). Proof idea: element orders divide \(\operatorname{lcm}(m,n)\); a generator exists iff some element has order \(mn\) iff \(\gcd(m,n)=1\). Example: \(\mathbb Z_2\times\mathbb Z_3\cong\mathbb Z_6\) via \((1,1)\) generating. But \(\mathbb Z_2\times\mathbb Z_2\) is not cyclic (every non-identity element has order \(2\)) and is not isomorphic to \(\mathbb Z_4\) — same order, different group. This is Chapter 15's classification in miniature.

## 8.3 Finite abelian groups structure — stated not proved

**Theorem (stated, not proved).** Every finite abelian group is a direct product of cyclic groups of prime-power order, uniquely (up to order). Equivalently it decomposes as a product of cyclic \(p\)-groups for each prime \(p\mid|G|\). Example: an abelian group of order \(12=4\cdot3\) has \(2\)-part \(\mathbb Z_4\) or \(\mathbb Z_2\times\mathbb Z_2\) and \(3\)-part \(\mathbb Z_3\); hence exactly two types: \(\mathbb Z_{12}\cong\mathbb Z_4\times\mathbb Z_3\) and \(\mathbb Z_2\times\mathbb Z_6\cong(\mathbb Z_2\times\mathbb Z_2)\times\mathbb Z_3\). We use the theorem as stated; its proof (via subgroup/lattice arguments) is omitted and labelled.

We will need only: (a) existence of the decomposition for counting isomorphism types (Chapter 15), (b) the warning that non-abelian groups admit no such classification here.

## 8.4 Sylow theorems — stated not proved

Let \(|G|=p^k m\) with \(p\) prime, \(p\nmid m\). A **\(p\)-Sylow subgroup** is a subgroup of order \(p^k\) (maximal \(p\)-power dividing \(|G|\)). **Sylow's theorems (stated, not proved):**

1. **Existence:** \(p\)-Sylow subgroups exist for every prime \(p\).
2. **Conjugacy:** any two \(p\)-Sylow subgroups are conjugate in \(G\).
3. **Counting:** if \(n_p\) is their number, then \(n_p\equiv1\pmod p\) and \(n_p\mid m\).

Applications sketched (Chapter 7's class-equation machinery proves these in a full course; here stated): a group of order \(12\) has \(n_3\in\{1,4\}\) (divides \(4\), \(\equiv1\bmod3\)); \(n_3=4\) would contribute \(4\times2=8\) elements of order \(3\), forcing \(n_2=1\) by counting — yielding \(A_4\)-like structure forced. A group of order \(pq\) (\(p<q\) primes, \(p\nmid q-1\)) is cyclic: Sylow counting forces \(n_q=1\) (normal \(q\)-Sylow) and \(n_p=1\). And \(A_4\) having no subgroup of order \(6\) (Chapter 4) is consistent: Sylow guarantees prime-power orders only, never \(6\). **Always label Sylow as stated-not-proved in this book.**

## 8.5 Worked example: using Sylow congruences

\(|G|=60=5\cdot12\). \(n_5\mid12\) and \(\equiv1\pmod5\): \(n_5\in\{1,6\}\). \(n_3\mid20\), \(\equiv1\pmod3\): \(n_3\in\{1,4,10\}\). \(n_4\) (2-Sylow of order \(4\)): \(n_2\mid15\), odd: \(n_2\in\{1,3,5,15\}\). If \(n_5=6\), the six \(5\)-Sylows contribute \(6\times4=24\) elements of order \(5\); the picture is already constrained before any further structure. This is the *use* of stated theorems: arithmetic restrictions first, proofs later.

## 8.6 Common mistakes

- Claiming \(\mathbb Z_2\times\mathbb Z_2\cong\mathbb Z_4\) "because both have \(4\) elements" — orders of elements differ.
- Citing Sylow without the "stated" label, or applying it to non-prime-power orders (order \(6\) in \(A_4\)).
- Multiplying orders instead of taking lcm for element orders in products.
- Assuming every finite group is a product of cyclics (only abelian ones, by the stated theorem).

## Guided practice

- **8.G1:** Compute the order of \((2,3)\) in \(\mathbb Z_4\times\mathbb Z_6\) (additive): coordinate orders are \(2\) and \(2\); conclude.
- **8.G2:** \(|G|=36\). List possible \(n_3\) values by Sylow (stated): \(3\)-Sylow order \(9\), \(m=4\), \(n_3\mid4\), \(n_3\equiv1\pmod3\).

## Chapter summary

Direct products multiply componentwise; element orders are lcms. \(\mathbb Z_m\times\mathbb Z_n\) is cyclic iff \(\gcd(m,n)=1\). Finite abelian structure and the three Sylow theorems are stated without proof and used for counting and existence of prime-power subgroups. The failing converse of Lagrange (Chapter 4) is repaired exactly at prime powers.

## Independent exercises

### A. Fluency

- **8.01:** Compute \((1,2)+(1,1)\) in \(\mathbb Z_2\times\mathbb Z_3\).
- **8.02:** Order of \((1,1)\) in \(\mathbb Z_2\times\mathbb Z_3\).
- **8.03:** Is \(\mathbb Z_2\times\mathbb Z_4\) cyclic? Justify via element orders.
- **8.04:** \(|G|=12\): possible \(n_3\) by Sylow (stated).
- **8.05:** \(|G|=60\): list possible \(n_5\) values.
- **8.06:** Write \(\mathbb Z_6\) as a product of its prime-power cyclic parts (via \(\gcd(2,3)=1\)).

### B. Understanding

- **8.07:** Why is \(\mathbb Z_2\times\mathbb Z_2\not\cong\mathbb Z_4\)? Give an invariant that differs.
- **8.08:** Explain what Sylow counting gives that Lagrange does not.
- **8.09:** A learner cites Sylow to claim every group of order \(12\) has a subgroup of order \(6\). Correct the citation.

### C. Error analysis

- **8.10:** A learner computes \(\operatorname{ord}(1,1)\) in \(\mathbb Z_2\times\mathbb Z_3\) as \(2\cdot3=6\) "by multiplying" — conclusion right, reasoning incomplete. State the correct general rule and a case where product \(\ne\) lcm.
- **8.11:** A learner says \(\mathbb Z_4\times\mathbb Z_2\) must be cyclic since it has an element \((1,0)\) of order \(4\). Refute by counting elements of order \(4\) and the would-be generator's failure.

### D. Applications

- **8.12:** A group of order \(pq\) with primes \(p<q\), \(p\nmid q-1\), is forced cyclic — sketch the Sylow-counting chain (stated theorems allowed, labelled).
- **8.13:** Count abelian groups of order \(8\) via the stated structure theorem: list the three types.
- **8.14:** \(|G|=24\): possible \(n_3\) values and what \(n_3=4\) would imply about elements of order \(3\).

### E. Transfer and review

- **8.15:** Prove \(\mathbb Z_m\times\mathbb Z_n\) cyclic iff \(\gcd(m,n)=1\).
- **8.16:** Prove \(\operatorname{ord}(a,b)=\operatorname{lcm}(\operatorname{ord}a,\operatorname{ord}b)\) in a direct product.
- **8.17:** Using Sylow (stated), show a group of order \(12\) has a normal Sylow subgroup for \(p=2\) or \(p=3\) (or both). Sketch both branches briefly.
- **8.18:** Determine all abelian groups of order \(6\) (state the theorem used): how many isomorphism types?
- **8.19:** Show \(\mathbb Z_2\times\mathbb Z_3\cong\mathbb Z_6\) by exhibiting a generator and the map.

### F. Optional challenge

- **8.20:** \(|G|=2p\) with \(p\) odd prime. Show (Sylow stated) \(G\) is cyclic or dihedral-like: either \(\mathbb Z_{2p}\) or \(D_p\). Sketch using \(n_p=1\).



---

# 9. Rings: Axioms, Domains, Fields, Characteristic, and Polynomials

**Starting point:** Chapters 2–3; matrices from Volume 5.

**Destination:** Verify ring axioms for standard examples, distinguish domains from fields, compute in \(\mathbb Z_n\) and \(M_2(\mathbb R)\), and use the polynomial division algorithm.

## Readiness check

- **9.R1:** In \(\mathbb Z_6\), find two non-zero elements whose product is \(0\).
- **9.R2:** Is \((2\mathbb Z,+,\cdot)\) a ring? Does it have a \(1\)?
- **9.R3:** Divide \(x^3+2x+1\) by \(x+1\) in \(\mathbb Q[x]\); give quotient and remainder.

## 9.1 Ring axioms

A **ring** \((R,+,\cdot)\) requires:

1. \((R,+)\) is an abelian group (identity \(0\), inverses \(-a\)).
2. Multiplication is associative: \((ab)c=a(bc)\).
3. **Distributivity:** \(a(b+c)=ab+ac\) and \((a+b)c=ac+bc\) for all \(a,b,c\).

A ring is **commutative** when \(ab=ba\); it has **unity** \(1\) when \(1a=a1=a\) for all \(a\) (and \(1\ne0\) in the non-trivial case). This book assumes unity unless stated otherwise (polynomial rings and \(\mathbb Z_n\) included). Subtraction \(a-b=a+(-b)\) is then defined.

### Worked example: \(M_2(\mathbb R)\) is a (non-commutative) ring

Addition of matrices is an abelian group; multiplication is associative (matrix algebra, Volume 5); distributivity holds entrywise. Unity \(I\). Non-commutative: with \(A,B\) from Chapter 1, \(AB\ne BA\). So "ring" does not imply commutative — always specify.

## 9.2 Zero divisors, domains, fields

Non-zero \(a,b\) with \(ab=0\) are **zero divisors**. \(\mathbb Z_6\): \(2\cdot3=0\). A commutative ring with \(1\ne0\) and **no zero divisors** is an **integral domain**. A **field** is a commutative ring in which every non-zero element has a multiplicative inverse.

:::figure zero-divisors
Zero divisors mod \(6\) versus the field \(\mathbb Z_3\). A domain forbids the left; a field also inverts everything non-zero.
:::

Facts: every field is a domain (if \(ab=0\), \(a\ne0\), multiply by \(a^{-1}\)). \(\mathbb Z\) is a domain, not a field (\(2\) has no inverse in \(\mathbb Z\)). \(\mathbb Z_p\) is a field exactly for prime \(p\) (Chapter 2: units are all non-zero residues iff \(p\) prime). \(\mathbb Q,\mathbb R,\mathbb C\) are fields.

**Characteristic:** the smallest \(n>0\) with \(n\cdot1=0\) in \(R\), or \(0\) if none. \(\mathbb Z,\mathbb Q\): characteristic \(0\). \(\mathbb Z_p,\mathbb F_p\): characteristic \(p\). In characteristic \(p\), \((a+b)^p=a^p+b^p\) ("freshman's dream") holds in commutative rings — because binomial coefficients \(\binom{p}{k}\) vanish mod \(p\) for \(0<k<p\). We use it in Chapter 13; here record it as proved-or-derived from the binomial theorem.

## 9.3 Units and cancellation

Units \(R^{\times}\) form a group under multiplication (Chapter 3). In a domain, cancellation holds: \(ab=ac\), \(a\ne0\Rightarrow b=c\) (multiply by \(a^{-1}\) in a field; in a domain use \(a(b-c)=0\Rightarrow b-c=0\)). In \(\mathbb Z_6\) cancellation fails: \(2\cdot1=2\cdot4\) but \(1\ne4\).

### Worked example: characteristic of \(M_2(\mathbb R)\)

\(n\cdot I=0\) only for \(n=0\): entries \(n\) vanish only at \(n=0\). Characteristic \(0\), like \(\mathbb R\).

## 9.4 Polynomial rings and the division algorithm

\(\mathbb Q[x]\) (also \(\mathbb Z[x]\), \(\mathbb F_p[x]\)): polynomials with coefficients in the stated ring, added and multiplied coefficientwise/formally. Degree is additive over a domain: \(\deg(fg)=\deg f+\deg g\) (leading coefficients cannot cancel to zero in a domain — zero divisors would break this; hence the domain hypothesis).

**Division algorithm (proved or derived over a field).** For \(f,g\in F[x]\), \(g\ne0\):

\[
f=qg+r,\qquad r=0\ \text{or}\ \deg r<\deg g.
\]

Over a field, \(q,r\) are unique. Over \(\mathbb Z\) uniqueness/existence can fail for non-monic divisors (dividing by \(2x\) in \(\mathbb Z[x]\) leaves fractions) — the field hypothesis matters. Chapter 11 uses division over \(\mathbb Q\) and mod \(p\).

### Worked example: dividing in \(\mathbb Q[x]\)

\(x^3+2x+1\) divided by \(x+1\): \(x^3+2x+1=(x+1)(x^2-x+3)-2\). Quotient \(x^2-x+3\), remainder \(-2\) (irreducible constant). Check by expansion — always expand to verify.

## 9.5 Subrings, and what \(\mathbb Z_n[x]\) looks like

A subset closed under \(+,\cdot,-\) containing \(1\) is a **subring** (an analogue of subgroup, for rings). \(\mathbb Z\subseteq\mathbb Q\subseteq\mathbb R\) are subrings. \(\mathbb Z_6[x]\) is a commutative ring with zero divisors (\(2x\cdot3x=6x^2=0\) in \(\mathbb Z_6[x]\)) — coefficient zero divisors propagate.

## 9.6 Common mistakes

- Calling \(\mathbb Z_6\) a domain (it has zero divisors) or \(\mathbb Z\) a field (no inverse for \(2\)).
- Assuming commutativity for matrix rings.
- Dividing polynomials over \(\mathbb Z\) by non-monic divisors and expecting integer quotients.
- Confusing characteristic \(0\) (infinite additive order of \(1\)) with "no characteristic".
- Using degree additivity over \(\mathbb Z_6\) where leading coefficients can annihilate.

## Guided practice

- **9.G1:** Show \(\mathbb Z_6\) is not a domain by finding zero divisors; show \(\mathbb Z_5\) is a field by listing inverses of \(1,2,3,4\).
- **9.G2:** Divide \(2x^3-x^2+3\) by \(x-2\) in \(\mathbb Q[x]\); verify by expansion.

## Chapter summary

A ring layers associative multiplication over an abelian additive group with distributivity. Domains forbid zero divisors; fields invert all non-zero elements. Characteristic measures \(1\)'s additive order. Over fields, polynomial division gives unique quotient and remainder — the Euclidean structure behind Chapters 10–11.

## Independent exercises

### A. Fluency

- **9.01:** In \(\mathbb Z_6\), give two non-zero elements with product \(0\).
- **9.02:** List inverses of \(1,2,3,4\) in \(\mathbb Z_5\).
- **9.03:** Divide \(x^3+2x+1\) by \(x+1\) in \(\mathbb Q[x]\).
- **9.04:** Characteristic of \(\mathbb Z_7\) and of \(\mathbb Q\); justify each.
- **9.05:** Compute \((1+x)(1-x)\) in \(\mathbb Z_2[x]\) and state the result.
- **9.06:** Are matrices \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\) and \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) commuting in \(M_2(\mathbb Q)\)? Compute both products.

### B. Understanding

- **9.07:** Prove every field is a domain.
- **9.08:** Explain why \(\mathbb Z\) is a domain but not a field, naming the missing inverses.
- **9.09:** A learner claims degree is additive in \(\mathbb Z_6[x]\): \((2x)(3x)=0\). Correct the statement with the domain hypothesis.

### C. Error analysis

- **9.10:** A learner calls \(\mathbb Z_6\) a field "because \(5\) has an inverse". List the non-zero elements lacking inverses.
- **9.11:** A learner divides \(x^2+1\) by \(2x\) in \(\mathbb Z[x]\) and expects integer quotient/remainder. Explain the failure and the fix (work in \(\mathbb Q[x]\)).

### D. Applications

- **9.12:** In \(\mathbb F_2[x]\), compute \((x+1)^2\) and compare with \(x^2+1\); connect to characteristic \(2\).
- **9.13:** Units of \(\mathbb Z_8\): list them, identify the group.
- **9.14:** Show \(2\mathbb Z\) is a ring without \(1\) (the integer unity \(1\notin2\mathbb Z\), and no even integer acts as unity); state which convention of this book ("rings have unity unless stated otherwise") it violates.

### E. Transfer and review

- **9.15:** Prove in a commutative ring of characteristic \(p\) (prime) that \((a+b)^p=a^p+b^p\).
- **9.16:** Prove cancellation in a domain: \(ab=ac\), \(a\ne0\Rightarrow b=c\).
- **9.17:** Divide \(x^4-1\) by \(x^2-1\) in \(\mathbb Q[x]\); remainder?
- **9.18:** Show \(\mathbb Z_p\) is a field iff \(p\) is prime (both directions, using Chapter 2).
- **9.19:** In \(M_2(\mathbb R)\), find \(A\ne0\) with \(A^2=0\) (nilpotent), and conclude \(M_2(\mathbb R)\) is not a domain (also non-commutative).

### F. Optional challenge

- **9.20:** Show that in \(\mathbb Z_6[x]\), \(\deg((2x)(3x))\) breaks additivity, and explain exactly which hypothesis (domain) the degree proof needs.



---

# 10. Ideals, Quotient Rings, and Ring Homomorphisms

**Starting point:** Chapter 9; normal subgroups and quotients from Chapter 5.

**Destination:** Recognise ideals as the ring analogue of normal subgroups, form quotient rings, and use maximal and prime ideals to detect fields and domains.

## Readiness check

- **10.R1:** Is \(2\mathbb Z\) an ideal of \(\mathbb Z\)? Test: \(3\in\mathbb Z\), \(2\in2\mathbb Z\), is \(3\cdot2\in2\mathbb Z\)?
- **10.R2:** In \(\mathbb Z[x]\), is the set of constant polynomials an ideal? Test multiplication by \(x\).
- **10.R3:** What is \(\mathbb Z/(5)\) as a ring? Name its characteristic.

## 10.1 Ideals defined

An **ideal** \(I\) of a (commutative) ring \(R\) is a subset with:

1. \(I\) is an additive subgroup: closed under addition and negation, containing \(0\).
2. **Absorption:** \(rI\subseteq I\) for every \(r\in R\) (i.e. \(ra\in I\) whenever \(a\in I\)).

Ideals are the kernels of ring homomorphisms — exactly as normal subgroups are kernels of group homomorphisms (Chapter 5). Examples: \((n)=\{na:a\in\mathbb Z\}=n\mathbb Z\subseteq\mathbb Z\); \((f)=\{fg:g\in F[x]\}\) principal ideals in \(F[x]\); \(\{0\}\) and \(R\) are always ideals.

### Worked example: \(2\mathbb Z\triangleleft\mathbb Z\), evens are not ideal in \(\mathbb Q\)

\(2\mathbb Z\): additive subgroup; \(r\cdot2k\) even for any integer \(r\). Ideal. But \(2\mathbb Z\) is not an ideal of \(\mathbb Q\): \(\tfrac12\in\mathbb Q\) gives \(\tfrac12\cdot2=1\notin2\mathbb Z\). Ideals are relative to the ambient ring — state \(R\) always.

## 10.2 Quotient rings

For \(I\triangleleft R\) (commutative), \(R/I\) is the set of cosets \(r+I\) with \((r+I)+(s+I)=(r+s)+I\) and \((r+I)(s+I)=rs+I\). Well-definedness uses absorption (the analogue of normality). The projection \(\pi:R\to R/I\), \(r\mapsto r+I\), is a surjective ring homomorphism with kernel \(I\).

:::figure ideal-quotient
Quotient by an ideal: the map collapses each coset \(r+I\) to a point.
:::

### Worked example: \(\mathbb Z/(5)\cong\mathbb Z_5\)

Cosets of \(5\mathbb Z\) are the residue classes \([0],\ldots,[4]\); operations inherited mod \(5\) make this a field (Chapter 9). Similarly \(F[x]/(f)\) appears in Chapters 11–13: \(\mathbb F_2[x]/(x^2+x+1)\) is the field \(\mathbb F_4\).

## 10.3 Ring homomorphisms and isomorphism theorems

A **ring homomorphism** \(\varphi:R\to S\) preserves \(+\), \(\cdot\), and \(1\) (in unital rings). Consequences mirror groups: \(\varphi(0)=0\), \(\varphi(-a)=-\varphi(a)\), \(\ker\varphi\) is an ideal, \(\varphi\) injective iff kernel \(\{0\}\). Verify preservation for *both* operations — preserving only \(+\) is not enough (Exercise 10.11).

**Isomorphism theorems (rings).** First: \(R/\ker\varphi\cong\operatorname{im}\varphi\). Second: \((I+J)/J\cong I/(I\cap J)\) for ideals \(I,J\) (statement recorded; sketch via restriction of projection). Third: \((R/J)/(I/J)\cong R/I\) for \(J\subseteq I\). We state all three, prove the first in outline (identical coset argument to groups), and use the first mainly.

### Worked example: evaluation map

\(\mathrm{ev}_a:\mathbb Q[x]\to\mathbb Q\), \(f\mapsto f(a)\), preserves \(+,\cdot,1\): ring homomorphism. Kernel: polynomials vanishing at \(a\), i.e. the principal ideal \((x-a)\) (factor theorem, Chapter 11). Image \(\mathbb Q\). First isomorphism theorem: \(\mathbb Q[x]/(x-a)\cong\mathbb Q\). This previews Chapter 12's minimal polynomials.

## 10.4 Maximal and prime ideals

A **maximal ideal** \(M\ne R\) is maximal among proper ideals. A **prime ideal** \(P\ne R\) satisfies \(ab\in P\Rightarrow a\in P\) or \(b\in P\) — equivalently \(R/P\) is a domain.

**Theorems (proved or derived).** \(M\) is maximal iff \(R/M\) is a field. \(P\) prime iff \(R/P\) is a domain. (Proof idea: ideals of \(R/M\) correspond to ideals containing \(M\); fields/domains are detected by zero divisors respectively inverses in the quotient.) Hence in \(\mathbb Z\): \((p)\) prime-maximal for prime \(p\) (quotient \(\mathbb Z_p\) a field); \((6)\) neither prime nor maximal (\(\mathbb Z_6\) has zero divisors and non-units \(2,3\)). In a PID like \(F[x]\), maximal ideals are principal \((f)\) with \(f\) irreducible (Chapter 11).

:::figure structure-map
The ladder \(\mathbb Z\subset\) rings \(\subset\) fields — in this book's language: more operations respected, fewer ideals.
:::

## 10.5 Common mistakes

- Testing only additivity for an ideal and forgetting absorption \(rI\subseteq I\).
- Claiming \(2\mathbb Z\) is an ideal of \(\mathbb Q\) (ambient ring matters).
- Calling \((6)\triangleleft\mathbb Z\) maximal or prime — \(\mathbb Z_6\) is neither field nor domain.
- Preserving \(+\) only and calling a map a ring homomorphism.
- Writing \(R/I=R\) instead of isomorphism language.

## Guided practice

- **10.G1:** Show \((3)\trianglelefteq\mathbb Z\) and identify \(\mathbb Z/(3)\).
- **10.G2:** For \(\mathrm{ev}_2:\mathbb Q[x]\to\mathbb Q\), give kernel and apply the first isomorphism theorem.

## Chapter summary

Ideals = additive subgroups absorbing multiplication by ring elements = kernels of ring homomorphisms. Quotient rings \(R/I\) inherit operations via cosets. Maximal \(\iff\) quotient field; prime \(\iff\) quotient domain. The first isomorphism theorem holds verbatim from groups.

## Independent exercises

### A. Fluency

- **10.01:** Show \(2\mathbb Z\) is an ideal of \(\mathbb Z\) but not of \(\mathbb Q\).
- **10.02:** Identify \(\mathbb Z/(5)\) and its characteristic.
- **10.03:** Is \(\{0\}\times\mathbb Z\) an ideal of \(\mathbb Z\times\mathbb Z\)? Answer with absorption test.
- **10.04:** Kernel of \(\mathrm{ev}_a:\mathbb Q[x]\to\mathbb Q\) is which principal ideal?
- **10.05:** Is \((6)\) prime or maximal in \(\mathbb Z\)? Decide via \(\mathbb Z_6\).
- **10.06:** Constants in \(\mathbb F_2[x]\): ideal or not? Test \(\cdot x\).

### B. Understanding

- **10.07:** Explain the parallel: normal subgroup \(\leftrightarrow\) ideal; \(G/N\leftrightarrow R/I\).
- **10.08:** Why does "maximal ideal" correspond to a *field* quotient, in one sentence about ideals that would lift?
- **10.09:** A learner says every ideal of \(\mathbb Z\) is prime. Refute with \((6)\).

### C. Error analysis

- **10.10:** A learner checks only additive subgroup for \(2\mathbb Z\subseteq\mathbb Q\) and calls it an ideal of \(\mathbb Q\). Find the failing absorption instance.
- **10.11:** \(\varphi:\mathbb Z\to\mathbb Z_6\), \(\varphi(a)=a\bmod6\) preserves \(+\). A learner omits checking \(\cdot\). Does it preserve \(\cdot\)? State the required check.

### D. Applications

- **10.12:** \(\mathbb Z[x]/(x)\): identify the quotient ring (evaluate at \(0\)). State the isomorphism.
- **10.13:** \(\mathbb F_2[x]/(x^2+x+1)\): how many elements? Field or domain or neither?
- **10.14:** In \(\mathbb Z_{12}\), the ideal generated by \(4\) is \(\{0,4,8\}\). Its annihilator/absorption: multiply by \(3\): \(4\cdot3=12\equiv0\). Explain via quotient \(\mathbb Z_{12}/(4)\) having how many elements?

### E. Transfer and review

- **10.15:** Prove kernel of a ring homomorphism is an ideal.
- **10.16:** Prove: \(M\) maximal iff \(R/M\) field (sketch both directions via ideal correspondence).
- **10.17:** Show \((p)\subset\mathbb Z\) is maximal for prime \(p\) and \((6)\) is not prime.
- **10.18:** State the second and third isomorphism theorems for rings; give one instance each in \(\mathbb Z\).
- **10.19:** Show \(I+J\) and \(I\cap J\) are ideals when \(I,J\) are (brief).

### F. Optional challenge

- **10.20:** In \(F[x]\), show \((f)\) maximal iff \(f\) irreducible, using degree (any ideal is principal — Euclidean domain; state the PID fact for \(F[x]\) as used-without-proof background from Chapter 11's division algorithm).



---

# 11. Polynomials: Roots, Factorisation, and Irreducibility over ℚ

**Starting point:** Chapter 9 (division algorithm); Chapter 10 (quotients).

**Destination:** Factor polynomials via the factor theorem, decide irreducibility over \(\mathbb Q\) by rational-root, Eisenstein, and mod-\(p\) tests, and compute polynomial GCDs.

## Readiness check

- **11.R1:** Evaluate \(f(x)=x^3-2x+1\) at \(x=1\); is \(1\) a root?
- **11.R2:** Factor \(x^2-5x+6\) over \(\mathbb Q\).
- **11.R3:** Divide \(x^2+1\) by \(x-1\) in \(\mathbb Q[x]\); what does the remainder tell you?

## 11.1 Roots and the factor theorem

\(\alpha\) is a **root** of \(f\) when \(f(\alpha)=0\). By division by \(x-\alpha\):

\[
f(x)=(x-\alpha)q(x)+f(\alpha).
\]

Hence \(\alpha\) is a root exactly when \((x-\alpha)\mid f(x)\) — the **factor theorem**. Over a field, a polynomial of degree \(n\) has at most \(n\) roots (proved or derived by repeated factoring: each root strips a linear factor; leading coefficients cannot vanish in a domain).

### Worked example: factoring a cubic

\(f(x)=x^3-2x+1\). \(f(1)=0\), so \((x-1)\mid f\). Divide: \(f(x)=(x-1)(x^2+x-1)\). The quadratic has roots \((-1\pm\sqrt5)/2\) — irrational, so over \(\mathbb Q\) the factorisation stops there: \((x-1)(x^2+x-1)\) is the \(\mathbb Q\)-factorisation.

## 11.2 The rational root theorem

For \(f(x)=a_nx^n+\cdots+a_0\in\mathbb Z[x]\), any rational root \(p/q\) in lowest terms satisfies \(p\mid a_0\) and \(q\mid a_n\). Candidate lists are finite — the workhorse test for linear factors over \(\mathbb Q\).

### Worked example: the rational root theorem at work

\(g(x)=2x^3+x^2-2x-1\). Candidates \(p/q\): \(p\in\{\pm1\}\), \(q\in\{1,2\}\): \(\pm1,\pm\tfrac12\). Test: \(g(1)=0\). Divide: \(g(x)=(x-1)(2x^2+3x+1)=(x-1)(2x+1)(x+1)\). Full \(\mathbb Q\)-factorisation with three linear factors. Note \(x^2+x-1\)-type quadratics with no rational root are irreducible over \(\mathbb Q\) (a quadratic factoring over \(\mathbb Q\) must have a rational root).

:::figure factor-tree
Factorisation trees: over \(\mathbb Z\) (hence \(\mathbb Q\)) \(x^4-5x^2+4\) splits completely; over \(\mathbb R\) likewise here, but \(x^2+1\) stops over \(\mathbb R\) and splits only over \(\mathbb C\).
:::

## 11.3 Irreducibility tests

\(f\) is **irreducible** over \(F\) when it cannot be written as a product of two non-constant polynomials in \(F[x]\).

- **Rational-root test (above):** for degrees \(2,3\), no rational root \(\iff\) irreducible over \(\mathbb Q\).
- **Mod \(p\) test (proved or derived from Gauss's lemma, stated).** If \(\bar f\) (coefficients mod \(p\)) is irreducible over \(\mathbb F_p\) and \(\deg\bar f=\deg f\ge1\), then \(f\) is irreducible over \(\mathbb Q\). The proof uses Gauss's lemma (a factorisation over \(\mathbb Q\) clears to one over \(\mathbb Z\), then reduces mod \(p\)); Gauss's lemma itself is **stated without proof** in this book (Exercise 11.17).
- **Eisenstein's criterion (stated, standard proof omitted but short to describe).** If a prime \(p\) divides all coefficients except the leading (\(p\nmid a_n\)), \(p\) does not divide \(a_0\) by \(p^2\), then \(f\) is irreducible over \(\mathbb Q\).

### Worked example: \(x^4+1\) — a caution about the mod-\(p\) test

Mod \(2\): \(x^4+1=(x+1)^4\) in \(\mathbb F_2[x]\) — reducible, so the mod-\(p\) test is inconclusive there. In fact \(x^4+1\) is irreducible over \(\mathbb Q\) (it is the cyclotomic polynomial \(\Phi_8\); the \(\mathbb R\)-factorisation \((x^2+\sqrt2\,x+1)(x^2-\sqrt2\,x+1)\) uses coefficients outside \(\mathbb Q\)). Lesson: a failed test proves nothing — use a test whose hypothesis holds. For \(x^4+2\), Eisenstein with \(p=2\) applies (\(2\) divides \(0,0,0,2\); \(4\nmid2\)), hence irreducible over \(\mathbb Q\).

### Worked example: mod-\(p\) success

\(h(x)=x^3+x+1\) over \(\mathbb F_2\): no roots (\(h(0)=h(1)=1\)), degree \(3\), so irreducible over \(\mathbb F_2\) (a cubic factors only via a linear factor). Lifted: \(x^3+x+1\) is irreducible over \(\mathbb Q\) by the mod-\(2\) test. Same polynomial, two rings — keep the ring named.

## 11.4 GCDs in \(F[x]\) and unique factorisation

\(F[x]\) is Euclidean (division algorithm), hence a PID and a **UFD**: every polynomial factors uniquely into irreducibles up to units (non-zero constants) and order. \(\gcd\) is computed by the Euclidean algorithm with polynomial division, exactly as integers in Chapter 2.

### Worked example: \(\gcd(x^3-1,x^2-1)\) in \(\mathbb Q[x]\)

\(x^3-1=(x-1)(x^2+x+1)\); \(x^2-1=(x-1)(x+1)\). Euclidean algorithm (or common factors) gives \(\gcd=\boxed{x-1}\) (monic). Verify both divisions leave remainder \(0\) against \(x-1\).

## 11.5 Roots of unity warning (boundary case)

\(x^n-1\) splits in \(\mathbb C\) into \(n\) linear factors but over \(\mathbb Q\) its irreducibles are cyclotomic polynomials. Factorisation always depends on the coefficient ring — the single most repeated lesson of this chapter.

## 11.6 Common mistakes

- Declaring \(x^2+x-1\) reducible over \(\mathbb Q\) because it has real roots: real \(\ne\) rational.
- Applying the mod-\(p\) test when \(\bar f\) is reducible and concluding \(f\) reducible over \(\mathbb Q\) (false: \(x^4+1\)).
- Forgetting to check degree preserved mod \(p\) (leading coefficient not divisible by \(p\)).
- Testing Eisenstein with \(p^2\mid a_0\) missed.

## Guided practice

- **11.G1:** Factor \(x^3-6x^2+11x-6\) over \(\mathbb Q\) by finding rational roots.
- **11.G2:** Show \(x^4+2\) is irreducible over \(\mathbb Q\) by Eisenstein, listing the coefficient checks for \(p=2\).

## Chapter summary

Factor theorem turns roots into linear factors. Rational-root candidates are finite. Irreducibility over \(\mathbb Q\) is certified by Eisenstein or by irreducibility mod \(p\) (with Gauss's lemma, stated). \(F[x]\) is a UFD; GCDs come from the Euclidean algorithm. Every verdict names its coefficient ring.

## Independent exercises

### A. Fluency

- **11.01:** Factor \(x^2-5x+6\) over \(\mathbb Q\).
- **11.02:** Is \(1\) a root of \(x^3-2x+1\)? Factor accordingly.
- **11.03:** Rational-root candidates for \(2x^3+x^2-2x-1\): list them; find the root.
- **11.04:** Show \(x^4+2\) irreducible over \(\mathbb Q\) by Eisenstein.
- **11.05:** \(\gcd(x^3-1,x^2-1)\) in \(\mathbb Q[x]\).
- **11.06:** Is \(x^2+x+1\) irreducible over \(\mathbb Q\)? Over \(\mathbb F_2\)? Justify each (roots).

### B. Understanding

- **11.07:** Why does a cubic with no rational root factor irreducibly over \(\mathbb Q\)?
- **11.08:** Explain why mod-\(p\) reducibility of \(\bar f\) does not imply \(f\) reducible over \(\mathbb Q\) (example \(x^4+1\) mod \(2\)).
- **11.09:** A learner calls \(x^2-2\) reducible over \(\mathbb Q\) "because \(\sqrt2\) is a root". Correct the ring language.

### C. Error analysis

- **11.10:** A learner applies Eisenstein to \(x^2+4x+4\) with \(p=2\) (leading coeff \(1\), others divisible by \(2\), \(a_0=4\) divisible by \(4\)). Which hypothesis fails, and is the polynomial irreducible? Factor it.
- **11.11:** A learner concludes \(x^4+1\) reducible over \(\mathbb Q\) from mod-\(2\) reducibility. Refute by statement of the mod-\(p\) test's direction.

### D. Applications

- **11.12:** Factor \(x^4-5x^2+4\) over \(\mathbb Q\) completely; over \(\mathbb R\) state whether more splitting is possible/needed.
- **11.13:** Show \(x^3+x+1\) irreducible over \(\mathbb Q\) via mod \(2\).
- **11.14:** Find \(\gcd(x^4-1,x^3-1)\) in \(\mathbb Q[x]\).

### E. Transfer and review

- **11.15:** Prove a degree-\(n\) polynomial over a field has at most \(n\) roots (induction via factor theorem).
- **11.16:** Prove the rational-root theorem's divisibility claims (sketch: clear denominators, prime dividing \(q\) must divide \(a_n\)-term...).
- **11.17:** State Gauss's lemma precisely; explain its role in the mod-\(p\) test.
- **11.18:** Factor \(6x^2-5x-6\) over \(\mathbb Q\) (rational roots \(\pm\tfrac23,\tfrac32,\ldots\) — test \(\tfrac32\): value?).
- **11.19:** Show \(x^n-1\) has exactly \(n\) roots in \(\mathbb C\) but factorisation over \(\mathbb Q\) has cyclotomic factors; illustrate \(n=4\): \(x^4-1=(x-1)(x+1)(x^2+1)\) over \(\mathbb Q\).

### F. Optional challenge

- **11.20:** Show \(x^4-2\) is irreducible over \(\mathbb Q\), and explain why \((x-1)^4-2\) (expanded) is also irreducible over \(\mathbb Q\) via the shift \(x\mapsto x+1\).



---

# 12. Field Extensions: Degree, Minimal Polynomials, and Constructions

**Starting point:** Chapters 9–11.

**Destination:** Measure an extension by its degree, describe \(\mathbb Q(\sqrt2)\) concretely, attach a minimal polynomial to an algebraic element, and state the existence of finite fields \(\mathbb F_{p^n}\).

## Readiness check

- **12.R1:** In \(\mathbb Q(\sqrt2)=\{a+b\sqrt2:a,b\in\mathbb Q\}\), write \((3+2\sqrt2)+(1-\sqrt2)\) and \((1+\sqrt2)(1-\sqrt2)\).
- **12.R2:** Is \(x^2-2\) irreducible over \(\mathbb Q\)? (Use Chapter 11.)
- **12.R3:** Express \(1/(1+\sqrt2)\) as \(a+b\sqrt2\) with rational \(a,b\) (multiply by the conjugate).

## 12.1 Extensions and degree

A field extension \(K/F\) is a field \(K\) containing \(F\) (as a subfield, agreeing on \(+,\cdot\)). \(K\) is a vector space over \(F\); the **degree** \([K:F]\) is its dimension (possibly infinite — then \(K/F\) is infinite-degree). **Tower law (proved or derived):** for \(F\subseteq K\subseteq L\),

\[
[L:F]=[L:K]\cdot[K:F].
\]

Degrees multiply up a tower — the single most used equation of this chapter.

:::figure extension-tower
A tower of fields. Each step adjoins one element; degrees multiply.
:::

## 12.2 Algebraic and transcendental elements

\(\alpha\in K\) is **algebraic** over \(F\) when some non-zero \(f\in F[x]\) has \(f(\alpha)=0\); otherwise **transcendental** (\(\pi\) over \(\mathbb Q\) is transcendental — deep theorem, stated; \(e\) likewise). The set of elements algebraic over \(F\) forms a field inside a fixed extension. Finite extensions consist entirely of algebraic elements: if \([K:F]=n<\infty\), then \(1,\alpha,\ldots,\alpha^n\in K\) are \(n+1\) vectors in an \(n\)-dimensional space, hence linearly dependent — a polynomial relation. (Proved or derived.)

## 12.3 Minimal polynomials

For \(\alpha\) algebraic over \(F\), the **minimal polynomial** \(m_\alpha\) is the monic irreducible polynomial of least degree over \(F\) with \(m_\alpha(\alpha)=0\). Uniqueness: any \(f\) with \(f(\alpha)=0\) is divisible by \(m_\alpha\) (division algorithm again). And \(F(\alpha)\cong F[x]/(m_\alpha)\) via evaluation at \(\alpha\) — Chapter 10's first isomorphism theorem at work. \([F(\alpha):F]=\deg m_\alpha\).

### Worked example: \(\sqrt2\) and \(\sqrt[3]{2}\)

\(\sqrt2\): minimal polynomial \(x^2-2\) (irreducible over \(\mathbb Q\), Chapter 11), so \([\mathbb Q(\sqrt2):\mathbb Q]=2\), basis \(\{1,\sqrt2\}\). \(\sqrt[3]{2}\): \(x^3-2\) irreducible (Eisenstein, \(p=2\)), degree \(3\), basis \(\{1,\sqrt[3]{2},\sqrt[3]{4}\}\).

### Worked example: arithmetic in \(\mathbb Q(\sqrt2)\)

Multiply conjugates: \((a+b\sqrt2)(a-b\sqrt2)=a^2-2b^2\in\mathbb Q\). Hence inverses: \((1+\sqrt2)^{-1}=(1-\sqrt2)/(-1)=-1+\sqrt2\). Check: \((1+\sqrt2)(\sqrt2-1)=2-1=1\). Conjugate multiplication is the field's inversion machine.

## 12.4 Simple extensions and towers

\(F(\alpha)\) is a **simple extension** (one generator). Towers adjoin successively: \(\mathbb Q\subseteq\mathbb Q(\sqrt2)\subseteq\mathbb Q(\sqrt2,\sqrt3)\) with degrees \(2,2\), total \(4\). Not every finite extension is simple in general (primitive element theorem — stated later if needed; for our examples simple extensions suffice). Multi-step towers are why degree multiplication matters.

## 12.5 Finite fields \(\mathbb F_p\) and \(\mathbb F_{p^n}\) — existence stated

\(\mathbb F_p=\mathbb Z_p\) is a field for prime \(p\) (degree \(1\) over itself, characteristic \(p\)). Deeper: **for every prime power \(q=p^n\) there exists a field with \(q\) elements, unique up to isomorphism (stated, not proved).** Construction (Chapter 13): \(\mathbb F_{p^n}\cong\mathbb F_p[x]/(f)\) for an irreducible degree-\(n\) polynomial \(f\) — existence of such \(f\) for every \(n\) is part of the stated theorem. Uniqueness (up to iso) also stated. Example: \(\mathbb F_4\cong\mathbb F_2[x]/(x^2+x+1)\) (Chapter 13 computes in it).

## 12.6 Why degree arguments matter

Towers rule out impossibilities cheaply. The classic application (stated here, proved in Galois theory): straightedge-and-compass constructions produce degrees that are powers of \(2\); \(\sqrt[3]{2}\) has degree \(3\), so doubling the cube is impossible — as a degree statement, proved-or-derived here from tower law plus the (stated) compass characterization. We record the degree half rigorously and label the geometric half as stated.

## 12.7 Common mistakes

- Writing \([\mathbb Q(\sqrt2):\mathbb Q]=2\) but treating \(\mathbb Q(\sqrt2)\) as just \(\{a+b\sqrt2\}\) without verifying field axioms/inverses (conjugates give them).
- Confusing transcendental with "very large algebraic": transcendental means *no* polynomial relation.
- Applying finite-degree linear-dependence argument to infinite extensions.
- Claiming \(\mathbb F_6\) exists because \(6\) is a number: only prime powers occur (stated theorem).

## Guided practice

- **12.G1:** Compute \((2+\sqrt2)(3-\sqrt2)\) in \(\mathbb Q(\sqrt2)\) in the form \(a+b\sqrt2\), and its inverse via conjugates.
- **12.G2:** Tower \(\mathbb Q\subseteq\mathbb Q(\sqrt3)\subseteq\mathbb Q(\sqrt3,\sqrt5)\): degrees and total.

## Chapter summary

Extensions are vector spaces; degrees multiply in towers. Algebraic elements have minimal polynomials; \(F(\alpha)\cong F[x]/(m_\alpha)\) with degree equal to \([F(\alpha):F]\). \(\mathbb Q(\sqrt2)\) is the concrete model. Finite fields \(\mathbb F_{p^n}\) exist and are unique up to isomorphism — both stated, not proved.

## Independent exercises

### A. Fluency

- **12.01:** In \(\mathbb Q(\sqrt2)\): \((3+2\sqrt2)+(1-\sqrt2)\) and \((1+\sqrt2)(1-\sqrt2)\).
- **12.02:** Minimal polynomial of \(\sqrt2\) over \(\mathbb Q\); degree \([\mathbb Q(\sqrt2):\mathbb Q]\).
- **12.03:** \(1/(1+\sqrt2)\) as \(a+b\sqrt2\).
- **12.04:** Tower degrees: \(\mathbb Q\subseteq\mathbb Q(\sqrt2)\subseteq\mathbb Q(\sqrt2,\sqrt3)\).
- **12.05:** Minimal polynomial of \(\sqrt[3]{2}\) over \(\mathbb Q\) by Eisenstein.
- **12.06:** How many elements in \(\mathbb F_{2^3}\)? Basis over \(\mathbb F_2\) if \(\mathbb F_8=\mathbb F_2[x]/(f)\), \(\deg f=3\)?

### B. Understanding

- **12.07:** Prove \(\alpha\) algebraic in a finite extension (pigeonhole on \(1,\alpha,\ldots,\alpha^n\)).
- **12.08:** Why is \([\mathbb Q(\sqrt[3]{2}):\mathbb Q]=3\) incompatible with a tower through a quadratic field? (Tower law.)
- **12.09:** A learner says \(\mathbb F_6\) should exist "by the same token as \(\mathbb F_9\)". Correct via prime powers.

### C. Error analysis

- **12.10:** A learner writes \(\pi\) algebraic over \(\mathbb Q\) "because it satisfies approximations". Distinguish approximation from exact polynomial relation.
- **12.11:** A learner computes \((1+\sqrt2)^{-1}=1-\frac{\sqrt2}{2}\) by "distributing" the inverse. Correct via conjugates.

### D. Applications

- **12.12:** Solve \((a+b\sqrt2)(c+d\sqrt2)=1\) for the inverse of \(2+3\sqrt2\) (conjugate method).
- **12.13:** \([\mathbb Q(\sqrt2,\sqrt3,\sqrt5):\mathbb Q]\): give the tower computation (each \(\sqrt p\) degree \(2\) step — assume independence of steps as here by repeated quadratic irreducibility; state the assumption).
- **12.14:** Compass-degree (stated geometric half): why does degree \(3\) obstruct doubling the cube? State which half is proved here.

### E. Transfer and review

- **12.15:** Prove \(F(\alpha)\cong F[x]/(m_\alpha)\) (evaluation kernel + first isomorphism theorem).
- **12.16:** Prove tower law for finite degrees (basis product argument, sketch).
- **12.17:** Show \(\mathbb Q(\sqrt2)\) is a field: closure under inverse via conjugates for \(a+b\sqrt2\ne0\).
- **12.18:** Minimal polynomial of \(1+\sqrt2\) over \(\mathbb Q\) (find \(f\) with rational coefficients vanishing there).
- **12.19:** Is \(\sqrt2+\sqrt3\) algebraic over \(\mathbb Q\)? Degree of \(\mathbb Q(\sqrt2+\sqrt3)\)? (Hint: it generates the biquadratic field — degree \(4\); justify via minimal polynomial computation or tower: \((\sqrt2+\sqrt3)^2=5+2\sqrt6\) gives \(\mathbb Q(\sqrt6)\subseteq\)... give degree \(4\) with reasoning.)

### F. Optional challenge

- **12.20:** State the primitive element theorem (every finite separable extension is simple) — no proof required — and give an example where two generators simplify to one: \(\mathbb Q(\sqrt2,\sqrt3)=\mathbb Q(\sqrt2+\sqrt3)\).



---

# 13. Finite Fields and Coding: 𝔽₄, 𝔽₈, Hamming Codes

**Starting point:** Chapters 11–12.

**Destination:** Compute in \(\mathbb F_4\) and \(\mathbb F_8\) built as polynomial quotients, find primitive elements, meet the discrete logarithm problem, and decode a Hamming codeword.

## Readiness check

- **13.R1:** In \(\mathbb F_2[x]/(x^2+x+1)\), compute \(\omega^2\) where \(\omega\) is the class of \(x\).
- **13.R2:** Verify \(x^2+x+1\) has no root in \(\mathbb F_2\) (hence irreducible quadratic).
- **13.R3:** In \(\mathbb F_4^{\times}\) (order \(3\)), why is every non-identity element a generator?

## 13.1 Constructing \(\mathbb F_{p^n}\)

By the stated theorem (Chapter 12), \(\mathbb F_{p^n}\cong\mathbb F_p[x]/(f)\) for irreducible \(f\) of degree \(n\). Elements are remainders of degree \(<n\) over \(\mathbb F_p\); arithmetic is polynomial arithmetic mod \(f\). Existence of irreducibles of every degree is part of the stated theorem; *finding* one is computational (test: no factor of degree \(\le n/2\)).

:::figure finite-field-f4
The four elements of \(\mathbb F_4\) as pairs \((a,b)\leftrightarrow a+b\omega\) with \(\omega^2=\omega+1\).
:::

### Worked example: \(\mathbb F_4\) arithmetic

Let \(\omega\) satisfy \(\omega^2+\omega+1=0\), i.e. \(\omega^2=\omega+1\) (characteristic \(2\): \(-\omega=\omega\)). Elements: \(0,1,\omega,\omega+1=\omega^2\).

\[
\omega\cdot\omega^2=\omega(\omega+1)=\omega^2+\omega=1.
\]

So \(\omega^{-1}=\omega^2\), \(\omega\) has multiplicative order \(3\): \(1,\omega,\omega^2\) cycle. Addition table: characteristic \(2\), so \(a+a=0\). The multiplicative group \(\mathbb F_4^{\times}\) is cyclic of order \(3\) generated by \(\omega\) — *primitive element* \(\omega\).

## 13.2 \(\mathbb F_8\): a cubic quotient

Take \(f=x^3+x+1\) over \(\mathbb F_2\) (irreducible: no roots, Chapter 11). Let \(\theta\) be the class of \(x\): \(\theta^3=\theta+1\). Powers: \(\theta^0=1\), \(\theta^1=\theta\), \(\theta^2=\theta^2\), \(\theta^3=\theta+1\), \(\theta^4=\theta^2+\theta\), \(\theta^5=\theta^2+\theta+1\), \(\theta^6=\theta^2+1\), \(\theta^7=\theta^3+\theta=\theta+1+\theta=1\). So \(\theta\) has order \(7\): primitive element of \(\mathbb F_8\), and \(\mathbb F_8^{\times}\) is cyclic of order \(7\) generated by \(\theta\). (In general \(\mathbb F_q^{\times}\) is cyclic of order \(q-1\) — stated theorem; we verify instances.)

### Worked example: finding an inverse in \(\mathbb F_8\)

Inverse of \(\theta^2+1\): it equals \(\theta^6\) above, whose inverse is \(\theta\) (since \(\theta^7=1\)). Alternatively extended Euclidean in \(\mathbb F_2[x]\) mod \(f\). Power tables are the practical method for small fields.

## 13.3 Discrete logarithms (problem, not algorithm)

Given prime \(p\) (or finite field) and generator \(g\), the **discrete logarithm problem**: given \(h=g^x\), find \(x\). Easy to compute \(g^x\); believed hard to invert for large \(p\) — the basis of Diffie–Hellman key exchange (Chapter 14, sketched). No polynomial-time classical algorithm is known (stated complexity belief, not theorem). Shor's quantum algorithm would break it — recorded as context, not developed.

### Worked example: small discrete log

\(g=2\) mod \(11\) (order \(10\)): powers \(1,2,4,8,5,10,9,7,3,6\). \(h=7\): \(x=\boxed{6}\). Brute force trivial at this size; infeasible at cryptographic sizes (\(2048\)-bit moduli, or elliptic-curve groups).

## 13.4 Error-detecting and correcting codes

A **code** is a subset \(C\) of \(\{0,1\}^n\) (binary case). The **Hamming distance** \(d(u,v)\) counts differing coordinates. Minimum distance \(d_{\min}\) governs corrections: distance \(d\) detects up to \(d-1\) errors, corrects up to \(\lfloor(d-1)/2\rfloor\).

:::figure hamming-cube
Codewords kept far apart: a received word with one flipped bit is still closest to the sent codeword.
:::

### Worked example: Hamming(7,4)

Parity-check matrix \(H\) (columns = all non-zero 3-bit vectors). Codewords are \(x\) with \(Hx^{T}=0\). Encoding \((1,0,1,1)\) data with parities gives a \(7\)-bit word; syndrome \(Hr^T\) for received \(r\) *is* the position of a single error (or \(0\) if none). We compute one decoding in Exercise 13.15 with explicit \(H\):
columns \(c_1..c_7 = 001,010,011,100,101,110,111\) (binary positions). Syndrome of error at position \(k\) equals column \(c_k\) (since received \(r=c+e_k\) gives \(Hr^T=He_k^T=c_k\)).

## 13.5 AES and SHA — a caution label

AES uses \(\mathbb F_{2^8}\) arithmetic (polynomial mod \(x^8+x^4+x^3+x+1\)) internally; SHA uses \(\mathbb F_2\)-bit operations on words, *not* finite-field arithmetic in the \(\mathbb F_{2^n}\) sense (addition there is XOR = addition in \(\mathbb F_2^n\) as a vector space, no field multiplication). This book mentions them only to prevent a common conflation; no cryptographic proof is given or claimed. Correctness/security of AES/SHA are respectively a design standard and a hash assumption — outside this volume's scope (stated).

## 13.6 Common mistakes

- Writing \(\omega^2=\omega-1\) in characteristic \(2\) (then \(-\omega=\omega\) and \(\omega-1=\omega+1\): keep one form; \(\omega^2+\omega+1=0\Rightarrow\omega^2=\omega+1\)).
- Calling every non-identity element of \(\mathbb F_8^{\times}\) primitive: \(\theta\) is; check orders (\(7\) prime here makes all non-identity primitive — in \(\mathbb F_9^{\times}\) order \(8\) not all are).
- Decoding Hamming by "majority" instead of syndrome.
- Conflating SHA's bitwise operations with \(\mathbb F_{256}\) field arithmetic.

## Guided practice

- **13.G1:** In \(\mathbb F_8\) as above, list powers \(\theta^0,\ldots,\theta^6\) and verify \(\theta^7=1\).
- **13.G2:** Discrete log: \(g=3\) mod \(17\) (primitive?). Compute \(3^x\equiv13\pmod{17}\) by powering; state \(x\).

## Chapter summary

Finite fields are polynomial quotients: \(\mathbb F_4=\mathbb F_2[x]/(x^2+x+1)\), \(\mathbb F_8=\mathbb F_2[x]/(x^3+x+1)\). Multiplicative groups are cyclic (instances verified; general theorem stated). Discrete logs are easy forward, believed hard backward. Hamming distance and syndromes turn field/vector ideas into error correction.

## Independent exercises

### A. Fluency

- **13.01:** In \(\mathbb F_4\): compute \(\omega^2\), \(\omega\cdot\omega^2\), \((\omega+1)^2\).
- **13.02:** Verify \(x^2+x+1\) irreducible over \(\mathbb F_2\).
- **13.03:** In \(\mathbb F_8\): compute \(\theta^3,\theta^4\) from \(\theta^3=\theta+1\).
- **13.04:** Order of \(\omega\) in \(\mathbb F_4^{\times}\) and of \(\theta\) in \(\mathbb F_8^{\times}\).
- **13.05:** Discrete log: powers of \(2\) mod \(11\); solve \(2^x\equiv7\).
- **13.06:** Hamming distance between \(1010\) and \(1001\); what errors detected/corrected if \(d_{\min}=3\)?

### B. Understanding

- **13.07:** Why must \(\omega^2=\omega+1\) (not \(\omega-1\)) be written consistently in char \(2\)? Show both give same element here.
- **13.08:** Explain why \(\mathbb F_8^{\times}\) elements all have order \(7\) except \(1\), and why \(\mathbb F_9^{\times}\) differs.
- **13.09:** A learner treats SHA word-XOR as \(\mathbb F_{2^{32}}\) addition in a field. State the distinction (vector space vs field multiplication).

### C. Error analysis

- **13.10:** A learner computes \(\theta^3=\theta-1\) in \(\mathbb F_8\). Correct in characteristic \(2\).
- **13.11:** A learner claims any non-identity element of \(\mathbb F_9^{\times}\) generates it. Refute: order \(8\) group has element of order \(2\) (\(-1\)).

### D. Applications

- **13.12:** AES field: \(\mathbb F_{256}=\mathbb F_2[x]/(x^8+x^4+x^3+x+1)\) (given). How many elements? Primitive element existence (stated)? One sentence on why designers chose a field: diffusion via invertible linear maps over \(\mathbb F_{256}\) mixing bytes (descriptive, no security proof claimed).
- **13.13:** Use \(\mathbb F_4\): compute \((\omega+1)^{-1}\) and \((\omega\cdot\omega^2)+1\).
- **13.14:** Barcode/check idea: a mod-\(11\) check digit catches any single-digit error because \(11\) prime makes weights invertible — connect to Chapter 2 units in one sentence.

### E. Transfer and review

- **13.15:** Hamming(7,4) decoding: \(H\) columns \(001,010,011,100,101,110,111\). Received \(r=1110110\) (positions \(1..7\)). Compute syndrome \(s=\sum\) columns where \(r_i=1\) (XOR sum = addition in \(\mathbb F_2^3\)). Positions \(1,2,3,5,6\): columns \(001\oplus010\oplus011\oplus101\oplus110\). Compute stepwise; find error position; correct \(r\).
- **13.16:** Prove \(\mathbb F_4^{\times}\) cyclic of order \(3\) (elements \(1,\omega,\omega^2\)).
- **13.17:** Show \((\omega+1)=\omega^2\) in \(\mathbb F_4\) and \((\omega+1)^2=\omega\) (Frobenius in char \(2\)).
- **13.18:** Compute \(\theta^5,\theta^6\) in \(\mathbb F_8\) and verify \(\theta^7=1\) by continuing the power table.
- **13.19:** Discrete log mod \(23\): \(g=5\). Powers: \(5^1=5,5^2=2,5^3=10,5^4=4,5^5=20,5^6=8\). Solve \(5^x\equiv8\); comment on scaling to \(2048\)-bit primes.

### F. Optional challenge

- **13.20:** Show \(\mathbb F_9\) cannot be built as \(\mathbb F_3[x]/(x^2+x+1)\) *if* that quadratic is reducible mod \(3\) — test it: values at \(0,1,2\) mod \(3\): \(1, 1+1+1=0\pmod3\) at \(x=1\): so reducible! Give a correct irreducible quadratic over \(\mathbb F_3\) instead and verify by values: try \(x^2+1\): values \(1,2,2\): irreducible. Count elements of the quotient.



---

# 14. Applications: RSA, Diffie–Hellman, Symmetry, and Complexity

**Starting point:** Chapters 2, 6, 8, 13.

**Destination:** Run textbook RSA on small numbers and prove why decryption works; sketch Diffie–Hellman; connect symmetry groups to crystallography; state coding and algebraic-complexity themes honestly.

## Readiness check

- **14.R1:** \(n=33=3\cdot11\): \(\varphi(n)=(3-1)(11-1)=20\). Pick \(e=3\): \(\gcd(3,20)=1\). Find \(d\) with \(3d\equiv1\pmod{20}\).
- **14.R2:** Encrypt \(m=4\) with \(e=3,n=33\): \(c=m^e\bmod n\).
- **14.R3:** Decrypt that \(c\) with your \(d\); verify \(c^d\bmod33=4\).

## 14.1 RSA: keys from Euler's theorem

Choose distinct primes \(p,q\); set \(n=pq\), \(\varphi(n)=(p-1)(q-1)\). Choose \(e\) coprime to \(\varphi(n)\); let \(d\) be its inverse mod \(\varphi(n)\): \(ed\equiv1\pmod{\varphi(n)}\). Public key \((n,e)\); private key \(d\) (and \(p,q\) destroyed).

**Encryption:** \(c\equiv m^e\pmod n\) for \(0\le m<n\). **Decryption:** \(m'\equiv c^d\pmod n\).

**Why it works (proved or derived).** \(m^{ed}=(m^{\varphi(n)})^k\cdot m\equiv m\pmod n\) when \(\gcd(m,n)=1\), by Euler (Chapter 2) since \(ed=1+k\varphi(n)\) for some \(k\). When \(\gcd(m,n)\ne1\), the Chinese remainder theorem (stated: \(\mathbb Z_{pq}\cong\mathbb Z_p\times\mathbb Z_q\)) reduces mod \(p\) and mod \(q\) separately; Fermat gives the result in each — details sketched, CRT labelled stated. Security *assumption*: factoring \(n\) (equivalently recovering \(\varphi(n)\)) is infeasible at chosen sizes — a stated computational belief, not a theorem. Textbook (raw) RSA is malleable and not semantically secure; real systems pad optimally (OAEP — named, not developed).

:::figure rsa-flow
Textbook RSA flow. Padding and modern schemes are essential in practice and outside this chapter's proof scope.
:::

### Worked example: \(n=33, e=3, d=7\)

\(ed=21\equiv1\pmod{20}\). \(m=4\): \(c=4^3=64\equiv31\pmod{33}\). Decrypt: \(31^7\bmod33\). Compute: \(31\equiv-2\); \((-2)^7=-128\); \(-128+132=4\). \(\boxed{4}\) recovered. Small numbers are a teaching model only — factoring \(33\) is trivial, which is exactly the security hypothesis failing at small sizes.

## 14.2 Diffie–Hellman (sketched)

Public prime \(p\), generator \(g\). Alice picks secret \(a\), sends \(g^a\bmod p\); Bob picks \(b\), sends \(g^b\). Shared secret \(g^{ab}\): Alice computes \((g^b)^a\), Bob \((g^a)^b\). Equality: associativity of powers. Security: extracting \(a\) from \(g^a\) is the discrete logarithm problem (Chapter 13). No proof of hardness is given; the scheme is sketched, labelled as resting on an unproved computational assumption. Authentication is missing in the basic sketch (man-in-the-middle) — a stated limitation, fixed by signatures in practice (named only).

### Worked example: tiny DH

\(p=23,g=5,a=6,b=15\). \(g^a=5^6\bmod23=8\) (Chapter 13 powers: \(5^6=8\)). \(g^b=5^{15}\bmod23\): \(5^2=2,5^4=4,5^8=16,5^{15}=5^8\cdot5^4\cdot5^2\cdot5=16\cdot4\cdot2\cdot5=640\bmod23=640-621=19\). Shared: \(19^6\bmod23\) vs \(8^{15}\bmod23\) — both equal \(5^{90}\); since \(5^{22}\equiv1\), \(5^{90}=5^{90-88}=5^2=2\). Shared secret \(\boxed{2}\). (Verification by exponents mod \(22\) uses Fermat — check in Exercise 14.09.)

## 14.3 Symmetry and crystallography

Crystal symmetry groups are subgroups of the Euclidean group \(E(2)\) (rotations, reflections, translations, glide reflections) in the plane. **Crystallographic restriction (stated):** a lattice in the plane admits rotational symmetries only of orders \(1,2,3,4,6\) — no \(72^\circ\)-type \(5\)-fold symmetry of a periodic tiling. (Proof omitted; idea: rotation must permute lattice points, forcing trace integrality, hence \(2\cos\theta\) an integer.) Full classification: \(17\) wallpaper groups (stated). This chapter uses the restriction as a labelled stated theorem with its mechanism sketched.

:::figure crystallography
A periodic tiling: symmetry group combines translations with the point group of the tile (here square symmetries).
:::

## 14.4 Coding theory beyond Hamming

Chapter 13's Hamming codes are the first linear codes. Reed–Solomon codes evaluate polynomials over \(\mathbb F_{256}\) (Chapter 13 field) — used in QR codes and CDs (descriptive). General theory (BCH, LDPC, polar codes) is beyond scope; the algebraic core taught here — finite fields, polynomial evaluation, distance — is the same core. State of the art named, not developed.

## 14.5 Algebraic complexity (theme with honest limits)

Cayley tables and multiplication algorithms: Strassen's algorithm (1969) multiplies \(n\times n\) matrices in \(O(n^{2.81})\) operations instead of naive \(O(n^3)\) — stated result; fast matrix multiplication is an active research area with exponents approaching \(2\) known (stated). Polynomial multiplication via FFT achieves \(O(n\log n)\) (stated application of roots of unity in \(\mathbb C\) / finite fields). These are recorded as *stated results with named methods*, not proved — the FFT proof belongs to a numerical-methods volume.

## 14.6 Common mistakes

- Presenting textbook RSA as production-ready secure encryption.
- Claiming factoring-hardness is proved (it is a stated belief/assumption).
- Forgetting \(m<n\) requirement in RSA worked examples.
- Asserting DH needs no authentication (sketch limitation).
- Citing \(5\)-fold lattice symmetry as possible (crystallographic restriction forbids, stated).

## Guided practice

- **14.G1:** RSA with \(p=5,q=11\): \(n=55\), \(\varphi=40\), \(e=3\). Find \(d\); encrypt \(m=9\); decrypt.
- **14.G2:** Verify the DH shared-secret equality in the worked example by direct modular computation of \(19^6\bmod23\) and \(8^{15}\bmod23\) stepwise (squaring method).

## Chapter summary

RSA correctness is Euler's theorem (plus CRT, stated); security is a factoring assumption. Diffie–Hellman correctness is power associativity; security is discrete-log hardness (assumed). Symmetry groups classify crystals (restriction stated). Coding and fast algorithms rest on the same fields and polynomials — existence of fast methods stated, proofs deferred.

## Independent exercises

### A. Fluency

- **14.01:** \(n=33,e=3\): find \(d\) mod \(\varphi(33)=20\).
- **14.02:** Encrypt \(m=4\) (\(c=31\) showed in text) — decrypt directly: \(31^7\bmod33\) via \(31\equiv-2\).
- **14.03:** DH tiny: \(p=23,g=5\): compute \(g^6\bmod23\).
- **14.04:** \(|G|=60\) (Chapter 8): Sylow data for \(5\)-Sylows; connect to \(A_5\) simplicity (stated, Ch. 6): index-\(2\) subgroup of \(A_5\) impossible because normal+simple.
- **14.05:** RSA constraint: why must \(m<n\)? Give failure example \(m=40,n=33\).
- **14.06:** Crystallographic orders allowed in plane lattices (stated list).

### B. Understanding

- **14.07:** Prove \(c^d\equiv m\pmod n\) for RSA when \(\gcd(m,n)=1\) using Euler.
- **14.08:** Explain why textbook RSA is malleable: \((m_1m_2)^e=c_1c_2\) — one sentence.
- **14.09:** Verify DH worked example shared secret \(=2\) by exponent arithmetic mod \(22\) (Fermat): \(ab=90\equiv2\pmod{22}\).

### C. Error analysis

- **14.10:** A learner declares RSA "provably secure because factoring is hard". Correct the epistemic status (assumption vs proof).
- **14.11:** A learner encrypts \(m=40\) with \(n=33\) and expects decryption to return \(40\). Show what actually returns and why.

### D. Applications

- **14.12:** Full RSA cycle: \(p=3,q=11,e=7\): \(\varphi=20\), \(d=3\) (\(21\equiv1\)). Encrypt \(m=2\); decrypt.
- **14.13:** DH with \(p=11,g=2,a=3,b=5\): messages and shared secret.
- **14.14:** Tiles: a hexagonal tiling's symmetry includes \(60^\circ\) rotations (order \(6\), allowed) — name the point-group element; why is a pentagonal periodic tiling impossible (stated restriction)?

### E. Transfer and review

- **14.15:** Prove RSA decryption via CRT for \(\gcd(m,n)>1\) (sketch both primes separately, CRT stated).
- **14.16:** Show DH shared secrets agree: \((g^b)^a=(g^a)^b=g^{ab}\) in \(\mathbb Z_p^{\times}\).
- **14.17:** State the crystallographic restriction precisely (plane lattice, rotation orders \(1,2,3,4,6\)) and its trace idea in two sentences.
- **14.18:** Reed–Solomon idea in one paragraph: encode message as polynomial over \(\mathbb F_{256}\), evaluate at more points than degree; distance \(=n-k+1\) (state; no proof required beyond evaluation-agreement argument sketch).
- **14.19:** Naive vs Strassen matrix multiplication exponents (stated): \(3\) vs \(\approx2.81\); why does this book not prove Strassen? (Scope statement.)

### F. Optional challenge

- **14.20:** Textbook RSA signature idea: sign by \(s=m^d\bmod n\), verify \(s^e\equiv m\). Explain forgery difficulty as factoring assumption (stated) and malleability caveat.



---

# 15. Structure and Classification: Homomorphisms as a Lens

**Starting point:** Chapters 4–8, 13.

**Destination:** Read groups through homomorphisms and invariants, perform mini-classifications (orders \(4,6,8\) abelian; groups of order \(p\)), and understand why full classification is hard.

## Readiness check

- **15.R1:** Two groups of order \(4\): \(\mathbb Z_4\) and \(\mathbb Z_2\times\mathbb Z_2\). Name an invariant distinguishing them.
- **15.R2:** Why is every group of prime order cyclic? (One line from Chapter 4.)
- **15.R3:** \(|G|=6\). By Sylow (stated), which subgroup orders are guaranteed?

## 15.1 Homomorphisms as the lens

Each chapter's maps were structure-respecting transformations: determinant, sign, evaluation, projection to quotients. The **first isomorphism theorem** \(G/\ker\varphi\cong\operatorname{im}\varphi\) says every homomorphism is, up to isomorphism, a quotient map onto a subgroup. Classification strategy everywhere in algebra: find the right homomorphisms, read kernels and images, and the structure is laid bare.

### Worked example: abelian groups of order \(4\)

Element orders must divide \(4\) (Lagrange). Cases: some element of order \(4\) \(\Rightarrow\) cyclic \(\mathbb Z_4\). All elements order \(\le2\) \(\Rightarrow\) \(\mathbb Z_2\times\mathbb Z_2\) (pick two independent order-\(2\) elements; they generate \(4\) elements). Exactly two abelian types — and both occur. Invariant used: *number of elements of order \(2\)* (\(1\) vs \(3\)).

## 15.2 Invariants: necessary, rarely sufficient alone

An **invariant** is a property preserved under isomorphism: order, abelian-ness, number of elements of each order, centre size, number of subgroups of each order. Different invariants prove non-isomorphism; equal invariants do *not* in general prove isomorphism (e.g. \(\mathbb Z_4\times\mathbb Z_2\) vs \(\mathbb Z_4\times\mathbb Z_4\)-part distinctions need finer invariants; two non-isomorphic groups can share many counts). Classification needs canonical forms, not single numbers.

### Worked example: distinguishing \(\mathbb Z_6\) from \(S_3\)

Both order \(6\). \(S_3\) is non-abelian; \(\mathbb Z_6\) abelian. Abelian-ness is an invariant: non-isomorphic. Finer: \(\mathbb Z_6\) has one element of order \(2\), \(S_3\) has three transpositions of order \(2\).

## 15.3 Mini-classifications

**Order \(p\) (prime):** cyclic \(\mathbb Z_p\) (Chapter 4). **Order \(4\):** \(\mathbb Z_4\), \(\mathbb Z_2\times\mathbb Z_2\) (both abelian — proved by element-order cases as above: either an element of order \(4\) giving \(\mathbb Z_4\), or exponent \(2\), which forces abelian by 15.17).

**Abelian order \(6\):** exactly one type, \(\mathbb Z_6\) (Chapter 8). **All groups of order \(6\):** exactly two types: \(\mathbb Z_6\) and \(S_3\) (proved-or-derived sketch): Sylow (stated) gives normal \(3\)-Sylow; if also normal \(2\)-Sylow with commuting generators, cyclic; else the involution inverts the \(3\)-cycle subgroup (conjugation action on \(\langle a\rangle\) by element of order \(2\) must send \(a\mapsto a^{-1}\) since \(\operatorname{Aut}(\mathbb Z_3)\) has order \(2\)), giving \(S_3\). We present this as a *sketch using stated Sylow* — honest bookkeeping again.

**Abelian order \(8\):** three types (Chapter 8): \(\mathbb Z_8,\mathbb Z_4\times\mathbb Z_2,\mathbb Z_2^3\).

## 15.4 Why classification is hard in general

Finite abelian groups: classified by the stated structure theorem (Chapter 8) — prime-power parts with partitions. Finite simple groups: classified (stated, enormous proof — tens of thousands of pages, completed 2004-ish literature) into cyclic \(p\), alternating \(A_n\) (\(n\ge5\)), Lie type, and \(26\) sporadics. We *state* this classification's existence and shape; nothing here proves it. General groups of arbitrary order admit no usable list. Rings/fields: \(\mathbb Q\)-algebra classification splits by characteristic and transcendence degree — mentioned as terrain, not developed.

**Stated classification (labelled).** "Classification of finite simple groups" is a landmark theorem proved by a community effort; it is **stated-not-proved** in this volume, as are Sylow, \(A_n\) simplicity, finite abelian structure, and \(\mathbb F_{p^n}\) existence/uniqueness. The book's discipline: every such use is flagged.

## 15.5 Homomorphisms between familiar objects (table in prose)

\(\det:GL_2(\mathbb R)\to\mathbb R^{\times}\) (kernel \(SL_2\)); \(\operatorname{sgn}:S_n\to\{\pm1\}\) (kernel \(A_n\)); \(\mathrm{ev}_a:\mathbb Q[x]\to\mathbb Q\) (kernel \((x-a)\)); reduction \(\mathbb Z\to\mathbb Z_n\) (kernel \(n\mathbb Z\)); Frobenius \(x\mapsto x^p\) in characteristic \(p\) (Chapter 9) — a ring homomorphism (injective on a domain). Each was verified operation-by-operation in earlier chapters; the lens is uniform.

:::figure invariant-lens
Structures pass through homomorphisms to invariants. Isomorphic objects share all invariants; the converse needs classification, not one number.
:::

## 15.6 Common mistakes

- "Same order \(\Rightarrow\) isomorphic" (false: \(\mathbb Z_4\) vs \(\mathbb Z_2\times\mathbb Z_2\)).
- "Same invariant \(\Rightarrow\) isomorphic" (invariants are necessary conditions).
- Quoting the finite-simple classification as proved here.
- Forgetting that a mini-classification proof must show both *exhaustiveness* (no other types) and *realisation* (each type occurs).

## Guided practice

- **15.G1:** Classify abelian groups of order \(4\) by element-order cases, naming the invariant used.
- **15.G2:** Show \(\mathbb Z_6\not\cong S_3\) by two independent invariants.

## Chapter summary

Homomorphisms reveal structure through kernels and images. Invariants obstruct isomorphism; classification (canonical forms) proves it. Mini-classifications at orders \(4,6,8\) are within reach; the great classifications (abelian structure, simple groups) are stated with their hard proofs honestly flagged.

## Independent exercises

### A. Fluency

- **15.01:** Invariant distinguishing \(\mathbb Z_4\) from \(\mathbb Z_2\times\mathbb Z_2\): count elements of order \(2\) in each.
- **15.02:** Groups of order \(p\) (prime): unique type and name.
- **15.03:** Abelian groups of order \(6\): number of types.
- **15.04:** Abelian groups of order \(8\): list the three types.
- **15.05:** Kernel of \(\det:GL_2(\mathbb R)\to\mathbb R^{\times}\)?
- **15.06:** Why is \(\mathbb Z_6\not\cong S_3\)? (Abelian invariant.)

### B. Understanding

- **15.07:** Explain "invariants are necessary, not sufficient" for isomorphism.
- **15.08:** In the order-\(6\) sketch, why must the involution act by \(a\mapsto a^{-1}\) on the normal \(\langle a\rangle\) of order \(3\)?
- **15.09:** A learner says classification of finite simple groups is "proved in Chapter 8". Correct the bookkeeping: Sylow \(\ne\) CFSG; both stated here.

### C. Error analysis

- **15.10:** A learner concludes two groups are isomorphic because both have \(3\) elements of order \(2\). Why is the inference invalid in general? (State what would be needed: a verified isomorphism or a classification theorem.)
- **15.11:** A learner "classifies" groups of order \(4\) as only \(\mathbb Z_4\). Exhibit the missing type and its invariant profile.

### D. Applications

- **15.12:** Determine the abelian type of \((\mathbb Z_8^{\times},\cdot)=\{1,3,5,7\}\) (all self-inverse — Chapter 9). Which of the three order-\(8\) abelian types is it?
- **15.13:** Frobenius \(x\mapsto x^2\) on \(\mathbb F_4\): automorphism? Compute images of \(1,\omega,\omega^2\).
- **15.14:** \(SL_2\) as kernel of \(\det\): why is \(\det\) surjective onto \(\mathbb R^{\times}\)? (Hint: \(\operatorname{diag}(t,1)\).)

### E. Transfer and review

- **15.15:** Prove: a group of order \(4\) is \(\mathbb Z_4\) or \(\mathbb Z_2\times\mathbb Z_2\). (Hint: element orders divide \(4\). If some element has order \(4\) the group is cyclic. Otherwise exponent \(2\), and exponent-\(2\) groups are abelian by 15.17 — pick two independent order-\(2\) elements.)
- **15.16:** Sketch the order-\(6\) classification using stated Sylow, marking each stated step.
- **15.17:** Show exponent-\(2\) groups are abelian: \((ab)(ab)=e\Rightarrow ab=(ab)^{-1}=b^{-1}a^{-1}=ba\).
- **15.18:** Count abelian types of order \(p^2\) (\(p\) prime) via stated structure: \(\mathbb Z_{p^2}\), \(\mathbb Z_p\times\mathbb Z_p\).
- **15.19:** Explain how \(\mathbb Q[x]\)-evaluation kernels \((x-a)\) are the degree-\(1\) maximal ideals (Chapter 10), and what the higher-degree maximal ideals \((f)\) correspond to.

### F. Optional challenge

- **15.20:** State (without proof) the classification of finite simple groups in one sentence listing the families, and one reason its proof cannot fit in a first course (scale). Label: stated.



---

# 16. Synthesis: Comparing Structures, Proof Strategies, and Bridges Onward

**Starting point:** Chapters 1–15.

**Destination:** Compare groups, rings, and fields in one table; deploy a proof-strategy checklist; catalogue the volume's common errors; and see — without developing — Galois theory and representation theory on the horizon.

## Readiness check

- **16.R1:** \(A_4\) order \(12\): name one subgroup order guaranteed by Sylow (stated) and one order Lagrange permits but no subgroup attains.
- **16.R2:** \(\mathbb F_2[x]/(x^2+x+1)\): name, number of elements, characteristic.
- **16.R3:** State the first isomorphism theorem for groups in one line.

## 16.1 The structures compared

| Feature | Group \((G,\cdot)\) | Ring \((R,+,\cdot)\) | Field \((F,+,\cdot)\) |
|---|---|---|---|
| Additive structure | — (single op) | abelian group, \(0\), inverses | abelian group, \(0\), inverses |
| Second operation | — | associative, distributive | commutative, inverses for \(\ne0\) |
| Canonical quotient | \(G/N\), \(N\triangleleft G\) | \(R/I\), \(I\) ideal | — (field quotients by \(\{0\}\), \(F\) only) |
| Homomorphism kernels | normal subgroups | ideals | ideals (\(0\) or whole) |
| Examples | \(S_n,\mathbb Z_n,D_n\) | \(\mathbb Z,\mathbb Z_n,M_2(\mathbb R)\) | \(\mathbb Q,\mathbb F_p,\mathbb F_{p^n}\) |
| Commutativity | not required | not required (assumed here unless said) | required |

Read the table by columns of *extra demands*: each step adds verifiable laws and removes pathologies (zero divisors disappear from domains to fields; non-normal subgroups are excluded from quotients). Maximal ideals are where fields appear as quotients; normal subgroups are where groups shrink cleanly.

:::figure structure-ladder
From \(\mathbb Z\) upward: groups first, then rings with two operations, then fields with division.
:::

## 16.2 Proof-strategy guide (use in order)

1. **Name the structure and operations exactly.** Set, operation(s), notation (additive/multiplicative). Half of all errors die here.
2. **Check closure first.** A single escape from the set ends the discussion.
3. **Axioms one by one**, with a witness when one fails (an element, a pair, a triple).
4. **For maps, verify preservation for all inputs** from the defining formula — never from samples.
5. **Reduce to known cases:** cosets for counting (Lagrange), kernels for injectivity, degrees for extensions, cycle type for permutations.
6. **Label every borrowed theorem:** proved-or-derived here, or stated-not-proved (Sylow, simplicity of \(A_n\), finite abelian structure, \(\mathbb F_{p^n}\) existence/uniqueness, CFSG shape).
7. **Distinguish equality from isomorphism** in every conclusion sentence.

### Worked example: strategy on a new claim

Claim: "\((\mathbb Z_6^{\times},\cdot)\cong\mathbb Z_2\)." Strategy: both order \(2\) (Chapter 2 units \(\{1,5\}\)). \(\mathbb Z_6^{\times}\): \(5^2\equiv1\), exponent \(2\). \(\mathbb Z_2\) cyclic (generator \(1\)). Unique group of order \(2\) (Chapter 15 order-\(p\) case, proved): isomorphism is forced. Exhibit it anyway: \(0\mapsto1,1\mapsto5\). Conclusion sentence uses \(\cong\), not \(=\).

## 16.3 Common-errors catalogue (from Chapters 1–15)

- Closure skipped; commutativity presumed; identity assumed to be \(0\)/\(1\).
- Homomorphism "verified" on samples; only one operation checked for rings.
- Lagrange's converse asserted (counterexample \(A_4\), order \(6\)).
- Left/right cosets conflated; quotient formed by non-normal subgroup.
- Isomorphism written as equality.
- Irreducibility verdicts without naming the coefficient ring; mod-\(p\) test used backwards.
- Sylow / simplicity / structure theorems cited without the stated label.
- Characteristic \(0\) confused with "no characteristic"; degree additivity used over non-domains.

Each catalogue item was met, with a counterexample, in its home chapter. Review by re-solving its exercise, not by re-reading.

## 16.4 Bridge: Galois theory (tour only)

Galois theory attaches to a polynomial extension \(K/F\) the group of field automorphisms fixing \(F\) — homomorphisms again, now of fields. It explains *why* \(x^5+\cdots\) resists radical solutions (via simplicity of \(A_5\), stated Chapter 6) and turns compass impossibilities (Chapter 12) into group statements. **Not developed here:** no Galois correspondence is stated precisely or proved; the bridge is motivational only, labelled as such.

## 16.5 Bridge: representation theory (tour only)

Representation theory studies homomorphisms \(G\to GL_n\): a group acting linearly. Fourier analysis on finite abelian groups is its abelian case (characters = homomorphisms to \(\mathbb C^{\times}\); stated). Burnside-style counting (Chapter 7) generalises to character tables. **Not developed here** beyond this paragraph.

## 16.6 Where to go next

Suggested routes (no prerequisites assumed beyond this volume): a proof-based group theory course (Sylow proofs, \(A_n\) simplicity), a Galois theory text building on Chapter 12's language, commutative algebra (ideals, primary decomposition) from Chapter 10, and coding/number theory applications from Chapters 13–14. Each assumes the labelling discipline of Section 16.2 — keep it.

## Guided practice

- **16.G1:** Apply the 7-step strategy to: "Is \((\mathbb Q_{>0},\cdot)\) a group?" (steps 1–3, conclusion with \(\cong\) language where apt).
- **16.G2:** Give the one-line verdicts (with stated labels) for: subgroup of order \(6\) in \(A_4\); \(\mathbb F_{32}\) existence; simplicity of \(A_5\).

## Chapter summary

Groups, rings, and fields form a ladder of verified laws. The strategy checklist — name, closure, axioms, preservation, reduction, labels, \(\cong\) vs \(=\) — is the volume's transferable skill. Galois and representation theory are visible horizons, explicitly not developed.

## Independent exercises

### A. Fluency

- **16.01:** Sylow-guaranteed vs Lagrange-permitted-but-absent orders in \(A_4\) (order \(12\)): name one of each kind.
- **16.02:** \(\mathbb F_2[x]/(x^2+x+1)\): name and element count.
- **16.03:** First isomorphism theorem (groups) in one line.
- **16.04:** \((\mathbb Q_{>0},\cdot)\): identity and inverse of \(3/4\); group or not?
- **16.05:** Maximal ideal–field quotient correspondence in \(\mathbb Z\): \((p)\), \(p\) prime.
- **16.06:** Order of \((123)(45)\) in \(S_5\) and its sign.

### B. Understanding

- **16.07:** Explain the ladder: what extra law turns a ring into a field, and what disappears?
- **16.08:** Why does the strategy insist on closure before axioms?
- **16.09:** A learner writes "\(G/N=G/\ker\varphi\) hence \(=H\)". Untangle the two isomorphisms/equalities.

### C. Error analysis

- **16.10:** Classify the error: "checked \(\varphi\) on five pairs, so \(\varphi\) is a homomorphism" (strategy step violated).
- **16.11:** Classify: "Sylow's theorems (proved in Chapter 8)". Correct the label: which chapters state-not-prove what? List the volume's stated-not-proved theorems.

### D. Applications

- **16.12:** Strategy in action: decide whether \(\mathbb Z\) with \(a*b=a+b+1\) is abelian (compute \(a*b\) vs \(b*a\) directly).
- **16.13:** Bridge check: name the two future theories (16.4–16.5) and one core idea each in a phrase ("automorphisms fixing \(F\)"; "homomorphisms \(G\to GL_n\)").
- **16.14:** Compute in \(\mathbb F_4\): \((\omega+1)^2+\omega\) given \(\omega^2=\omega+1\) char \(2\).

### E. Transfer and review

- **16.15:** Write the full comparison-table row for "quotient": groups, rings, fields.
- **16.16:** Prove \((\mathbb Q_{>0},\cdot)\) is a group (strategy steps 1–3 complete).
- **16.17:** From the errors catalogue (16.3), pick errors involving \(A_4\) and \(\mathbb F\)-existence; state the correct labelled facts.
- **16.18:** Show \(\mathbb Z_6^{\times}\cong\mathbb Z_2\) by strategy (worked example imitated with explicit map).
- **16.19:** Trace one idea through three chapters: kernels — groups (5), rings (10), fields/ideals (10–12). Two sentences per link.

### F. Optional challenge

- **16.20:** Write a one-paragraph "bridge memo": what Galois theory would need from this volume (minimal polynomials, towers, \(A_n\) simplicity stated) and what it would add (automorphism groups). No new theorems proved; labels required.



---

# Quick Reference · Glossary and Symbols

## Groups

**Group axioms:** closure; associativity \((ab)c=a(bc)\); identity \(e\); inverses \(a^{-1}\). Identity and inverses are unique. Abelian: \(ab=ba\).

\[
\operatorname{ord}(a)=\text{smallest }k>0\text{ with }a^k=e.
\]

**One-step subgroup test:** non-empty \(H\subseteq G\) is a subgroup iff \(ab^{-1}\in H\) for all \(a,b\in H\).

**Lagrange:** \(|H|\mid|G|\) for \(H\le G\) finite; \(\operatorname{ord}(a)\mid|G|\). Converse false: \(A_4\) (order \(12\)) has no subgroup of order \(6\).

**Cosets:** \(gH\) (left), \(Hg\) (right). They partition \(G\) into blocks of size \(|H|\); index \([G:H]=|G|/|H|\).

## Homomorphisms and quotients

\[
\varphi(ab)=\varphi(a)\varphi(b)\ \forall a,b.
\]

Consequences: \(\varphi(e)=e\), \(\varphi(a^{-1})=\varphi(a)^{-1}\). Injective iff \(\ker\varphi=\{e\}\). Kernel is normal; image is a subgroup.

**Normal:** \(gNg^{-1}=N\) for all \(g\), i.e. \(gN=Ng\). Quotient \(G/N\) exists (operation well-defined) iff \(N\triangleleft G\).

**First isomorphism theorem (groups and rings):**

\[
G/\ker\varphi\;\cong\;\operatorname{im}\varphi.
\]

Isomorphism is not equality: \(G/N\) is a set of cosets.

## Permutations

Disjoint-cycle decomposition is unique up to factor order. Order \(=\operatorname{lcm}\) of cycle lengths. A \(k\)-cycle has sign \((-1)^{k-1}\). \(A_n=\ker(\operatorname{sgn})\), \(|A_n|=n!/2\). Conjugacy in \(S_n\) = same cycle type. Composition right-to-left.

**Stated, not proved:** \(A_n\) simple for \(n\ge5\).

## Actions

\[
|\operatorname{Orb}(x)|\cdot|\operatorname{Stab}(x)|=|G|.
\]

**Burnside:** \(\#\text{orbits}=\frac1{|G|}\sum_{g}|\operatorname{Fix}(g)|\). **Cayley:** \(G\hookrightarrow S_{|G|}\) via left multiplication (isomorphism onto a subgroup).

## Products, abelian structure, Sylow (stated)

\(\operatorname{ord}(a,b)=\operatorname{lcm}(\operatorname{ord}a,\operatorname{ord}b)\). \(\mathbb Z_m\times\mathbb Z_n\) cyclic iff \(\gcd(m,n)=1\).

**Stated, not proved:** finite abelian groups are products of prime-power cyclics (unique). Sylow: \(p\)-Sylows exist, are conjugate, and \(n_p\equiv1\pmod p\), \(n_p\mid m\) where \(|G|=p^km\).

## Rings, domains, fields

Ring: abelian additive group; associative multiplication; distributivity. **Domain:** no zero divisors. **Field:** every non-zero element invertible. **Characteristic:** least \(n>0\) with \(n\cdot1=0\), else \(0\). Char \(p\): \((a+b)^p=a^p+b^p\).

Division in \(F[x]\): \(f=qg+r\), \(\deg r<\deg g\), unique over a field.

## Ideals and quotient rings

Ideal: additive subgroup with \(RI\subseteq I\). \(R/I\) via cosets. \(\ker\varphi\) is an ideal for ring homomorphisms.

\[
M\text{ maximal}\iff R/M\text{ field},\qquad P\text{ prime}\iff R/P\text{ domain}.
\]

In \(\mathbb Z\): \((p)\) maximal for prime \(p\); \((6)\) neither.

## Polynomials over \(\mathbb Q\)

**Factor theorem:** \((x-\alpha)\mid f\iff f(\alpha)=0\). Degree-\(n\) polynomial over a field: at most \(n\) roots.

**Rational root test:** root \(p/q\) (lowest terms) \(\Rightarrow p\mid a_0,\ q\mid a_n\).

**Eisenstein (stated):** prime \(p\) dividing all non-leading coefficients, \(p\nmid a_n\), \(p^2\nmid a_0\) \(\Rightarrow\) irreducible over \(\mathbb Q\).

**Mod-\(p\) test:** \(\bar f\) irreducible over \(\mathbb F_p\) (degree preserved) \(\Rightarrow f\) irreducible over \(\mathbb Q\). Uses Gauss's lemma (stated): \(\mathbb Q\)-factorisation of integer polynomials clears to \(\mathbb Z\). Converse false (\(x^4+1\) mod \(2\)).

\(F[x]\) is Euclidean, a PID, a UFD; GCDs by Euclid's algorithm.

## Field extensions

\([L:F]=[L:K][K:F]\). \(\alpha\) algebraic iff \(f(\alpha)=0\) for some non-zero \(f\in F[x]\). Minimal polynomial \(m_\alpha\): monic irreducible, least degree, unique.

\[
F(\alpha)\cong F[x]/(m_\alpha),\qquad [F(\alpha):F]=\deg m_\alpha.
\]

**Stated, not proved:** a field \(\mathbb F_{p^n}\) exists for every prime power \(p^n\), unique up to isomorphism; \(\mathbb F_{p^n}^{\times}\) is cyclic of order \(p^n-1\).

Examples: \(\mathbb F_4=\mathbb F_2[x]/(x^2+x+1)\), \(\omega^2=\omega+1\), \(\omega^3=1\). \(\mathbb F_8=\mathbb F_2[x]/(x^3+x+1)\), \(\theta^3=\theta+1\), \(\theta^7=1\).

## Mod arithmetic essentials

\(a\) is a unit mod \(n\) iff \(\gcd(a,n)=1\). Euler: \(a^{\varphi(n)}\equiv1\pmod n\) for units. Fermat: \(a^{p-1}\equiv1\pmod p\) (\(p\nmid a\)). \(ax\equiv b\pmod n\) solvable iff \(\gcd(a,n)\mid b\) (then \(\gcd(a,n)\) solutions).

## Glossary

- **Abelian:** operation commutes.
- **Normal subgroup / ideal:** kernel-type subset; quotient by it is well-defined.
- **Cyclic:** generated by one element.
- **Coset:** translate \(gH\) (or \(Hg\)) of a subgroup.
- **Kernel:** elements sent to the identity (\(0\) for rings).
- **Order of an element:** least \(k>0\) with \(a^k=e\) (or \(\infty\)).
- **Stabiliser / orbit:** subgroup fixing \(x\) / set reached from \(x\) under an action.
- **Zero divisor:** non-zero \(a\) with \(ab=0\) for some non-zero \(b\).
- **Characteristic:** additive order of \(1\) in the ring.
- **Irreducible:** cannot factor into two non-constants (ring named!).
- **Minimal polynomial:** least monic polynomial vanishing at an algebraic element.
- **Primitive element (finite field):** generator of \(\mathbb F_q^{\times}\).
- **Hamming distance:** number of differing coordinates.

## Proof-status labels used

- **Proved or derived:** an argument is supplied in the chapter.
- **Stated, not proved:** a standard deep theorem is stated with hypotheses and applied (Sylow; simplicity of \(A_n\), \(n\ge5\); finite abelian structure; \(\mathbb F_{p^n}\) existence/uniqueness and cyclicity of \(\mathbb F_q^{\times}\); Gauss's lemma; crystallographic restriction; shape of the finite simple classification; hardness beliefs in cryptography).
- **Numerical / finite check:** a script verifies a finite instance (axioms on a listed set, a factorisation, a table). It does not prove a general statement.
- **Sketch:** the main line is given; a stated theorem or omitted routine step completes it.


---

# Worked Solutions


---

## Chapter 1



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


---

## Chapter 2



**2.R1** \(100=14\cdot7+2\), so \(\boxed{q=14,r=2}\).

**2.R2** \(\boxed{1,2,3,4,6,12}\).

**2.R3** \(2x\equiv4\): \(x=2\) (\(4\)) and \(x=5\) (\(10\equiv4\)). So \(\boxed{x\equiv2,5}\), two solutions \(=\gcd(2,6)\).

**2.G1** \(1071=2\cdot462+147\); \(462=3\cdot147+21\); \(147=7\cdot21+0\). So \(\gcd=\boxed{21}\).

**2.G2** \(36=7\cdot5+1\), so \(1=36-7\cdot5\), giving \(5^{-1}\equiv\boxed{-7\equiv29}\pmod{36}\). Verify: \(5\cdot29=145=4\cdot36+1\).

**2.01** \(-17=(-4)\cdot5+3\), remainder \(\boxed{3}\).

**2.02** As in the worked example, \(\boxed{21}\).

**2.03** From Section 2.3: \(-3\cdot7+2\cdot11=1\), so \(\boxed{u=-3,v=2}\).

**2.04** \(7^{2026}\equiv7^6\equiv\boxed{4}\pmod{11}\) as computed in the worked example.

**2.05** Units coprime to \(12\): \(\boxed{\{1,5,7,11\}}\), four of them.

**2.06** \(2x\equiv4\pmod6\) for \(x=2\) (\(4\)) and \(x=5\) (\(10\equiv4\)): \(\boxed{x\equiv2,5}\).

**2.07** Remainders form a strictly decreasing sequence of non-negative integers, so it must reach \(0\).

**2.08** Take \(n=6\), \(a=2\): \(\varphi(6)=2\) but \(2^2=4\not\equiv1\pmod6\). Without coprimality, powers need not cycle back to \(1\) — \(2\) never becomes \(1\) mod \(6\).

**2.09** \(3x\equiv1\pmod{12}\) means \(3x-12y=1\), impossible since \(3\) divides the left side (equivalently \(\gcd(3,12)=3\nmid1\)). By Bézout, combinations of \(3\) and \(12\) are exactly the multiples of \(3\).

**2.10** Cancellation of \(2\) mod \(6\) is unjustified because \(\gcd(2,6)=2\ne1\): \(2\) is not a unit mod \(6\). Indeed \(2\cdot1\equiv2\cdot4\pmod6\) (both sides \(\equiv2\)) yet \(1\not\equiv4\pmod6\), so cancelling \(2\) would give a false conclusion.

**2.11** Correct remainder is \(\boxed{3}\) with quotient \(-4\). The learner allowed a negative remainder, violating the convention \(0\le r<|b|\) that makes remainders unique.

**2.12** \(9+100=109=9\cdot12+1\), so \(\boxed{1}\) o'clock.

**2.13** Numbers \(\equiv3\pmod{11}\): \(3,14,25,36,47,\ldots\), with remainders mod \(5\) equal to \(3,4,0,1,2\) respectively. The first with remainder \(2\) mod \(5\) is \(47\) (and \(47\bmod 11=3\)). Smallest positive \(\boxed{47}\).

**2.14** If \(11\mid a\), both sides \(0\). Else Fermat gives \(a^{10}\equiv1\), multiply by \(a\): \(a^{11}\equiv a\).

**2.15** Since \(p\nmid a\) and \(p\) prime, \(\gcd(p,a)=1\). Bézout: \(up+va=1\). Multiply by \(b\): \(b=upb+vab\). Both terms on the right are divisible by \(p\) (second because \(p\mid ab\)), so \(p\mid b\).

**2.16** Write \(d=\gcd(a,n)\), \(a=da'\), \(n=dn'\) with \(\gcd(a',n')=1\). Then \(ax\equiv0\pmod n\iff n'\mid x\), i.e. \(x\equiv0,n',2n',\ldots,(d-1)n'\): exactly \(\boxed{d}\) solutions.

**2.17** \(360=2^3\cdot3^2\cdot5\). \(\varphi(360)=360(1-\tfrac12)(1-\tfrac13)(1-\tfrac15)=360\cdot\tfrac12\cdot\tfrac23\cdot\tfrac45=\boxed{96}\).

**2.18** \(10\equiv1\pmod9\) gives \(10^k\equiv1\), so \(100\equiv1\): a number is congruent to its digit sum mod \(9\).

**2.19** \(\gcd=21\) (G1). Back-substitute: \(21=462-3\cdot147=462-3(1071-2\cdot462)=7\cdot462-3\cdot1071\). So \(\boxed{u=-3,v=7}\).

**2.20** \(6!=720\); \(720=102\cdot7+6\), so \(6!\equiv\boxed{-1}\pmod7\), as Wilson predicts.


---

## Chapter 3



**3.R1** \(5+2=7\equiv0\), so \(\boxed{2}\).

**3.R2** \(A^2=\begin{pmatrix}1&4\\0&1\end{pmatrix}\).

**3.R3** Inverses fail: \(2\) has no multiplicative inverse mod \(6\) (multiples of \(2\) are \(0,2,4\)). Closure, associativity, identity \(1\) hold, so \(\boxed{\text{not a group}}\).

**3.G1** \(\mathbb Z_5^{\times}=\{1,2,3,4\}\), order \(\boxed{4}\); inverses: \(1^{-1}=1\), \(2^{-1}=3\) (\(2\cdot3=6\equiv1\)), \(3^{-1}=2\), \(4^{-1}=4\) (\(16\equiv1\)). Multiplicative mod prime \(5\): closed, associative, identity \(1\) — all units, so a group.

**3.G2** \((rs)(r^2s)=r(sr^2)s=r(r^{-2}s)s=r\cdot r^{-2}=r^{-1}=r^3\), a \(\boxed{\text{rotation}}\) (using \(sr^2=r^{-2}s\)).

**3.01** Inverse of \(5\) is \(\boxed{2}\); inverse of \(0\) is \(\boxed{0}\).

**3.02** \(\begin{pmatrix}1&4\\0&1\end{pmatrix}\).

**3.03** Inverses fail: \(2\) has no inverse mod \(6\); also \(0\) has none. Witness \(a=2\).

**3.04** \(\mathbb Z_8^{\times}=\{1,3,5,7\}\); inverses: \(1,3\) (\(9\equiv1\)), \(5\) (\(25\equiv1\)), \(7\) (\(49\equiv1\)). Each is self-inverse; \(\boxed{4}\) elements.

**3.05** Right-to-left: \((12)(23)=(123)\) while \((23)(12)=(132)\). They differ: \(\boxed{\text{non-abelian}}\).

**3.06** Table with rows/cols \(0,1,2\): row \(0\): \(0,1,2\); row \(1\): \(1,2,0\); row \(2\): \(2,0,1\).

**3.07** If \(e,e'\) are identities, \(e=ee'=e'\).

**3.08** Inverses fail: \(1\) would need \(1+x=0\) with \(x\ge0\), impossible. \((\mathbb Q_{\ge0},+)\) is a monoid, not a group.

**3.09** The failing point is exact: \(2\in\mathbb Z_6\) has no element \(x\) with \(2x\equiv1\pmod6\). A structure missing even one inverse is not a group; the units \(\mathbb Z_6^{\times}\) form the group instead.

**3.10** Closure fails: odd \(+\) odd \(=\) even, which is not in the set. So it is not even a candidate group on that set.

**3.11** \((12)(23)=(123)\) and \((23)(12)=(132)\ne(123)\) (Exercise 3.05). Commutativity cannot be assumed for permutations.

**3.12** \(7+4+4+4=19\equiv\boxed{9}\pmod{10}\).

**3.13** Rotations by \(0^\circ,120^\circ,240^\circ\) and reflections in the three altitudes: \(\boxed{6}\) elements.

**3.14** \(i\cdot(-1)=-i\); \((-i)(-i)=-1\). Identity \(\boxed{1}\); \(i^{-1}=-i\) since \(i\cdot(-i)=1\).

**3.15** If \(b,c\) are both inverses of \(a\): \(b=be=b(ac)=(ba)c=ec=c\), using associativity and identity \(e\).

**3.16** Identity \(e=-1\) since \(a+(-1)+1=a\); inverse of \(a\) is \(b=-a-2\) since \(a+b+1=-1\). Associativity and closure are direct.

**3.17** Take \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), \(B=\begin{pmatrix}2&0\\0&1\end{pmatrix}\): \(AB=\begin{pmatrix}2&1\\0&1\end{pmatrix}\), \(BA=\begin{pmatrix}2&2\\0&1\end{pmatrix}\), different; both invertible (\(\det=1,2\)).

**3.18** Yes: closed (\(1\cdot-1=-1\) etc.), associative from \(\mathbb R\), identity \(1\), \((-1)^{-1}=-1\). A group of order \(2\).

**3.19** \(srs=r^{-1}\), so \(srsr=r^{-1}r=1\): the \(\boxed{\text{identity}}\).

**3.20** Suppose row \(a\) repeats: \(ab=ac\) for \(b\ne c\). Multiply left by \(a^{-1}\): \(b=(a^{-1}a)b=a^{-1}(ac)=c\), contradiction. So group tables have no repeated row entries.


---

## Chapter 4



**4.R1** \(\langle4\rangle=\{0,4,8\}\) since \(4+4+4=12\equiv0\).

**4.R2** Multiples of \(2\): \(2,4,0\); order \(\boxed{3}\).

**4.R3** One-step: differences of elements of \(\{0,2,4\}\) stay in the set mod \(6\) (e.g. \(2-4=-2\equiv4\)). So yes, a \(\boxed{\text{subgroup}}\).

**4.G1** \(3\mathbb Z\) is non-empty; for \(3a,3b\in3\mathbb Z\), \(3a-3b=3(a-b)\in3\mathbb Z\). By the one-step test, a \(\boxed{\text{subgroup}}\).

**4.G2** \(\operatorname{ord}(6)=\boxed{2}\), \(\operatorname{ord}(4)=\boxed{3}\), \(\operatorname{ord}(5)=\boxed{12}\); \(\langle2\rangle=\{0,2,4,6,8,10\}\) (evens).

**4.01** \(\langle3\rangle=\{0,3,6,9\}\), order \(\boxed{4}\).

**4.02** \(2,4,0\): order \(\boxed{3}\).

**4.03** Yes: differences mod \(6\) of \(\{0,2,4\}\) remain in \(\{0,2,4\}\); one-step test passes, \(\boxed{\text{subgroup}}\).

**4.04** Cosets: \(\{0,3\},\{1,4\},\{2,5\}\); index \(\boxed{3}\).

**4.05** \(3^1=3\), \(3^2=9\equiv1\pmod8\): order \(\boxed{2}\).

**4.06** \(|H|\mid|G|\) for \(H\le G\) finite; index \(=20/4=\boxed{5}\) cosets.

**4.07** Cosets partition \(G\) into equal-size blocks of size \(|H|\), so \(|G|=[G:H]\cdot|H|\).

**4.08** For \(a\ne e\), \(\operatorname{ord}(a)\mid p\) and \(\operatorname{ord}(a)>1\), so \(\operatorname{ord}(a)=p\), meaning \(\langle a\rangle=G\): cyclic.

**4.09** Lagrange says subgroup orders *divide* \(|G|\); it does not promise existence. \(A_4\) has order \(12\) but no subgroup of order \(6\).

**4.10** Odds are not closed: \(1+1=2\) is even. Inverses also fail: \(-1\) is odd but the identity \(0\) is missing entirely, so the set is not a subgroup on either count.

**4.11** \((123)^3=e\) and \((123)^6=e\), but \(\operatorname{ord}((123))=3\). The order is the *smallest* positive exponent giving \(e\).

**4.12** Cosets: \(\{0,4,8\},\{1,5,9\},\{2,6,10\},\{3,7,11\}\); index \(\boxed{4}\).

**4.13** Order \(5\): impossible, \(5\nmid12\). Order \(4\): possible — indeed \(\operatorname{ord}(3)=4\).

**4.14** Subgroups of \(S_3\): \(\{e\}\), \(\langle(12)\rangle,\langle(13)\rangle,\langle(23)\rangle\) (order \(2\)), \(\langle(123)\rangle\) (order \(3\)), \(S_3\) (order \(6\)). Each order divides \(6\).

**4.15** (\(\Rightarrow\)) subgroup closed under product and inverse gives \(ab^{-1}\in H\). (\(\Leftarrow\)) \(e=aa^{-1}\in H\) (non-empty), \(a^{-1}=ea^{-1}\in H\), \(ab=a(b^{-1})^{-1}\in H\); associativity inherited.

**4.16** Let \(d\) be the least positive element of \(H\) (or \(H=\{0\}\), \(d=0\)). For \(h\in H\), divide: \(h=qd+r\), \(0\le r<d\); \(r=h-qd\in H\) forces \(r=0\). So \(H=d\mathbb Z\).

**4.17** \((13)H=\{(13),(13)(12)\}=\{(13),(123)\}\); \(H(13)=\{(13),(12)(13)\}=\{(13),(132)\}\). Not equal: left and right cosets differ here.

**4.18** Powers commute: \(a^ma^n=a^{m+n}=a^na^m\). And \(a^{\operatorname{ord}(a)}=e\) by definition of order.

**4.19** Subgroups of \(\mathbb Z_8\): orders \(1,2,4,8\): \(\{0\},\{0,4\},\{0,2,4,6\},\mathbb Z_8\) — one per divisor.

**4.20** In \(\mathbb Z_n\), the multiples of \(n/d\) form a subgroup \(H\) of order \(d\). Any subgroup \(K\) of order \(d\) is cyclic (generated by one of its elements, and subgroups of cyclic groups are cyclic by 4.16-style argument in \(\mathbb Z\) descended mod \(n\)), so \(K=\langle a\rangle\) with \(\operatorname{ord}(a)=d\). Elements of \(\mathbb Z_n\) of order \(d\) are exactly \(k\cdot(n/d)\) with \(\gcd(k,d)=1\) (order formula \(\operatorname{ord}(a)=n/\gcd(a,n)\)), and each of these generates the same subgroup \(H\). Hence \(K=H\): exactly one subgroup of order \(d\).


---

## Chapter 5



**5.R1** \(\varphi(5)=5\) in \(\mathbb Z_6\); \(\varphi(2)+\varphi(3)=2+3=5\). Equal (and the general proof is in 5.01).

**5.R2** \(2+H=\{2,4,0\}=\boxed{\{0,2,4\}}\) mod \(6\).

**5.R3** \(\psi(x)=x+1\): \(\psi(0+0)=1\ne\psi(0)+\psi(0)=2\). Violates \(\boxed{\psi(ab)=\psi(a)\psi(b)}\).

**5.G1** \(\varphi(a+b)=2(a+b)=2a+2b=\varphi(a)+\varphi(b)\); kernel \(\{0\}\); not surjective: \(1\) is missed. So \(\boxed{\text{injective, not surjective}}\).

**5.G2** Kernel \(=\{0,2,4\}\), image \(=\mathbb Z_2\). First isomorphism theorem: \(\boxed{\mathbb Z_6/\{0,2,4\}\cong\mathbb Z_2}\) via parity.

**5.01** \((a+b)\bmod6=(a\bmod6+b\bmod6)\bmod6\) for all \(a,b\); kernel \(=6\mathbb Z\).

**5.02** \(a=b=1\): \(\varphi(2)=3\ne2+2=4\).

**5.03** Kernel \(\{0,2,4\}\); image \(\mathbb Z_2\) (both \(0,1\) hit).

**5.04** No: \((13)(12)(13)^{-1}=(23)\notin H\), so \(gHg^{-1}\ne H\).

**5.05** Cosets \(\{0,2,4\},\{1,3,5\}\); quotient table like \(\mathbb Z_2\): \(N+N=N\), \(N+(1+N)=1+N\), \((1+N)+(1+N)=N\).

**5.06** \(\ker=\{0\}\) (Exercise G1); \(1\notin\operatorname{im}\varphi\), so not surjective.

**5.07** \(\varphi(e)=\varphi(e^2)=\varphi(e)\varphi(e)\); multiply by \(\varphi(e)^{-1}\) (in \(H\)) to get \(\varphi(e)=e_H\).

**5.08** If \(n\in\ker\varphi\) and \(g\in G\), then \(\varphi(gng^{-1})=\varphi(g)e\varphi(g)^{-1}=e\), so \(gng^{-1}\in\ker\varphi\): conjugation preserves the kernel.

**5.09** \(G/N\) is the *set of cosets* of \(N\), generally different from \(G\) as a set. Correct statement: \(G/N\) is a quotient group **isomorphic** to \(\operatorname{im}\varphi\) for suitable \(\varphi\), not equal to \(G\).

**5.10** Take \(a=0,b=1\): \(\varphi(1)=2\) but \(\varphi(0)+\varphi(1)=1+2=3\). One true instance proves nothing; the homomorphism identity must hold for all pairs.

**5.11** \(\langle(12)\rangle\) is not normal in \(S_3\) (5.04), so \((aN)(bN)=(ab)N\) depends on coset representatives — the quotient operation is undefined.

**5.12** \(\varphi(7)=2\), \(\varphi(-3)=2\) in \(\mathbb Z_5\); \(\varphi(-21)=\varphi(4)=4\) since \(-21\equiv4\pmod5\); and \(2\cdot2=4\) mod \(5\). Equal.

**5.13** \(AB=\begin{pmatrix}2&1\\0&1\end{pmatrix}\), \(\det(AB)=2\); \(\det A=1,\det B=2\), product \(\boxed{2}\). Agreement as the homomorphism property requires.

**5.14** Kernel is the \(\boxed{A_n}\) (even permutations), introduced next chapter.

**5.15** \(e=\varphi(e)=\varphi(aa^{-1})=\varphi(a)\varphi(a^{-1})\), so \(\varphi(a^{-1})=\varphi(a)^{-1}\) by uniqueness of inverses in \(H\).

**5.16** If \(\ker=\{e\}\) and \(\varphi(a)=\varphi(b)\), then \(\varphi(ab^{-1})=e\), so \(ab^{-1}=e\), \(a=b\): injective. Conversely injective forces \(\varphi(a)=e\Rightarrow a=e\) since \(\varphi(e)=e\).

**5.17** Parity \(\mathbb Z_6\to\mathbb Z_2\) has kernel \(\{0,2,4\}\); by the first isomorphism theorem the quotient is \(\cong\mathbb Z_2\).

**5.18** \((13)(12)(13)=(23)\notin\langle(12)\rangle=\{e,(12)\}\); hence non-normal.

**5.19** \(\varphi(a)=-a\): \(\varphi(a+b)=-(a+b)=-a-b=\varphi(a)+\varphi(b)\); bijective with inverse itself.

**5.20** An automorphism \(\psi\) of \(\mathbb Z_n\) (additive) satisfies \(\psi(a)=a\psi(1)\); bijectivity forces \(\gcd(\psi(1),n)=1\), i.e. \(\psi(1)\) a unit, and every unit gives an automorphism \(a\mapsto ua\). Composition corresponds to multiplication of units.


---

## Chapter 6



**6.R1** \(\boxed{(1\,2\,3)}\).

**6.R2** Odd: \((12)\) is one transposition, sign \(\boxed{-1}\).

**6.R3** Right-to-left: first (145), then (123). Track: 1→4→4; 4→5→5; 5→1→2; 2→2→3; 3→3→1. One cycle: **(1 4 5 2 3)**.

**6.G1** Trace: \(1\to4\to2\to1\): cycle \((1\,4\,2)\); \(3\to6\to5\to3\): cycle \((3\,6\,5)\). \(\sigma=(1\,4\,2)(3\,6\,5)\); order \(\operatorname{lcm}(3,3)=\boxed{3}\); sign \((-1)^2(-1)^2=+1\): even.

**6.G2** Right-to-left, apply \((12)\) first, then \((123)\): \(1\to2\to3\); \(2\to1\to2\); \(3\to3\to1\). So \((123)(12)\) sends \(1\mapsto3\), \(3\mapsto1\), and fixes \(2\): \(\boxed{(1\,3)}\). (Check: \((123)(12)=(12)(23)(12)\) is the conjugate of \((23)\) by \((12)\), which relabels it to \((13)\).)

**6.01** \((123)(45)\): \(1\to2\to3\to1\), \(4\leftrightarrow5\); order \(\operatorname{lcm}(3,2)=\boxed{6}\).

**6.02** \((12345)\) needs \(4\) transpositions (even); times \((12)\) (odd) gives odd: \(\boxed{\text{odd}}\) (sign \(-1\)).

**6.03** Track right-to-left: \(1\to4\to4\); \(4\to5\to5\); \(5\to1\to2\); \(2\to2\to3\); \(3\to3\to1\). One cycle \(\boxed{(1\,4\,5\,2\,3)}\).

**6.04** \(A_3=\{e,(123),(132)\}\); \(|A_4|=4!/2=\boxed{12}\).

**6.05** Lengths \(4,2\): order \(\operatorname{lcm}(4,2)=\boxed{4}\).

**6.06** \((13)(12)(13)^{-1}=(\tau(1)\,\tau(2))\) with \(\tau=(13)\): \(\boxed{(32)=(23)}\).

**6.07** Disjoint cycles move disjoint element sets, so each element is moved by at most one factor; the order of application cannot affect its image.

**6.08** Parity of a \(k\)-cycle is \(k-1\) transpositions: \(3\)-cycle \(=2\) transpositions, \(\boxed{\text{even}}\).

**6.09** \(A_n=\ker(\operatorname{sgn})\); kernels of homomorphisms are normal (Chapter 5).

**6.10** \((12)(23)=(123)\); \((23)(12)=(132)\); they are inverses, not equal. Permutations do not commute.

**6.11** \(V_4=\{e,(12)(34),(13)(24),(14)(23)\}\triangleleft A_4\) is non-trivial and proper, so \(A_4\) is not simple.

**6.12** A \(5\)-cycle: restored after \(\boxed{5}\) shuffles; one shuffle is \(4\) transpositions, so \(\boxed{\text{even}}\).

**6.13** Types: \(1^4\): size \(1\) (\(e\)); transpositions \(2,1,1\): \(6\); double transpositions \(2,2\): \(3\); \(3\)-cycles \(3,1\): \(8\); \(4\)-cycles \(4\): \(6\).

**6.14** Index-\(2\) subgroups are normal. \(A_5\) simple (stated) has no proper non-trivial normal subgroups, so none of index \(2\) except \(A_5\) itself. Simplicity itself is stated-not-proved.

**6.15** Disjoint cycles \(\sigma_i\) satisfy \(\sigma^k=e\) iff each \(\sigma_i^k=e\) (they act on disjoint sets), iff \(k\) is a multiple of each length; smallest such \(k\) is the lcm.

**6.16** For \(k=3\): \((a_1a_3)(a_1a_2)\) applied right-to-left sends \(a_1\to a_2\to a_2\); \(a_2\to a_1\to a_3\); \(a_3\to a_3\to a_1\): the cycle \((a_1a_2a_3)\). General case identical tracking.

**6.17** Sign map onto \(\{\pm1\}\) (a transposition maps to \(-1\)); kernel \(A_n\) has index \(2\) by the first isomorphism theorem / counting preimages: \(|A_n|=n!/2\).

**6.18** Order \(4\): \((1234)\). Order \(6\): cycle lengths with lcm \(6\) (e.g. \(3\) and \(2\)) require \(5\) points, impossible in \(S_4\); indeed no partition of \(4\) has lcm \(6\). Order \(5\): a \(5\)-cycle needs \(5\) points, and \(5\nmid 24\), so Lagrange also forbids it.

**6.19** In \(A_4\) the eight \(3\)-cycles split into two classes of \(4\): those conjugate to \((123)\) in \(A_4\) and those conjugate to \((132)=(123)^{-1}\), which are conjugate in \(S_4\) but not in \(A_4\).

**6.20** Conjugating \((12)\) by powers of the \(n\)-cycle gives transpositions \((i\ i+1)\); these generate \(S_n\) since every permutation is a product of transpositions (cycle decomposition). Hence \(\langle(12),(12\ldots n)\rangle=S_n\).


---

## Chapter 7



**7.R1** Orbit \(=\boxed{\{1,2,3\}}\) (transpositions move \(1\) anywhere).

**7.R2** \(\boxed{2}\): identity and the diagonal reflection through that vertex.

**7.R3** \(12/3=\boxed{4}\) by orbit–stabiliser.

**7.G1** Orbit: all \(4\) vertices; stabiliser in \(C_4\): \(\boxed{\{1\}}\) (only the trivial rotation fixes a vertex), \(4=4/1\) checks.

**7.G2** Fix counts: \(e:16\); \(90^\circ,270^\circ:2\) each (all beads equal); \(180^\circ:4\) (opposite pairs equal). Orbits \(=(16+2+2+4)/4=24/4=\boxed{6}\).

**7.01** Orbit \(\{1,2,3\}\), size \(3\); stabiliser \(\{e,(23)\}\), size \(2\); \(3\cdot2=6=|S_3|\).

**7.02** \(12/3=\boxed{4}\).

**7.03** \(e(x)=x\); \((gh)(x)=(gh)\circ x=g(h(x))\) by composition. Both action axioms hold.

**7.04** Identity and the reflection whose axis passes through that vertex (and the opposite vertex).

**7.05** \(L_0=\mathrm{id}\), \(L_1=(0\,1)\) in \(S_2=\{\mathrm{id},(0\,1)\}\); image is all of \(S_2\) here.

**7.06** Conjugacy \(\boxed{\text{classes}}\); stabiliser is the \(\boxed{\text{centraliser}}\) of \(x\).

**7.07** If \(g,h\) fix \(x\), \((gh)\cdot x=g\cdot x=x\); if \(g\) fixes \(x\), \(x=e\cdot x=(gg^{-1})\cdot x=g\cdot(g^{-1}\cdot x)\) gives \(g^{-1}\cdot x=x\). Non-empty (\(e\) in it). One-step test passes.

**7.08** Orbit elements correspond to cosets \(g\operatorname{Stab}(x)\): \(g\cdot x=h\cdot x\iff h^{-1}g\in\operatorname{Stab}(x)\).

**7.09** Omitting identity: \((2+2)/3\) not an integer orbit count — the identity contributes \(8\), the largest term. Correct sum \(12/3=4\). Forgetting \(e\) is the classic Burnside error.

**7.10** Trivial action: every orbit is a singleton, stabiliser \(=G\). Orbit size \(1\ne|G|\) in general.

**7.11** \(|S_{|G|}|=(|G|)!\), far larger than \(|G|\): Cayley gives an *embedding* (isomorphism onto a subgroup), never equality of the whole symmetric group.

**7.12** Sum \(=16+2+4+2+8+4+8+4=48\); orbits \(=48/8=\boxed{6}\).

**7.13** \(1+3+4+4=12=|A_4|\). Each non-central class size divides \(12\) (index of centraliser), consistent.

**7.14** Half-turn group \(C_2\): identity and half-turn act differently, so faithful. \(D_4\) on vertices: all eight symmetries move vertices differently — faithful (a symmetry is determined by where it sends vertices). Both faithful here.

**7.15** Map cosets \(gH\mapsto g\cdot x\) (\(H=\operatorname{Stab}(x)\)): well-defined and injective since \(g\cdot x=h\cdot x\iff h^{-1}g\in H\iff gH=hH\); surjective by definition of orbit. Hence \(|\mathrm{Orb}|=[G:H]\).

**7.16** Count \(N=\{(g,x):g\cdot x=x\}\). By \(g\): \(N=\sum_g|\mathrm{Fix}(g)|\). By orbit: for \(x\) in an orbit \(O\), \(\#\{g:g\cdot x=x\}=|G|/|O|\) (orbit–stabiliser), so each orbit contributes \(|O|\cdot|G|/|O|=|G|\). Hence \(\sum_g|\mathrm{Fix}(g)|=|G|\cdot\#\text{orbits}\).

**7.17** \(L_a\) is a bijection (inverse \(L_{a^{-1}}\)); \(L_{ab}(x)=abx=L_a(L_b(x))\); injective since \(L_a(e)=a=L_b(e)\Rightarrow a=b\).

**7.18** Honest route: Sylow's theorems (Chapter 8, stated) guarantee subgroups of orders \(2\) and \(3\) in any group of order \(6=2\cdot3\). Elementary attempt gets stuck exactly where Cauchy/Sylow machinery is needed — record as stated-theorem application.

**7.19** One orbit \(\{(12),(13),(23)\}\) of size \(3\); stabiliser (centraliser of \((12)\)) \(=\{e,(12)\}\) of size \(2\); \(3\cdot2=6\).

**7.20** Transitive \(\iff\) for all \(x,y\) some \(g\) has \(g\cdot x=y\) \(\iff\) one orbit. Then \(|G|=|\mathrm{Orb}|\cdot|\mathrm{Stab}|=n\cdot|\mathrm{Stab}(x)|\) for every \(x\).


---

## Chapter 8



**8.R1** \((1+1,2+1)=(0,0)\) in \(\mathbb Z_2\times\mathbb Z_3\): \(\boxed{(0,0)}\).

**8.R2** LCM rule: \(\operatorname{lcm}(2,3)=\boxed{6}\).

**8.R3** \(n_3\mid4\) and \(\equiv1\pmod3\): \(n_3\in\boxed{\{1,4\}}\).

**8.G1** \(\operatorname{ord}(2)=2\) in \(\mathbb Z_4\), \(\operatorname{ord}(3)=2\) in \(\mathbb Z_6\); pair order \(=\operatorname{lcm}(2,2)=\boxed{2}\).

**8.G2** Divisors of \(4\) that are \(\equiv1\pmod3\): \(1\) and \(4\): \(\boxed{n_3\in\{1,4\}}\).

**8.01** \(\boxed{(0,0)}\) as in R1.

**8.02** \(\boxed{6}\).

**8.03** No: element orders are \(\operatorname{lcm}\) of (order dividing \(2\), order dividing \(4\)) \(\in\{1,2,4\}\); an element of order \(8\) would be needed for cyclic order \(8\). Max order \(4<8\): not cyclic.

**8.04** \(n_3\mid4\), \(\equiv1(3)\): \(\boxed{1,4}\).

**8.05** \(n_5\mid12\), \(\equiv1(5)\): \(\boxed{1,6}\).

**8.06** \(\mathbb Z_6\cong\mathbb Z_2\times\mathbb Z_3\) (coprime factors \(2,3\)), the prime-power decomposition.

**8.07** Invariant: maximum element order (or number of elements of order \(4\)): \(\mathbb Z_4\) has elements of order \(4\); every non-identity element of \(\mathbb Z_2\times\mathbb Z_2\) has order \(2\). Isomorphic groups share invariants.

**8.08** Lagrange forbids orders not dividing \(|G|\). Sylow *creates* subgroups of prime-power order dividing \(|G|\) and counts how many.

**8.09** Sylow covers prime powers only (\(4\) and \(3\) here, not \(6\)). \(A_4\) (order \(12\)) has no subgroup of order \(6\) — the citation must be withdrawn.

**8.10** Correct rule: order of pair is \(\operatorname{lcm}\), not product. E.g. \((1,1)\) in \(\mathbb Z_2\times\mathbb Z_2\): lcm \(=2\), product \(=4\).

**8.11** Elements of order \(4\) in \(\mathbb Z_4\times\mathbb Z_2\) are \((1,0),(1,1),(3,0),(3,1)\) — first coordinate odd. Each generates only \(4\) elements: \(\langle(1,0)\rangle\) lacks \((0,1)\). No single element has order \(8\), so the group is not cyclic; having *an* element of order \(4\) is insufficient.

**8.12** \(n_q\mid p\) and \(\equiv1\pmod q\) forces \(n_q=1\) (\(q>p\) rules out \(1+q\le p\) unless \(n_q=1\)); so the \(q\)-Sylow is normal. If also \(n_p>1\) then \(n_p\equiv1(p)\), \(n_p\mid q\): \(n_p=q\) possible only if \(q\equiv1(p)\), excluded by hypothesis; hence \(n_p=1\) too. Both Sylows normal, intersect trivially, orders coprime: product is cyclic \(\mathbb Z_{pq}\).

**8.13** Three types: \(\mathbb Z_8\), \(\mathbb Z_4\times\mathbb Z_2\), \(\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\).

**8.14** \(n_3\mid8\), \(\equiv1(3)\): \(n_3\in\{1,4\}\). \(n_3=4\) means four subgroups of order \(3\), pairwise intersecting in \(\{e\}\): \(4\times2=8\) elements of order \(3\).

**8.15** If \(\gcd(m,n)=1\): \((1,1)\) has order \(\operatorname{lcm}(m,n)=mn=|\cdot|\), so cyclic. If \(d=\gcd>1\): every element order divides \(\operatorname{lcm}(m,n)=mn/d<mn\); no generator. (Orders in \(\mathbb Z_k\) divide \(k\).)

**8.16** \((a,b)^k=e\iff a^k=e\) and \(b^k=e\iff\) both orders divide \(k\iff\operatorname{lcm}\mid k\); smallest such \(k\) is the lcm.

**8.17** \(n_3\in\{1,4\}\). If \(n_3=1\): normal \(3\)-Sylow. If \(n_3=4\): they contribute \(8\) elements; remaining \(4\) elements (with \(e\)) include the \(2\)-Sylow elements, forcing \(n_2=1\) (a second \(2\)-Sylow would add elements of order \(2\) beyond the count) — sketch completed with stated Sylow counting.

**8.18** Prime-power parts: \(2\)-part \(\mathbb Z_2\), \(3\)-part \(\mathbb Z_3\): exactly \(\boxed{1}\) type, \(\mathbb Z_6\cong\mathbb Z_2\times\mathbb Z_3\).

**8.19** \((1,1)\) has order \(6\); map \(k\bmod6\mapsto k\cdot(1,1)\) is an isomorphism \(\mathbb Z_6\to\mathbb Z_2\times\mathbb Z_3\).

**8.20** \(n_p\mid2\) and \(\equiv1(p)\), \(p\) odd \(>2\): \(n_p=1\), so \(\langle a\rangle\) (order \(p\)) normal. Quotient of order \(2\): either splits with an involution inverting \(a\) (dihedral \(D_p\)) or not (cyclic \(\mathbb Z_{2p}\), when an element of order \(2p\) exists). Stated Sylow used; case split on existence of involution inverting \(a\).


---

## Chapter 9



**9.R1** \(\boxed{2\cdot3\equiv0\pmod6}\).

**9.R2** \(2\mathbb Z\) is a commutative ring, but \(\boxed{1\notin2\mathbb Z}\): no unity (other convention allows rings without \(1\)).

**9.R3** \((x+1)(x^2-x+3)-2\): quotient \(\boxed{x^2-x+3}\), remainder \(\boxed{-2}\).

**9.G1** \(\mathbb Z_6\): \(2\cdot3=0\) (zero divisors, not a domain). \(\mathbb Z_5\) inverses: \(1^{-1}=1,2^{-1}=3\) (\(6\equiv1\)), \(3^{-1}=2,4^{-1}=4\) (\(16\equiv1\)). All non-zero invertible: \(\boxed{\text{field}}\).

**9.G2** \(2x^3-x^2+3=(x-2)(2x^2+3x+6)+15\). Check: \((x-2)(2x^2+3x+6)=2x^3+3x^2+6x-4x^2-6x-12=2x^3-x^2-12\); \(+15\) gives \(2x^3-x^2+3\). Quotient \(\boxed{2x^2+3x+6}\), remainder \(\boxed{15}\).

**9.01** \(\boxed{2,3}\) (also \(3\cdot4=12\equiv0\); any such pair).

**9.02** \(1,3,2,4\) respectively: \(\boxed{1^{-1}=1,2^{-1}=3,3^{-1}=2,4^{-1}=4}\).

**9.03** Quotient \(x^2-x+3\), remainder \(-2\) (R3).

**9.04** \(\mathbb Z_7\): \(7\cdot1=0\), none smaller: characteristic \(\boxed{7}\). \(\mathbb Q\): \(n\cdot1=n\ne0\) for all \(n>0\): characteristic \(\boxed{0}\).

**9.05** \(1-x^2=1+x^2\) in \(\mathbb Z_2[x]\) (since \(-1=1\)): \(\boxed{1+x^2}\).

**9.06** \(AB=\begin{pmatrix}1&1\\1&0\end{pmatrix}\); \(BA=\begin{pmatrix}0&1\\1&1\end{pmatrix}\). Different: \(\boxed{\text{do not commute}}\).

**9.07** If \(ab=0\) and \(a\ne0\), multiply by \(a^{-1}\): \(b=0\). No zero divisors: a field is a domain.

**9.08** \(\mathbb Z\) has no zero divisors, but e.g. \(2\) has no \(x\in\mathbb Z\) with \(2x=1\). Domain, not field.

**9.09** \((2x)(3x)=6x^2=0\) in \(\mathbb Z_6[x]\): degrees \(1+1=2\) but product is \(0\) (degree \(-\infty\) by convention). Degree additivity needs a domain so leading coefficients \(2,3\) cannot annihilate.

**9.10** Non-units non-zero mod \(6\): \(2,3,4\) have no inverses. One invertible element does not make a field; every non-zero element must invert.

**9.11** Dividing by \(2x\) forces coefficients \(\tfrac12\): no integer quotient exists. Fix: work in \(\mathbb Q[x]\) (a field coefficient ring), where division always works.

**9.12** \((x+1)^2=x^2+2x+1=x^2+1\) in \(\mathbb F_2[x]\): the cross term \(2x\) vanishes in characteristic \(2\) — the freshman's dream (9.15).

**9.13** \(\mathbb Z_8^{\times}=\{1,3,5,7\}\), each its own inverse: the group is \(\boxed{\mathbb Z_2\times\mathbb Z_2}\) (Klein), of order \(4\).

**9.14** \(2\mathbb Z\) is closed under \(+,\cdot,-\). A unity would need \(e\cdot2=2\) with \(e\in2\mathbb Z\): writing \(e=2k\) gives \(4k=2\), i.e. \(k=\tfrac12\notin\mathbb Z\). The integer unity \(1\notin2\mathbb Z\), so \(2\mathbb Z\) has no unity (other conventions allow such rings; this book assumes unity).

**9.15** Binomial expansion: \((a+b)^p=\sum\binom{p}{k}a^{p-k}b^k\). For \(0<k<p\), \(p\mid\binom{p}{k}\), so those terms vanish in characteristic \(p\). Left with \(a^p+b^p\).

**9.16** \(ab=ac\Rightarrow a(b-c)=0\). Domain has no zero divisors and \(a\ne0\), so \(b-c=0\), \(b=c\).

**9.17** \(x^4-1=(x^2-1)(x^2+1)+0\): quotient \(x^2+1\), remainder \(\boxed{0}\) (exact division).

**9.18** If \(p\) prime: \(\gcd(a,p)=1\) for \(a\not\equiv0\), Bézout gives inverse. If \(n\) composite: \(d\mid n\), \(1<d<n\), gives \(d\cdot(n/d)=0\) mod \(n\) with both factors non-zero — zero divisors, not a field (need not even be a domain).

**9.19** \(A=\begin{pmatrix}0&1\\0&0\end{pmatrix}\): \(A^2=0\) but \(A\ne0\). Zero divisors abound; also non-commutative.

**9.20** \((2x)(3x)=6x^2=0\) in \(\mathbb Z_6[x]\). The proof \(\deg fg=\deg f+\deg g\) needs leading coefficients' product \(\ne0\); here \(2\cdot3=0\) mod \(6\), exactly the zero-divisor failure. Domain hypothesis is essential.


---

## Chapter 10



**10.R1** Yes: \(3\cdot2=6\in2\mathbb Z\); in general \(r\cdot2k\) is even. \(\boxed{2\mathbb Z\triangleleft\mathbb Z}\).

**10.R2** No: \(x\cdot1=x\) is not constant. Constants form a subring, not an ideal.

**10.R3** \(\mathbb Z/(5)\cong\mathbb Z_5\), characteristic \(\boxed{5}\).

**10.G1** \((3)=3\mathbb Z\): additive subgroup, absorbs integer multiples. Quotient \(\boxed{\mathbb Z_3}\) (field).

**10.G2** Kernel \(=\{f:f(2)=0\}=(x-2)\). First isomorphism: \(\boxed{\mathbb Q[x]/(x-2)\cong\mathbb Q}\).

**10.01** In \(\mathbb Z\): \(r\cdot2k\) even. In \(\mathbb Q\): \(\tfrac12\cdot2=1\notin2\mathbb Z\). Ambient ring matters.

**10.02** \(\mathbb Z_5\), characteristic \(\boxed{5}\).

**10.03** Yes: \((r,s)\cdot(0,k)=(0,sk)\in\{0\}\times\mathbb Z\); additive subgroup clear. Ideal.

**10.04** \(\boxed{(x-a)}\).

**10.05** Neither: \(\mathbb Z_6\) has inverse-less non-zero elements (not a field, so not maximal) and zero divisors \(2\cdot3=0\) (not a domain, so not prime).

**10.06** Not an ideal: \(x\cdot1=x\notin\) constants. Absorption fails.

**10.07** Both are kernels of homomorphisms; both are exactly the subsets by which one can quotient keeping the operation well-defined; \(G/N\) and \(R/I\) are the coset constructions. Parallel is structural, not literal equality of concepts.

**10.08** Ideals of \(R/M\) correspond to ideals between \(M\) and \(R\); none exist when \(M\) is maximal, so \(R/M\) has only \(0\) and itself as ideals — forcing every non-zero element to generate the unit ideal, i.e. to be invertible: a field.

**10.09** \((6)\): \(2\cdot3=6\in(6)\) but \(2,3\notin(6)\): not prime.

**10.10** \(\tfrac12\cdot2=1\notin2\mathbb Z\): absorption fails in \(\mathbb Q\).

**10.11** Yes it preserves \(\cdot\) too: \((ab)\bmod6=(a\bmod6)(b\bmod6)\bmod6\). But the check is required: a ring homomorphism must preserve both operations (and \(1\)).

**10.12** Evaluation at \(0\): \(\mathbb Z[x]/(x)\cong\mathbb Z\) (constant term). Kernel \((x)\).

**10.13** \(4\) elements (degrees \(<2\) over \(\mathbb F_2\)): \(\{0,1,x,x+1\}\). Since \(x^2+x+1\) irreducible, the quotient is a \(\boxed{\text{field}}\) \(\mathbb F_4\) (Chapter 13).

**10.14** Cosets of \(\{0,4,8\}\) in \(\mathbb Z_{12}\): \(4\) cosets, so the quotient has \(4\) elements. The class of \(1\) has order \(4\) (\(4\cdot1=4\in(4)\), so \(4=0\) in the quotient), and reduction mod \(4\) induces \(\mathbb Z_{12}/(4)\cong\mathbb Z_4\). Verify: index \(12/3=4\).

**10.15** \(\ker\varphi\): \(0=\varphi(0)\in\ker\); closed under \(+\): \(\varphi(a+b)=0\); negatives similarly; absorption: \(\varphi(ra)=\varphi(r)\varphi(a)=\varphi(r)\cdot0=0\). Ideal.

**10.16** (\(\Rightarrow\)) Ideals of \(R/M\) \(\leftrightarrow\) ideals containing \(M\); maximality leaves only trivial ones; for \(a\notin M\), \((M,a)=R\) gives invertibility mod \(M\). (\(\Leftarrow\)) If \(R/M\) is a field and \(M\subseteq I\ne R\), \(I/M\) is an ideal of a field, so \(I=M\) or \(R\).

**10.17** \(\mathbb Z/(p)=\mathbb Z_p\) a field \(\Rightarrow(p)\) maximal. \((6)\): \(2\cdot3\in(6)\), \(2,3\notin(6)\): not prime.

**10.18** Second: \((I+J)/J\cong I/(I\cap J)\). Instance in \(\mathbb Z\): \(I=(6),J=(10)\): \(I+J=(2)\), \(I\cap J=(30)\); both \((2)/(10)\) and \((6)/(30)\) have \(5\) cosets. Third: \((R/J)/(I/J)\cong R/I\) for \(J\subseteq I\). Instance: \(R=\mathbb Z\), \(J=(6)\), \(I=(2)\): \(\mathbb Z/(6)\) modulo the image of \((2)\) (\(\{0,2,4\}\) in \(\mathbb Z_6\)) has \(2\) elements, matching \(\mathbb Z/(2)\).

**10.19** \(I+J=\{a+b\}\): additive subgroup; \(r(a+b)=ra+rb\in I+J\). \(I\cap J\): closed under \(+,-\) and absorption by intersection.

**10.20** If \(f\) irreducible, \((f)\) maximal: any \(g\notin(f)\) has \(\gcd(f,g)=1\) (irreducible divisors), Bézout in \(F[x]\) (division algorithm) writes \(1\) as combination, so ideal generated is \(F[x]\). Conversely if \(f=gh\) reducible, \((f)\subsetneq(g)\subsetneq F[x]\): not maximal. Uses \(F[x]\) PID from division.


---

## Chapter 11



**11.R1** \(f(1)=1-2+1=0\): \(\boxed{\text{yes, root}}\).

**11.R2** \(\boxed{(x-2)(x-3)}\).

**11.R3** \(x^2+1=(x-1)(x+1)+2\): remainder \(\boxed{2}=f(1)\), consistent with factor theorem; \(1\) is not a root.

**11.G1** Test \(1,2,3\): \(f(1)=0\). Divide: \((x-1)(x^2-5x+6)=(x-1)(x-2)(x-3)\). \(\boxed{(x-1)(x-2)(x-3)}\).

**11.G2** Eisenstein \(p=2\) for \(x^4+2\): coefficients \((1,0,0,0,2)\): \(2\) divides all non-leading (\(0,0,0,2\)), \(2\nmid1\), \(4\nmid2\). Hence \(\boxed{\text{irreducible over }\mathbb Q}\).

**11.01** \(\boxed{(x-2)(x-3)}\).

**11.02** \(f(1)=0\), so \(\boxed{(x-1)(x^2+x-1)}\).

**11.03** Candidates \(\pm1,\pm\tfrac12\); \(g(1)=0\): root \(\boxed{1}\); factorisation \((x-1)(2x+1)(x+1)\).

**11.04** Eisenstein \(p=2\) as in G2: irreducible.

**11.05** \(\boxed{x-1}\).

**11.06** Over \(\mathbb Q\): no rational roots (candidates \(\pm1\): values \(3,1\)), degree \(2\): \(\boxed{\text{irreducible over }\mathbb Q}\). Over \(\mathbb F_2\): values at \(0,1\) are \(1,1\): no roots, \(\boxed{\text{irreducible over }\mathbb F_2}\) too.

**11.07** A cubic factoring over \(\mathbb Q\) must have a linear factor (degrees \(1+2\)), whose root is rational. Contrapositive gives irreducibility.

**11.08** The test is one-directional: \(\bar f\) irreducible \(\Rightarrow f\) irreducible. Mod \(2\), \(x^4+1=(x+1)^4\) reducible, yet \(x^4+1\) is irreducible over \(\mathbb Q\) (cyclotomic \(\Phi_8\)). Reducibility mod \(p\) gives no conclusion over \(\mathbb Q\).

**11.09** \(\sqrt2\notin\mathbb Q\), so \((x-\sqrt2)\notin\mathbb Q[x]\): \(x^2-2\) is \(\boxed{\text{irreducible over }\mathbb Q}\) (it splits in \(\mathbb R[x]\) / \(\mathbb R(\sqrt2)[x]\)).

**11.10** \(p^2=4\mid a_0=4\) violates Eisenstein (strict: \(p^2\nmid a_0\) required). Indeed \(x^2+4x+4=(x+2)^2\): reducible. Failed hypothesis, correctly no conclusion — and direct factoring decides.

**11.11** Direction: irreducible mod \(p\) \(\Rightarrow\) irreducible over \(\mathbb Q\). The learner used the converse, which is false (\(x^4+1\)).

**11.12** \(x^4-5x^2+4=(x^2-1)(x^2-4)=(x-1)(x+1)(x-2)(x+2)\) over \(\mathbb Q\); already split over \(\mathbb R\) (all roots real).

**11.13** Mod \(2\) no roots, cubic: irreducible over \(\mathbb F_2\); by mod-\(p\) test irreducible over \(\mathbb Q\).

**11.14** Common roots: \(x=1\) only (roots of unity common: \(1\) iff orders \(4,3\) gcd \(1\)). \(\gcd=\boxed{x-1}\). (Euclidean algorithm confirms.)

**11.15** Induction: root \(\alpha\) gives \((x-\alpha)\) factor with lower-degree quotient; quotient has at most \(n-1\) roots; distinct roots of \(f\) beyond \(\alpha\) are roots of quotient.

**11.16** Root \(p/q\) in lowest terms: \(a_np^n+a_{n-1}p^{n-1}q+\cdots+a_0q^n=0\). Every term except \(a_np^n\) is divisible by \(q\), so \(q\mid a_np^n\); since \(\gcd(p,q)=1\), Euclid's lemma (2.15, applied repeatedly) gives \(q\mid a_n\). Symmetrically every term except \(a_0q^n\) is divisible by \(p\), so \(p\mid a_0q^n\) and hence \(p\mid a_0\). ∎ (Sketch: the coprimality step is where lowest terms is used.)

**11.17** Gauss's lemma: the product of primitive polynomials in \(\mathbb Z[x]\) is primitive; consequently a primitive polynomial in \(\mathbb Z[x]\) that factors over \(\mathbb Q\) also factors over \(\mathbb Z\) (into primitive factors, up to units \(\pm1\)). Role: a \(\mathbb Q\)-factorisation of primitive (e.g. monic) \(f\) gives a \(\mathbb Z\)-factorisation, which reduces mod \(p\) to an \(\mathbb F_p\)-factorisation of \(\bar f\); contrapositive is the mod-\(p\) test. Stated, not proved, in this book.

**11.18** Test \(\tfrac32\): \(6\cdot\tfrac94-5\cdot\tfrac32-6=\tfrac{54}{4}-\tfrac{15}{2}-6=13.5-7.5-6=0\). Root \(\tfrac32\). Other root: sum \(=5/6\): \(\tfrac32+r=5/6\Rightarrow r=-2/3\). Factorisation \(\boxed{(2x-3)(3x+2)}\) up to unit.

**11.19** Over \(\mathbb Q\): \(x^4-1=(x-1)(x+1)(x^2+1)\) with \(x^2+1\) irreducible over \(\mathbb Q\). Over \(\mathbb C\): \(x^2+1=(x-i)(x+i)\): four linear factors. Ring determines factorisation.

**11.20** \(x^4-2\): Eisenstein \(p=2\) directly. Shifting \(x\mapsto x+1\) is an automorphism of \(\mathbb Q[x]\) (inverse shift by \(-1\)), so factorisations correspond bijectively: \((x-1)^4-2\) is irreducible iff \(x^4-2\) is (apply Eisenstein to \(x^4-2\) *after* the shift — i.e. in the variable \(y=x-1\) — then transport the verdict back).


---

## Chapter 12



**12.R1** Sum \(4+\sqrt2\); product \((1+\sqrt2)(1-\sqrt2)=1-2=\boxed{-1}\).

**12.R2** \(x^2-2\) has no rational root, degree \(2\): \(\boxed{\text{irreducible}}\).

**12.R3** \(\frac1{1+\sqrt2}=\frac{1-\sqrt2}{-1}=\boxed{-1+\sqrt2}\).

**12.G1** \((2+\sqrt2)(3-\sqrt2)=6-2\sqrt2+3\sqrt2-2=4+\sqrt2\). Inverse of \(2+\sqrt2\): conjugate \(2-\sqrt2\), norm \(4-2=2\): inverse \(=\boxed{(2-\sqrt2)/2}\).

**12.G2** Degrees \(2\) then \(2\): total \(\boxed{4}\) by tower law.

**12.01** \(\boxed{4+\sqrt2}\); \(\boxed{-1}\).

**12.02** \(\boxed{x^2-2}\), degree \(\boxed{2}\).

**12.03** \(\boxed{-1+\sqrt2}\) (R3).

**12.04** \(2\), then \(2\), total \(\boxed{4}\).

**12.05** \(\boxed{x^3-2}\) (Eisenstein \(p=2\)), degree \(3\).

**12.06** \(\boxed{8}\) elements; basis \(\{1,\theta,\theta^2\}\) for \(\theta\) the root class of \(f\) (dimension \(3\) over \(\mathbb F_2\)).

**12.07** \(1,\alpha,\ldots,\alpha^n\) are \(n+1\) vectors in an \(n\)-dim space: linear dependence \(\sum c_i\alpha^i=0\) with \(c_i\in F\), not all zero: algebraic.

**12.08** If \(\mathbb Q\subseteq K\subseteq\mathbb Q(\sqrt[3]{2})\) with \([K:\mathbb Q]=2\), tower law gives \(2\mid[\mathbb Q(\sqrt[3]{2}):\mathbb Q]=3\): contradiction. No quadratic intermediate field.

**12.09** \(9=3^2\) is a prime power, \(6\) is not. (Stated theorem: fields exist exactly at prime powers.)

**12.10** Approximations are not exact relations \(f(\pi)=0\). Transcendence of \(\pi\) (stated deep theorem) says no non-zero polynomial with rational coefficients vanishes at \(\pi\).

**12.11** Correct: \((1+\sqrt2)^{-1}=-1+\sqrt2\) (conjugate \(-1\) norm). The learner's distribution is false: inverses do not distribute over sums.

**12.12** Inverse of \(2+3\sqrt2\): conjugate \(2-3\sqrt2\), norm \(4-18=-14\): inverse \(=\boxed{(2-3\sqrt2)/(-14)}\).

**12.13** Steps of degree \(2,2,2\) (each quadratic irreducible over the previous field — assumed/verified by the standard square-root-not-in-field argument): total \(\boxed{8}\).

**12.14** Compass constructions yield towers of quadratic extensions, so degrees are powers of \(2\) (stated geometric characterization). \([\mathbb Q(\sqrt[3]{2}):\mathbb Q]=3\) (proved here) is not a power of \(2\): obstruction. Half proved (degree), half stated (geometry).

**12.15** Evaluation \(\mathrm{ev}_\alpha:F[x]\to F(\alpha)\) is surjective ring hom with kernel \((m_\alpha)\) (division: \(f(\alpha)=0\Rightarrow m_\alpha\mid f\)). First isomorphism theorem: \(F[x]/(m_\alpha)\cong F(\alpha)\).

**12.16** Bases: \(\{u_i\}\) for \(K/F\), \(\{v_j\}\) for \(L/K\); products \(\{u_iv_j\}\) are linearly independent over \(F\) and span \(L\): \([L:F]=[L:K][K:F]\).

**12.17** Non-zero \(a+b\sqrt2\): inverse \(=(a-b\sqrt2)/(a^2-2b^2)\); denominator \(\ne0\) since \(a^2=2b^2\) with rationals forces \(a=b=0\) (else \(\sqrt2\) rational). Closed under \(+,\cdot\) by form. Field.

**12.18** Let \(\alpha=1+\sqrt2\): \((\alpha-1)^2=2\Rightarrow\alpha^2-2\alpha-1=0\): \(\boxed{x^2-2x-1}\) (irreducible: roots \(1\pm\sqrt2\notin\mathbb Q\)).

**12.19** \(\alpha=\sqrt2+\sqrt3\): \(\alpha^2=5+2\sqrt6\), so \(\sqrt6=(\alpha^2-5)/2\in\mathbb Q(\alpha)\) and \([\mathbb Q(\alpha):\mathbb Q]\ge[\mathbb Q(\sqrt6):\mathbb Q]=2\). But \(\alpha\notin\mathbb Q(\sqrt6)\): if \(\alpha=a+b\sqrt6\) with \(a,b\in\mathbb Q\), squaring gives \(a^2+6b^2=5\) and \(2ab=2\); then \(ab=1\) and \(a^4-5a^2+6=0\), so \(a^2\in\{2,3\}\), neither a rational square — contradiction. Hence \([\mathbb Q(\alpha):\mathbb Q(\sqrt6)]=2\) (the tower \(\mathbb Q\subsetneq\mathbb Q(\sqrt6)\subsetneq\mathbb Q(\alpha)\) with \(\alpha\) satisfying a quadratic over \(\mathbb Q(\sqrt6)\)), so \([\mathbb Q(\alpha):\mathbb Q]=4\). From \((\alpha^2-5)^2=(2\sqrt6)^2=24\), \(\alpha\) satisfies \(x^4-10x^2+1=0\); a degree-4 monic polynomial vanishing at \(\alpha\) with \([\mathbb Q(\alpha):\mathbb Q]=4\) is the minimal polynomial: \(\boxed{x^4-10x^2+1}\) (irreducible over \(\mathbb Q\) by the degree argument).

**12.20** Primitive element (stated): a finite extension (separable, char \(0\) suffices) is generated by one element. Example as stated: \(\mathbb Q(\sqrt2,\sqrt3)=\mathbb Q(\sqrt2+\sqrt3)\) (12.19). Proof omitted, labelled.


---

## Chapter 13



**13.R1** \(\boxed{\omega^2=\omega+1}\) (from \(\omega^2+\omega+1=0\)).

**13.R2** Values: \(f(0)=1\), \(f(1)=1+1+1=1\) in \(\mathbb F_2\): no roots; quadratic irreducible.

**13.R3** Group order \(3\) prime: non-identity element order must be \(3\) (divides \(3\), \(\ne1\)), hence generates.

**13.G1** \(\theta^0=1,\theta^1=\theta,\theta^2,\theta^3=\theta+1,\theta^4=\theta^2+\theta,\theta^5=\theta^2+\theta+1,\theta^6=\theta^2+1,\theta^7=\theta^3+\theta=1\). Verified in worked example.

**13.G2** Powers of \(3\) mod \(17\): \(3,9,10,13\) at \(x=1,2,3,4\): \(3^4=81=13\) mod \(17\) (\(81-68=13\)). So \(x=\boxed{4}\) (smallest).

**13.01** \(\omega^2=\omega+1\); \(\omega\cdot\omega^2=\omega(\omega+1)=\omega^2+\omega=1\); \((\omega+1)^2=\omega^2+1=\omega\). The middle product is \(\boxed{1}\).

**13.02** No roots in \(\mathbb F_2\) (R2), degree \(2\): irreducible.

**13.03** \(\theta^3=\theta+1\); \(\theta^4=\theta\cdot\theta^3=\theta^2+\theta\): \(\boxed{\theta+1,\ \theta^2+\theta}\).

**13.04** \(\operatorname{ord}(\omega)=\boxed{3}\); \(\operatorname{ord}(\theta)=\boxed{7}\).

**13.05** Powers \(1,2,4,8,5,10,9,7\): \(2^7\equiv7\): \(x=\boxed{7}\).

**13.06** Distance \(2\) (positions \(3,4\) differ). If \(d_{\min}=3\): detects \(2\) errors, corrects \(1\).

**13.07** In char \(2\), \(-1=+1\), so \(\omega-1=\omega+1\): both notations denote the same element; keep \(\omega^2=\omega+1\) to match \(\omega^2+\omega+1=0\).

**13.08** \(\mathbb F_8^{\times}\) order \(7\) prime: non-identity elements order \(7\). \(\mathbb F_9^{\times}\) order \(8\) composite: elements of orders \(2,4\) exist alongside primitives of order \(8\).

**13.09** SHA addition is bitwise XOR — vector addition in \(\mathbb F_2^{32}\), but there is no field multiplication on words in SHA. \(\mathbb F_{2^n}\) has both operations with distributivity; word-XOR alone does not make a field.

**13.10** \(\theta^3+\theta+1=0\Rightarrow\theta^3=\theta+1\) in char \(2\) (\(+\theta=-\theta\)). Learner's \(\theta-1=\theta+1\) actually equals the same element — but written inconsistently; the consistent form is \(\theta+1\).

**13.11** In \(\mathbb F_9^{\times}\), \(-1\ne1\) has order \(2\) (generates only \(\{1,-1\}\)), so not every non-identity element is primitive. (Primitivity needs order exactly \(q-1\).)

**13.12** \(\boxed{256}\) elements. Primitive elements exist (multiplicative group cyclic — stated). AES mixes bytes by an invertible matrix over \(\mathbb F_{256}\) for diffusion (design description; no security proof is claimed in this book).

**13.13** \((\omega+1)^{-1}=(\omega^2)^{-1}=\omega\). \(\omega\cdot\omega^2=1\), \(+1=0\) in char \(2\): \(\boxed{0}\).

**13.14** Weights coprime to prime \(11\) are units mod \(11\); a single-digit error changes the weighted sum by (unit \(\times\) error) \(\not\equiv0\) unless error \(\equiv0\): detected.

**13.15** XOR stepwise: \(001\oplus010=011\); \(\oplus011=000\); \(\oplus101=101\); \(\oplus110=011\). Syndrome \(011\) = column \(3\). So position \(3\) is flipped. Corrected word: flip bit \(3\) of \(1110110\): \(\boxed{1100110}\). (Verify syndrome then \(0\).)

**13.16** \(\mathbb F_4^{\times}=\{1,\omega,\omega^2\}\), \(\omega^1=\omega,\omega^2=\omega^2,\omega^3=1\): cyclic generated by \(\omega\).

**13.17** \((\omega+1)^2=\omega^2+1=(\omega+1)+1=\omega\) in char \(2\) (cross term \(2\omega=0\)). Statement of Frobenius \((a+b)^2=a^2+b^2\).

**13.18** \(\theta^5=\theta^2+\theta+1\), \(\theta^6=\theta^2+1\), \(\theta^7=\theta^3+\theta=(\theta+1)+\theta=1\) as in G1.

**13.19** \(5^6\equiv8\): \(x=\boxed{6}\). At \(2048\) bits, listing powers is astronomically infeasible; no known fast classical inversion (stated belief).

**13.20** \(x^2+x+1\) at \(x=1\) mod \(3\) is \(3\equiv0\): root \(1\), reducible — quotient would have zero divisors, not a field. Correct: \(x^2+1\) values \(1,2,2\) at \(0,1,2\): no roots, irreducible over \(\mathbb F_3\). Quotient \(\mathbb F_3[x]/(x^2+1)\) has \(3^2=\boxed{9}\) elements: \(\mathbb F_9\).


---

## Chapter 14



**14.R1** \(3\cdot7=21\equiv1\pmod{20}\): \(d=\boxed{7}\).

**14.R2** \(4^3=64\equiv\boxed{31}\pmod{33}\).

**14.R3** \(31^7\equiv(-2)^7=-128\equiv\boxed{4}\pmod{33}\).

**14.G1** \(3d\equiv1\pmod{40}\): \(d=27\) (\(81\equiv1\)). \(c=9^3=729\bmod55\): \(729-13\cdot55=729-715=14\). Decrypt: \(14^{27}\bmod55\) — verify by Euler: \(9^{81}\equiv9\pmod{55}\) since \(81=2\cdot40+1\) and \(\gcd(9,55)=1\). Recovered \(\boxed{9}\).

**14.G2** \(19\equiv-4\): \(19^2=16\)? Compute directly: \(19^2=361\bmod23=361-345=16\); \(19^4=16^2=256\bmod23=256-253=3\); \(19^6=19^4\cdot19^2=3\cdot16=48\equiv2\). \(8^2=64\equiv18\); \(8^4=18^2=324\equiv324-322=2\); \(8^8=4\); \(8^{15}=8^8\cdot8^4\cdot8^2\cdot8=4\cdot2\cdot18\cdot8=1152\bmod23\): \(1152-50\cdot23=1152-1150=2\). Both \(\boxed{2}\).

**14.01** \(d=\boxed{7}\).

**14.02** \((-2)^7=-128\equiv\boxed{4}\pmod{33}\).

**14.03** \(5^6\bmod23=\boxed{8}\) (powers in Ch. 13.19 pattern).

**14.04** \(n_5\in\{1,6\}\). Index-\(2\) subgroup of \(A_5\) would be normal (index \(2\Rightarrow\) normal) and proper non-trivial, contradicting simplicity (stated). No such subgroup.

**14.05** Decryption can only return a residue in \(\{0,\ldots,n-1\}\): encryption of \(m=40\) uses \(40\bmod33=7\), so decryption returns \(7\), not \(40\). Hence \(m<n\) required.

**14.06** Orders \(\boxed{1,2,3,4,6}\) (60° increments of \(360/6\); no order \(5\)).

**14.07** \(ed=1+k\varphi(n)\). \(c^d=m^{ed}=m\cdot(m^{\varphi(n)})^k\equiv m\cdot1^k=m\pmod n\) by Euler, using \(\gcd(m,n)=1\).

**14.08** \(c_1c_2=(m_1m_2)^e\): multiplying ciphertexts multiplies plaintexts — an attacker can transform ciphertexts meaningfully without the key. Hence padding (OAEP) in real RSA.

**14.09** \(ab=6\cdot15=90\); \(90=4\cdot22+2\); \(\varphi(23)=22\), \(g^{22}\equiv1\), so \(g^{90}=g^2=25\equiv2\).

**14.10** Factoring hardness is an *assumption* (no proof that factoring is hard; quantum factoring exists). RSA correctness is proved; security is conditional on the assumption — label both.

**14.11** \(40\equiv7\pmod{33}\): encrypts as \(7\), decrypts to \(\boxed{7}\ne40\). Information lost mod \(n\); \(m<n\) is a genuine constraint.

**14.12** \(c=2^7=128\bmod33=128-99=29\). Decrypt: \(29^3\bmod33\): \(29\equiv-4\); \((-4)^3=-64\equiv-64+66=2\). \(\boxed{2}\) recovered.

**14.13** \(g^a=2^3=8\); \(g^b=2^5=32\equiv10\). Shared: \(10^3=1000\bmod11=1000-990=10\); \(8^5\bmod11\): \(8^2=9,8^4=4,8^5=32\equiv10\). Shared \(\boxed{10}\) (\(=2^{15}\bmod11\), \(2^{10}\equiv1\), \(2^{15}=2^5=10\) mod \(11\) check).

**14.14** \(60^\circ\) rotation has order \(6\) — allowed. Order \(5\) (72°) is excluded by the crystallographic restriction (stated): no periodic planar lattice has \(5\)-fold rotational symmetry.

**14.15** Mod \(p\): \(m^{ed}\equiv m\) by Fermat (\(ed\equiv1\pmod{p-1}\) since \((p-1)\mid\varphi(n)\)... \(ed=1+k(p-1)(q-1)\) so \(ed\equiv1\pmod{p-1}\)); similarly mod \(q\). CRT (stated) combines to equality mod \(pq=n\).

**14.16** \((g^b)^a=g^{ba}=g^{ab}=(g^a)^b\) by power laws in the abelian group \(\mathbb Z_p^{\times}\).

**14.17** A planar lattice's rotation symmetries have orders only \(1,2,3,4,6\). Idea: rotation matrix over \(\mathbb Z\) (lattice basis) has integer trace \(=2\cos\theta\), forcing \(\cos\theta\in\{0,\pm\tfrac12,\pm1\}\).

**14.18** Message coefficients form polynomial \(f\) of degree \(<k\) over \(\mathbb F_{256}\); codeword is \((f(\alpha_1),\ldots,f(\alpha_n))\) at \(n>k\) distinct points. Two distinct such polynomials agree in at most \(k-1\) points (Chapter 11 root bound on \(f-g\)), so distance \(\ge n-k+1\) (MDS property). Stated as the encoding idea; full theory deferred.

**14.19** Naive \(O(n^3)\); Strassen \(O(n^{2.81})\) (stated, 1969). Not proved here: proof uses block decomposition and induction — belongs to algorithms/numerical methods volume; this book records the stated exponent and its algebraic flavour.

**14.20** Signature \(s=m^d\): verification \(s^e=(m^d)^e=m^{de}\equiv m\). Forging \(s\) for a new \(m\) without \(d\) is the RSA problem (assumed hard, factoring-based, stated). Malleability caveat: products of signatures sign products of messages — padded hashing (named) is required in practice.


---

## Chapter 15



**15.R1** Elements of order \(2\): \(\mathbb Z_4\) has \(\boxed{1}\) (\(2\)); \(\mathbb Z_2\times\mathbb Z_2\) has \(\boxed{3}\). Invariant differs.

**15.R2** Non-identity \(a\): \(\operatorname{ord}(a)\mid p\), \(\ne1\), so \(=p=\langle a\rangle\): cyclic.

**15.R3** Sylow (stated) guarantees subgroups of orders \(\boxed{2}\) and \(\boxed{3}\) in any group of order \(6\).

**15.G1** If some \(a\) has order \(4\): \(\langle a\rangle=G\cong\mathbb Z_4\). Else every element order \(\le2\); pick independent \(a,b\) of order \(2\): \(\langle a\rangle\times\langle b\rangle\) has \(4\) elements \(=G\cong\mathbb Z_2\times\mathbb Z_2\). Invariant: number of order-\(2\) elements (\(1\) vs \(3\)).

**15.G2** Abelian: \(\mathbb Z_6\) yes, \(S_3\) no. Order-\(2\) elements: \(\mathbb Z_6\) has \(1\) (\(3\)); \(S_3\) has \(3\) transpositions. Either invariant alone excludes isomorphism.

**15.01** \(\mathbb Z_4\): \(1\) element of order \(2\); \(\mathbb Z_2\times\mathbb Z_2\): \(3\).

**15.02** Unique type \(\boxed{\mathbb Z_p}\), cyclic.

**15.03** \(\boxed{1}\): \(\mathbb Z_6\cong\mathbb Z_2\times\mathbb Z_3\).

**15.04** \(\mathbb Z_8,\ \mathbb Z_4\times\mathbb Z_2,\ \mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2\).

**15.05** \(\{A:\det A=1\}=SL_2(\mathbb R)\).

**15.06** \(\mathbb Z_6\) abelian, \(S_3\) non-abelian: invariant differs.

**15.07** Isomorphism preserves every invariant, so different invariants obstruct isomorphism. Equality on finitely many invariants does not construct an isomorphism; one needs canonical forms/classification or an explicit verified isomorphism.

**15.08** Conjugation by the involution \(b\) is an automorphism of the normal \(\langle a\rangle\cong\mathbb Z_3\) (normality from stated Sylow in the sketch). \(\operatorname{Aut}(\mathbb Z_3)\) has order \(2\) (multiplication by the units \(1,2\) mod \(3\)). Since \(b\) has order \(2\) and does not centralise \(a\) in this branch, its conjugation action is the non-trivial automorphism, multiplication by \(2\): \(a\mapsto a^2=a^{-1}\).

**15.09** Chapter 8 states Sylow and finite abelian structure. The classification of finite simple groups (CFSG) is a separate, far larger stated theorem (15.4) — neither is proved in this book.

**15.10** Equal counts of order-\(2\) elements is one invariant matching; isomorphism requires a structure-preserving bijection. Without a classification theorem covering the case or an explicit map verified operation-by-operation, the inference is invalid.

**15.11** Missing type: \(\mathbb Z_2\times\mathbb Z_2\) (three elements of order \(2\), exponent \(2\)). Profile differs from \(\mathbb Z_4\) (one order-\(2\) element, exponent \(4\)).

**15.12** \(\{1,3,5,7\}\) all self-inverse under multiplication mod \(8\): exponent \(2\), abelian of order \(8\): \(\boxed{\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2}\).

**15.13** Frobenius: \(1\mapsto1\), \(\omega\mapsto\omega^2=\omega+1\), \(\omega^2\mapsto(\omega^2)^2=\omega^4=\omega\). Bijective, preserves \(+,\cdot\) (char \(2\)): an \(\boxed{\text{automorphism}}\) of \(\mathbb F_4\) (the Galois automorphism — preview Chapter 16).

**15.14** \(\det\operatorname{diag}(t,1)=t\) for any \(t\ne0\): surjective. (Also \(\det\) is a homomorphism: \(\det(AB)=\det A\det B\).)

**15.15** Orders divide \(4\): \(1,2,4\). If order \(4\) element: cyclic \(\mathbb Z_4\). Else exponent \(2\): \((ab)^2=e\Rightarrow ab=b^{-1}a^{-1}=ba\) (each element self-inverse): abelian, pick independent \(a,b\): \(\mathbb Z_2\times\mathbb Z_2\). Exhaustive and both realised.

**15.16** Steps: (i) Sylow stated: normal \(3\)-Sylow \(\langle a\rangle\). (ii) Element \(b\) order \(2\) exists (Sylow stated). (iii) If \(b\) centralises \(a\): \(\langle ab\rangle\) order \(6\) cyclic \(\mathbb Z_6\). (iv) Else conjugation action order \(2\) on \(\operatorname{Aut}(\mathbb Z_3)\): \(a\mapsto a^{-1}\): relations of \(S_3\): isomorphic to \(S_3\) (map \(a\mapsto(123),b\mapsto(12)\); verify relations generate). Two types; both occur. Stated steps flagged (i),(ii).

**15.17** \(e=(ab)^2=abab\Rightarrow ab=(ab)^{-1}=b^{-1}a^{-1}=ba\) using \(a^{-1}=a,b^{-1}=b\).

**15.18** Via stated prime-power decomposition at \(p^2\): exponent partitions of \(2\): \([2]\Rightarrow\mathbb Z_{p^2}\); \([1,1]\Rightarrow\mathbb Z_p\times\mathbb Z_p\). Exactly \(\boxed{2}\) types.

**15.19** By 10.20, maximal ideals of \(\mathbb Q[x]\) are exactly \((f)\) with \(f\) irreducible over \(\mathbb Q\). The degree-\(1\) case \((x-a)\), \(a\in\mathbb Q\), gives quotients \(\mathbb Q\) (evaluation); irreducibles \(f\) of degree \(>1\) give non-trivial field extensions \(\mathbb Q[x]/(f)\). So maximal ideals correspond to irreducible polynomials — "points" \(a\) are only the degree-\(1\) instances.

**15.20** Stated: every finite simple group is cyclic of prime order, alternating \(A_n\) (\(n\ge5\)), of Lie type, or one of \(26\) sporadics. Proof scale: tens of thousands of journal pages by many contributors — cannot fit a first course; hence stated-not-proved discipline throughout this volume.


---

## Chapter 16



**16.R1** Guaranteed (Sylow, stated): orders \(\boxed{4}\) and \(\boxed{3}\) (2- and 3-Sylows). Lagrange-permitted absent: \(\boxed{6}\).

**16.R2** \(\boxed{\mathbb F_4}\), \(\boxed{4}\) elements, characteristic \(\boxed{2}\).

**16.R3** \(G/\ker\varphi\cong\operatorname{im}\varphi\) for any homomorphism \(\varphi\).

**16.G1** Set \(\mathbb Q_{>0}\), op \(\cdot\). Closure: product of positives positive. Associativity inherited. Identity \(1\). Inverse of \(a\): \(1/a>0\). Abelian inherited. Conclusion: \(\boxed{\text{a group}}\) (abelian). No isomorphism claim needed — it *is* the group \((\mathbb Q_{>0},\cdot)\).

**16.G2** Order-\(6\) subgroup of \(A_4\): none (class-size argument reported in Ch. 4; Sylow stated gives no \(6\)). \(\mathbb F_{32}\): exists, unique up to iso — stated-not-proved (Ch. 12). \(A_5\) simple: stated-not-proved (Ch. 6).

**16.01** Guaranteed: \(4\) (and \(3\)). Absent despite dividing \(12\): \(\boxed{6}\).

**16.02** \(\boxed{\mathbb F_4}\), \(4\) elements.

**16.03** \(G/\ker\varphi\cong\operatorname{im}\varphi\).

**16.04** Identity \(\boxed{1}\); inverse of \(3/4\) is \(\boxed{4/3}\); group (G1).

**16.05** \((p)\triangleleft\mathbb Z\) maximal; \(\mathbb Z/(p)\cong\mathbb F_p\) a field.

**16.06** Order \(\operatorname{lcm}(3,2)=\boxed{6}\); sign \((-1)^2(-1)^1=\boxed{-1}\), odd.

**16.07** Inverting every non-zero element (plus commutativity in our convention); zero divisors and non-units disappear.

**16.08** Without closure the operation is not on the set at all — identities/inverses talk is meaningless. Closure is the gatekeeper check (strategy step 2).

**16.09** \(G/\ker\varphi\cong\operatorname{im}\varphi\subseteq H\) (isomorphism, not equality). If \(\varphi\) is surjective, \(\operatorname{im}\varphi=H\), so \(G/\ker\varphi\cong H\) — still \(\cong\), and \(G/N\) is a set of cosets, never literally \(G\) or \(H\).

**16.10** Step 4 violated: preservation must be proved for all pairs from the formula; samples prove nothing.

**16.11** Chapter 8 *states* Sylow and finite abelian structure; Chapter 6 states \(A_n\) simplicity (\(n\ge5\)); Chapter 12 states \(\mathbb F_{p^n}\) existence/uniqueness; Chapter 15 states CFSG shape; Gauss's lemma stated Chapter 11; crystallographic restriction stated Chapter 14. None is proved in this volume.

**16.12** \(a*b=a+b+1=b+a+1=b*a\): \(\boxed{\text{abelian}}\) (it is \(\mathbb Z\) in disguise, Ch. 3 — conclusion correct by direct computation).

**16.13** Galois theory: field automorphisms fixing the base field. Representation theory: homomorphisms \(G\to GL_n(\mathbb C)\) (linear actions).

**16.14** \((\omega+1)^2=\omega\) (Ch. 13); \(+\omega=\omega+\omega=0\) in char \(2\): \(\boxed{0}\).

**16.15** Groups: \(G/N\) for \(N\triangleleft G\). Rings: \(R/I\) for ideals \(I\). Fields: only trivial quotients (\(0\) ideal gives the field itself; whole ring gives zero ring) — no proper field quotients.

**16.16** Closure: \(a,b>0\Rightarrow ab>0\). Associativity from \(\mathbb Q\). Identity \(1\): \(1\cdot a=a\). Inverse \(1/a>0\): \(a\cdot(1/a)=1\). All axioms: group (abelian).

**16.17** \(A_4\): no subgroup of order \(6\) (Lagrange converse fails; Sylow stated covers \(4,3\) only). Finite fields: \(\mathbb F_{p^n}\) exist uniquely up to iso exactly at prime powers — stated-not-proved (Ch. 12).

**16.18** Units \(\{1,5\}\), \(5^2\equiv1\), group order \(2\). Unique group of order \(2\) is cyclic (Ch. 15). Explicit iso: \(\mathbb Z_2\to\mathbb Z_6^{\times}\), \(0\mapsto1,1\mapsto5\); verify \(5+\)... multiplication: \(1\mapsto5\) respects: \(5\cdot5=1\) matches \(1+1=0\). Hence \(\boxed{\cong}\).

**16.19** Groups: kernels are normal subgroups (Ch. 5), giving \(G/N\) and measuring injectivity. Rings: kernels are ideals (Ch. 10), giving \(R/I\) and detecting fields/domains via maximal/prime ideals. Fields/extensions: evaluation kernels \((m_\alpha)\) *are* the minimal-polynomial ideals (Ch. 12), turning roots into degree — one kernel idea, three structures.

**16.20** Bridge memo (model): "This volume supplies minimal polynomials, tower degrees (Ch. 12), \(A_n\) simplicity for \(n\ge5\) (stated, Ch. 6), and quotient/isomorphism discipline. Galois theory would add: for a polynomial extension, the group of automorphisms fixing the base field, and the correspondence with intermediate fields (stated here as terrain only). Nothing in this paragraph is proved in this volume; it is a labelled preview."
