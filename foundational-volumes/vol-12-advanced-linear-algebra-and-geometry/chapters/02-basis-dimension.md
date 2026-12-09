# 2. Linear Independence, Bases, and Dimension

**Starting point:** Span and subspaces from Chapter 1; linear systems from Volume 5.

**Destination:** Test independence over a general field, recognise bases, prove and use dimension invariance, and apply the infinite-dimensional warnings (polynomials, shifting).

## Readiness check

- **2.R1:** Are \((1,0),(2,0)\) in \(\mathbb{R}^2\) linearly independent? Give a nontrivial relation or prove none.
- **2.R2:** Solve \(a(1,1)+b(1,-1)=(3,1)\) for \(a,b\).
- **2.R3:** Express \((0,1)\) in the basis \(\{(1,1),(1,-1)\}\).

## 2.1 Independence and dependence

Vectors \(\mathbf{v}_1,\dots,\mathbf{v}_k\) are **linearly independent** if \(a_1\mathbf{v}_1+\cdots+a_k\mathbf{v}_k=\mathbf0\) implies all \(a_i=0\); otherwise **dependent**: some nontrivial combination gives \(\mathbf0\). Equivalent tests (*proved* in Volume 5 for \(\mathbb{R}^n\), same proofs over any field avoiding division by zero only — field axioms suffice): for \(k\ge2\), dependence iff one vector lies in the span of the others; a set containing \(\mathbf0\) or a repeated vector is dependent; any dependent set has a minimal dependent subset whose removal preserves span.

### Worked example: independence by coordinates

Are \((1,2),(2,1)\) independent in \(\mathbb{R}^2\)? \(a(1,2)+b(2,1)=\mathbf0\) gives \(a+2b=0,\ 2a+b=0\). Multiply/doubling: subtract: \(-3b=0\), \(b=0\), then \(a=0\). Independent. The determinant \(1\cdot1-2\cdot2=-3\ne0\) is the same test in matrix clothing (Volume 5).

Over \(\mathbb{F}_2\) the same-looking pair \((1,1),(1,1)\) is dependent (equal vectors), while \((1,0),(0,1),(1,1)\) in \(\mathbb{F}_2^2\) is dependent since \((1,0)+(0,1)+(1,1)=\mathbf0\) (characteristic 2: \(1+1=0\)). Field arithmetic is not decoration.

## 2.2 Bases and coordinates

A **basis** is an independent spanning set. Every \(\mathbf{v}\in V\) then has a **unique** expression as a combination of basis vectors (*proved*: two expressions subtracted give a dependence relation, forcing coefficients equal). Those coefficients are the **coordinates** of \(\mathbf{v}\) in that basis. Standard basis of \(\mathbb{F}^n\): \(e_i\).

### Worked example: coordinates in a skewed basis

Basis \(\mathbf{b}_1=(1,1),\ \mathbf{b}_2=(1,-1)\) of \(\mathbb{R}^2\) (independent: \(a\mathbf{b}_1+b\mathbf{b}_2=\mathbf0\Rightarrow a+b=0,\ a-b=0\Rightarrow a=b=0\); spanning: dimension count or solve). Coordinates of \((3,1)\): \(a+b=3,\ a-b=1\Rightarrow a=2,b=1\). So \((3,1)=2\mathbf{b}_1+\mathbf{b}_2\); coordinates \((2,1)_{\mathcal{B}}\) — different numbers from standard coordinates \((3,1)\), same vector. Coordinates are basis-relative, vectors are not.

:::figure basis-coordinates
Basis vectors \(\mathbf{b}_1=(1,1),\mathbf{b}_2=(1,-1)\) (diagonals) and the vector \((3,1)=2\mathbf{b}_1+\mathbf{b}_2\) drawn as the parallelogram sum: two steps along \(\mathbf{b}_1\) then one along \(\mathbf{b}_2\) reach \((3,1)\). The grid is the \(\mathcal{B}\)-grid (skew); the vector is basis-free.
:::

:::figure shift-polynomials
Polynomials \(1,x,x^2,x^3,\dots\) on a line (degrees increasing): any finite set spans only up to its maximal degree \(D\), and \(x^{D+1}\) lies outside — \(\mathbb{F}[x]\) has no finite basis. The shift \(S(p)=xp\) moves each basis vector one step right: injective, never surjective onto \(1\) (§2.3).
:::

## 2.3 Dimension

**Steinitz exchange / dimension theorem (stated with proof sketch).** *Any two bases of \(V\) (finite-dimensional) have the same number of elements* — the **dimension** \(\dim V\). Proof idea: each basis vector of one basis is a combination of the other; counting nonzero coefficients gives both inequalities \(|\mathcal{B}|\le|\mathcal{C}|\) and reverse via the exchange argument (standard linear-algebra proof; *sketched here, full proof in references*). Consequences used constantly: \(k\) independent vectors span a \(k\)-dimensional subspace; \(k\) vectors in an \(n\)-dimensional space with \(k>n\) are dependent; an independent set of size \(n=\dim V\) is a basis; spanning set of size \(n\) is a basis.

Infinite-dimensional spaces exist: \(\mathbb{F}[x]\) has basis \(1,x,x^2,\dots\) (no finite spanning set). The **shift operator** \(S(p)=xp\) on \(\mathbb{F}[x]\) is injective but not surjective (\(1\) has no preimage) — finite-dimensional intuition ("injective \(\Leftrightarrow\) surjective") fails exactly beyond finite dimension (Chapter 3 states the finite version with proof).

### Worked example: dimension of a solution space

Solutions of \(x+2y-z=0\) in \(\mathbb{R}^3\) (Chapter 1 subspace): parametrise \(z=x+2y\): \((x,y,x+2y)=x(1,0,1)+y(0,1,2)\). Two independent spanning vectors \(\Rightarrow\) dimension \(2\) (a plane, as pictured). Rank–nullity (Chapter 3) generalises: \(\dim\ker A+\dim\operatorname{im}A=n\).

Common mistakes: (i) calling a spanning set a basis without independence (or vice versa); (ii) assuming dimension is field-independent (Exercise 1.20); (iii) extending finite-dim counting ("\(n\) vectors in \(\mathbb{R}^n\) always independent") — falsely, e.g. \((1,0),(2,0)\).

### Guided practice

- **2.G1:** Coordinates of \((1,0)\) in basis \(\{(1,1),(1,-1)\}\).
- **2.G2:** Is \(\{(1,0),(0,1),(1,1)\}\) a basis of \(\mathbb{R}^2\)? Which property fails?

## Chapter summary

Independence means only the trivial combination gives zero; bases are independent spanning sets with unique coordinates. Finite bases all have the same size: dimension (Steinitz, sketched). Counting consequences (more vectors than dimension \(\Rightarrow\) dependent; size-\(n\) independent \(\Rightarrow\) basis) are the daily tools. Infinite-dimensional spaces need care: shifting breaks finite intuition.

## Independent exercises

### A. Fluency

- **2.01:** Independent or dependent: \((1,1),(2,2)\) in \(\mathbb{R}^2\)?
- **2.02:** Coordinates of \((5,3)\) in standard basis (trivially?) — state them.
- **2.03:** Dimension of \(\operatorname{span}\{(1,0,0),(0,1,0)\}\).
- **2.04:** Relation witnessing dependence of \((1,0),(0,1),(1,1)\) over \(\mathbb{R}\).
- **2.05:** Is \(\{(1,0,0),(0,1,0),(0,0,1)\}\) a basis of \(\mathbb{R}^3\)?
- **2.06:** \(a(1,2)+b(2,1)=\mathbf0\) forces \(a=b=0\) — which determinant?

### B. Understanding

- **2.07:** Why are coordinates unique in a basis (proof in one line)?
- **2.08:** State two counting consequences of dimension invariance.
- **2.09:** Why is \(\mathbb{F}[x]\) infinite-dimensional (no finite spanning set)?

### C. Checks and counterexamples

- **2.10:** Claim: "Any \(n\) vectors in \(\mathbb{R}^n\) form a basis." Refute.
- **2.11:** Claim: "An independent set always spans." Refute.

### D. Applications

- **2.12:** Basis for solution space of \(x-y+z=0\) (two vectors) and dimension.
- **2.13:** Change coordinates: \((2,2)\) in \(\mathcal{B}=\{(1,1),(1,-1)\}\).
- **2.14:** Shift \(S\) on \(\operatorname{span}\{1,x\}\): matrix in that basis? (Is it closed under \(S\)? \(S(x)=x^2\) escapes — state the issue.)

### E. Transfer and review

- **2.15:** Over \(\mathbb{F}_2\): \((1,0),(0,1),(1,1)\) dependent — relation with \(1+1=0\).
- **2.16:** Show \(\{(1,0),(1,1)\}\) is a basis of \(\mathbb{R}^2\) (independence + span or counting).
- **2.17:** Dimension of \(\{(x,y,z):x+y+z=0\}\).
- **2.18:** Minimal dependent subset argument: dependence of \(\{\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3\}\) with \(\mathbf{v}_3=\mathbf{v}_1+\mathbf{v}_2\) — relation.
- **2.19:** Polynomials \(1,x,x^2\) independent in \(\mathbb{F}[x]\) (coefficient comparison).

### F. Optional challenge

- **2.20:** Exchange lemma in miniature: basis \(\mathcal{B}=\{e_1,e_2\}\) of \(\mathbb{R}^2\), independent set \(\mathcal{S}=\{(1,1)\}\). Show \(\{(1,1),e_2\}\) is a basis by coordinates (one exchange step), illustrating Steinitz.

<!-- SOLUTIONS -->

**2.R1** Dependent: \(\boxed{2(1,0)-(2,0)=\mathbf0}\) nontrivial relation.

**2.R2** \(a+b=3,\ a-b=1\Rightarrow\boxed{a=2,b=1}\).

**2.R3** \(a+b=0,\ a-b=1\Rightarrow a=1/2,b=-1/2\): \(\boxed{(1/2,-1/2)_{\mathcal B}}\).

**2.G1** \(a+b=1,\ a-b=0\Rightarrow a=b=1/2\): \(\boxed{(1/2,1/2)}\).

**2.G2** No: dependent ((1,0)+(0,1)−(1,1)=0), so not a basis despite spanning.

**2.01** Dependent: \((2,2)=2(1,1)\).

**2.02** \(\boxed{(5,3)}\) (coefficients of \(e_1,e_2\)).

**2.03** \(\boxed2\).

**2.04** \(\boxed{(1,0)+(0,1)-(1,1)=\mathbf0}\).

**2.05** Yes: standard basis (independent, spans \(\mathbb{R}^3\) trivially).

**2.06** Determinant \(\boxed{-3\ne0}\) (matrix \(\begin{pmatrix}1&2\\2&1\end{pmatrix}\)).

**2.07** Difference of two coordinate expressions is a combination equal to \(\mathbf0\); independence forces every coefficient difference to be \(0\).

**2.08** E.g.: (i) \(k>n\) vectors in \(n\)-dim space are dependent; (ii) an independent set of size \(n\) is a basis (and a spanning set of size \(n\) is a basis).

**2.09** \(x^N\) for large \(N\) cannot be a combination of finitely many polynomials of bounded degree; any finite set has max degree \(D\), and \(x^{D+1}\) is outside its span.

**2.10** \((1,0),(2,0)\) in \(\mathbb{R}^2\): \(n=2\) vectors, dependent, span is a line. Counting needs independence or spanning — size alone is insufficient.

**2.11** \(\{(1,0)\}\) in \(\mathbb{R}^2\) is independent but spans only the \(x\)-axis.

**2.12** \(z=y-x\)? From \(x-y+z=0\): \(z=y-x\); \((x,y,y-x)=x(1,0,-1)+y(0,1,1)\). Basis \(\boxed{\{(1,0,-1),(0,1,1)\}}\), dimension \(\boxed2\).

**2.13** \(a+b=2,\ a-b=2\Rightarrow a=2,b=0\): \(\boxed{(2,0)_{\mathcal B}}\) (indeed \((2,2)=2(1,1)\)).

**2.14** Not closed: \(S(x)=x^2\notin\operatorname{span}\{1,x\}\), so no matrix on that 2-dim space represents \(S\); shift needs the whole \(\mathbb{F}[x]\). (On \(\operatorname{span}\{1,x,x^2\}\) truncated shift would drop \(x^2\) — a different operator.)

**2.15** \((1,0)+(0,1)+(1,1)=(0,0)\) in \(\mathbb{F}_2\) since \(1+1=0\) componentwise: coefficients \((1,1,1)\) nontrivial.

**2.16** Independence: \(a(1,0)+b(1,1)=\mathbf0\Rightarrow b=0\) (2nd coord), \(a=0\). Spanning: \((x,y)=(x-y)(1,0)+y(1,1)\). Basis.

**2.17** \(z=-x-y\): \((x,y,-x-y)=x(1,0,-1)+y(0,1,-1)\): dimension \(\boxed2\).

**2.18** \(\boxed{\mathbf{v}_1+\mathbf{v}_2-\mathbf{v}_3=\mathbf0}\).

**2.19** \(a+bx+cx^2=0\) polynomial \(\Rightarrow\) all coefficients \(0\) (definition of polynomial equality).

**2.20** \(\{(1,1),(0,1)\}\): independence: \(a(1,1)+b(0,1)=\mathbf0\Rightarrow a=0,b=0\). Span: \((x,y)=x(1,1)+(y-x)(0,1)\). Basis — one basis vector exchanged for the independent vector, Steinitz in miniature.
