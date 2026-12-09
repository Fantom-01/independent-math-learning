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

<!-- SOLUTIONS -->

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
