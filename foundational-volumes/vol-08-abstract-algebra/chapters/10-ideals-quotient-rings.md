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

<!-- SOLUTIONS -->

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
