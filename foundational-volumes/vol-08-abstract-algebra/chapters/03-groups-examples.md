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

<!-- SOLUTIONS -->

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
