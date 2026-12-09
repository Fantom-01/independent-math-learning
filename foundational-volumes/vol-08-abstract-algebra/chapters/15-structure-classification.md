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

<!-- SOLUTIONS -->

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
