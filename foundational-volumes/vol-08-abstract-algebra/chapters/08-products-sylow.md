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

<!-- SOLUTIONS -->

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
