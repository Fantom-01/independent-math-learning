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

<!-- SOLUTIONS -->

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
