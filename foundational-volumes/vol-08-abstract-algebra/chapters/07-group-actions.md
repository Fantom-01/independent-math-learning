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

<!-- SOLUTIONS -->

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
