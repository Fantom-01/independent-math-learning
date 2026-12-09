# 5. Dual Spaces, Dual Maps, and Annihilators

**Starting point:** Linear maps from Chapter 3; change of basis from Chapter 4.

**Destination:** Construct the dual space \(V^*\), compute dual bases and annihilators, define dual maps with the transpose matrix law, and state double-dual reflexivity in finite dimensions.

## Readiness check

- **5.R1:** Is \(f(x,y)=2x-y\) a linear functional \(\mathbb{R}^2\to\mathbb{R}\)? Test homogeneity.
- **5.R2:** Coordinates of \((3,1)\) in \(\mathcal{B}=\{(1,1),(1,-1)\}\).
- **5.R3:** For \(T(x,y)=(x+y,x-y)\), compute \(\ker T\).

## 5.1 The dual space

\(V^*=\{\)linear maps \(V\to\mathbb{F}\}\), with pointwise operations, is a vector space over \(\mathbb{F}\) (*verified directly: sums/scalar multiples of linear functionals are linear*). Elements are **functionals**. If \(\{\mathbf{e}_i\}\) is a basis of \(V\), the **dual basis** \(\{\mathbf{e}^i\}\) is defined by \(\mathbf{e}^i(\mathbf{e}_j)=\delta_{ij}\) (evaluation extracts the \(i\)-th coordinate: \(\mathbf{e}^i(\sum a_j\mathbf{e}_j)=a_i\)). For a general basis \(\{\mathbf{b}_j\}\), dual basis \(\{\mathbf{b}^j\}\) similarly: \(\mathbf{b}^j(\mathbf{b}_k)=\delta_{jk}\).

### Worked example: dual basis for a skewed basis

\(\mathcal{B}=\{\mathbf{b}_1=(1,1),\mathbf{b}_2=(1,-1)\}\) in \(\mathbb{R}^2\). Seek \(\mathbf{b}^1(x,y)=\alpha x+\beta y\) with \(\mathbf{b}^1(\mathbf{b}_1)=1,\ \mathbf{b}^1(\mathbf{b}_2)=0\): \(\alpha+\beta=1,\ \alpha-\beta=0\Rightarrow\alpha=\beta=1/2\). So \(\mathbf{b}^1(x,y)=(x+y)/2\). Similarly \(\mathbf{b}^2(x,y)=(x-y)/2\) (check: \(\mathbf{b}^2(\mathbf{b}_1)=0,\ \mathbf{b}^2(\mathbf{b}_2)=1\)). Indeed \(\mathbf{b}^1(3,1)=2,\ \mathbf{b}^2(3,1)=1\): the \(\mathcal{B}\)-coordinates of Chapter 2, recovered as dual evaluations. Dual basis computation is solving the transpose system.

:::figure dual-basis
Functionals \(\mathbf{b}^1(x,y)=(x+y)/2,\ \mathbf{b}^2(x,y)=(x-y)/2\) as level lines: \(\mathbf{b}^1\)-levels are lines \(x+y=\)const (perpendicular to \((1,1)\) in the standard picture), \(\mathbf{b}^2\)-levels \(x-y=\)const. Evaluating at \((3,1)\) (dot) reads coordinates \((2,1)\) — dual basis as coordinate extractors, drawn.
:::

:::figure annihilator
Annihilator of \(\operatorname{span}\{(1,1)\}\) in \((\mathbb{R}^2)^*\) (Exercise 5.G2): functionals \(a(x-y)\) (one-dimensional, drawn as level lines \(x-y=\)const with the direction \((1,1)\) along a level line). Vanishing on the span direction is exactly constancy along it: \(S^\circ\) is the space of functionals vanishing on \(S\).
:::

## 5.2 Dimension of \(V^*\), double dual

**Theorem (finite-dimensional).** *If \(\dim V=n\) finite, \(\dim V^*=n\), and \(V^{**}\cong V\) canonically via \(\operatorname{ev}_{\mathbf{v}}(\varphi)=\varphi(\mathbf{v})\).* (*Proof status: dual basis has \(n\) elements, independent (evaluate a combination on basis vectors) and spanning (any \(\varphi=\sum\varphi(\mathbf{b}_j)\mathbf{b}^j\) — both steps shown here, so dimension is proved for finite \(n\). Canonical double-dual map: injective (functionals separate points: coordinate functionals do), hence isomorphism by dimension equality — proved/sketched. Infinite-dimensional spaces need not be reflexive (stated; see references).*)

## 5.3 Dual maps and annihilators

For \(T:V\to W\), define \(T^*:W^*\to V^*\) by \(T^*(\psi)=\psi\circ T\). Linearity of \(T^*\) (*direct check*). Matrix law: in dual bases, \([T^*]=[T]^{\mathsf{T}}\) (*proved*: \((T^*\psi)(\mathbf{v})=\psi(T\mathbf{v})\); components: \((T^*\psi)_j=\sum_i [T]_{ij}\psi_i\) — the transpose action; computation shown in references sketch §5.3 below). Rank: \(\operatorname{rank}T^*=\operatorname{rank}T\) (row rank = column rank for matrices — Volume 5; dimension consequence).

**Annihilator:** for \(S\subseteq V\), \(S^\circ=\{\varphi\in V^*:\varphi|_S=0\}\), a subspace of \(V^*\). \(\dim S^\circ=\dim V-\dim\operatorname{span}S\) (finite-dim; *proved via dual basis extension / rank–nullity applied to restriction map — sketched*). Double annihilator: \((S^\circ)^\circ=\operatorname{span}S\) under the canonical identification (finite-dim, stated).

### Worked example: transpose in coordinates

\(T(x,y)=(2x-y,x)\), \([T]=\begin{pmatrix}2&-1\\1&0\end{pmatrix}\) (std). \([T^*]=\begin{pmatrix}2&1\\-1&0\end{pmatrix}\). Check directly: \(\psi(u,v)=au+bv\); \((T^*\psi)(x,y)=\psi(2x-y,x)=a(2x-y)+b x=(2a+b)x-a y\). So \(T^*(a,b)=(2a+b,-a)\) in std dual coordinates — matrix \(\begin{pmatrix}2&1\\-1&0\end{pmatrix}\) acting on \((a,b)\): first component \(2a+b\) ✓, second \(-a\) ✓.

Common mistakes: (i) confusing \(V\) with \(V^*\) (no canonical identification without extra structure — inner product in Chapter 7 provides one, basis-dependently via Riesz); (ii) dual basis = reciprocal vectors only in the dual-basis definition (coordinate extraction), not "perpendicular vectors" unless an inner product is fixed; (iii) annihilator of a span vs of a set (equal: \(S^\circ=(\operatorname{span}S)^\circ\), by linearity).

### Guided practice

- **5.G1:** Dual basis of standard basis in \(\mathbb{R}^2\): \(\mathbf{e}^1(x,y),\mathbf{e}^2(x,y)\).
- **5.G2:** Annihilator of \(\operatorname{span}\{(1,1)\}\) in \((\mathbb{R}^2)^*\): conditions on \(\varphi(x,y)=ax+by\).

## Chapter summary

Functionals form \(V^*\); dual bases extract coordinates. Finite-dimensionally \(\dim V^*=\dim V\) and \(V^{**}\cong V\) canonically (proved/sketched). Dual maps transpose matrices; annihilators measure codimension of spans. Duality is canonical in a way bases are not: no choices were made to define \(V^*\) or \(T^*\).

## Independent exercises

### A. Fluency

- **5.01:** \(\mathbf{e}^1(3,4)\) in \(\mathbb{R}^2\) standard dual basis.
- **5.02:** \(\mathbf{b}^1(3,1),\mathbf{b}^2(3,1)\) for §5.1 basis (values).
- **5.03:** \(\dim(\mathbb{R}^3)^*\).
- **5.04:** Is \(f(x,y)=xy\) in \((\mathbb{R}^2)^*\)? Test \(f(2,0)\) vs \(2f(1,0)\).
- **5.05:** \(T^*\) matrix for \([T]=\begin{pmatrix}1&2\\3&4\end{pmatrix}\).
- **5.06:** Annihilator dimension: \((\operatorname{span}\{(1,0,0),(0,1,0)\})^\circ\) in \((\mathbb{R}^3)^*\).

### B. Understanding

- **5.07:** Why is \(V^*\) a vector space (closure argument)?
- **5.08:** Why is there no canonical \(V\cong V^*\) without extra structure (basis or inner product)?
- **5.09:** Show \(S^\circ=(\operatorname{span}S)^\circ\) in one line.

### C. Checks and counterexamples

- **5.10:** Claim: "Dual basis vectors are perpendicular to primal basis vectors." Missing structure?
- **5.11:** Claim: "\(\dim V^*=\dim V\) for all \(V\)." Counterexample dimension (infinite)?

### D. Applications

- **5.12:** Constraint functional: \(x+2y=0\) line annihilator in dual: \(\varphi\) proportional to \((1,2)\) — state.
- **5.13:** \(T^*(a,b)\) for \(T(x,y)=(x+y,x-y)\) (compute via \(\psi(T\mathbf{v})\)).
- **5.14:** Let \(\{\mathbf{b}_j\}\) be a basis of \(V\) with dual basis \(\{\mathbf{b}^j\}\). Show that the evaluations \(\operatorname{ev}_{\mathbf{b}_j}\in V^{**}\) form the dual basis of \(\{\mathbf{b}^j\}\) in \(V^*\) (i.e. \(\operatorname{ev}_{\mathbf{b}_j}(\mathbf{b}^k)=\delta_{jk}\)), so they correspond to \(\{\mathbf{b}_j\}\) under \(V^{**}\cong V\).

### E. Transfer and review

- **5.15:** Verify \(\mathbf{b}^1(\mathbf{b}_1)=1,\mathbf{b}^1(\mathbf{b}_2)=0\) for §5.1 formulas.
- **5.16:** Double dual: \(\operatorname{ev}_{(3,1)}(\mathbf{b}^1)=2\) (value).
- **5.17:** \(\ker T^*\) vs \(\operatorname{im}T\): \((\operatorname{im}T)^\circ=\ker T^*\) (state dimension consequence for rank).
- **5.18:** Functional \(f(p)=\) coefficient of \(x^2\) on \(\operatorname{span}\{1,x,x^2\}\): dual basis element \(\mathbf{e}^3\)? Name it.
- **5.19:** Restriction map \(V^*\to(\operatorname{span}S)^*\): kernel is \(S^\circ\) (state).

### F. Optional challenge

- **5.20:** Show functionals separate points: if \(\mathbf{v}\ne\mathbf0\) in finite-dim \(V\), some \(\varphi\) has \(\varphi(\mathbf{v})\ne0\) (extend \(\{\mathbf{v}\}\) to a basis, take its dual coefficient functional). Why does this fail to give reflexivity in infinite dimensions without algebraic dual care? (Statement only.)

<!-- SOLUTIONS -->

**5.R1** Yes: \(f(a\mathbf{u})=a f(\mathbf{u})\), additive — linear functional \(\boxed{(2,-1)}\) in std dual coords.

**5.R2** \(\boxed{(2,1)}\).

**5.R3** \(x+y=x-y=0\Rightarrow x=y=0\): \(\boxed{\{\mathbf0\}}\).

**5.G1** \(\mathbf{e}^1(x,y)=\boxed{x}\), \(\mathbf{e}^2(x,y)=\boxed{y}\).

**5.G2** \(\varphi(1,1)=a+b=0\): annihilator \(=\{(a,-a)\}\), functionals \(\boxed{a(x-y)}\) (1-dim).

**5.01** \(\boxed3\).

**5.02** \(\mathbf{b}^1(3,1)=(3+1)/2=\boxed2\); \(\mathbf{b}^2(3,1)=(3-1)/2=\boxed1\).

**5.03** \(\boxed3\).

**5.04** No: \(f(2,0)=0\), \(2f(1,0)=0\) passes here; use \((1,1)\): \(f(2,2)=4\ne2f(1,1)=2\). Not linear.

**5.05** \(\boxed{\begin{pmatrix}1&3\\2&4\end{pmatrix}}\).

**5.06** \(\dim\operatorname{span}=2\), so \(\dim S^\circ=3-2=\boxed1\) (functionals \(c\cdot z\)-coordinate).

**5.07** Pointwise sum/scalar multiple of linear maps is linear (check additivity/homogeneity pointwise); zero functional is \(\mathbf0\).

**5.08** An isomorphism \(V\to V^*\) requires choosing a basis (sending \(\mathbf{b}_i\mapsto\mathbf{b}^i\)) or an inner product (Riesz, Chapter 7); neither is canonical data of \(V\) alone. Different bases give different identifications.

**5.09** \(\varphi\) vanishing on \(S\) vanishes on combinations (linearity), and conversely span contains \(S\). So annihilators equal.

**5.10** Perpendicularity needs an inner product on \(V\) (Chapter 7); dual basis is defined by \(\mathbf{b}^j(\mathbf{b}_k)=\delta_{jk}\) alone, no metric. With the standard inner product, dual basis vectors do become the reciprocal/perpendicular ones — extra structure.

**5.11** False infinite-dim: for \(V=\mathbb{F}[x]\), \(V^*\) (algebraic dual) has strictly larger dimension (uncountable vs countable basis — stated cardinality argument; see references). Finite-dim equality is Chapter 5's theorem.

**5.12** \(\varphi(x,y)=ax+by\) vanishes on line \(x+2y=0\) iff \((a,b)\parallel(1,2)\): annihilator spanned by \(\boxed{x+2y}\) as functional.

**5.13** \(\psi(u,v)=au+bv\): \((T^*\psi)(x,y)=a(x+y)+b(x-y)=(a+b)x+(a-b)y\): \(T^*(a,b)=\boxed{(a+b,a-b)}\), matrix \(\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) (= [T] here, symmetric coincidence).

**5.14** \(\operatorname{ev}_{\mathbf{b}_j}(\mathbf{b}^k)=\mathbf{b}^k(\mathbf{b}_j)=\delta_{jk}\) by definition of the dual basis, so \(\{\operatorname{ev}_{\mathbf{b}_j}\}\) satisfies the dual-basis property for \(\{\mathbf{b}^j\}\) in \(V^*\); hence it is a basis of \(V^{**}\) (the double dual), corresponding to \(\{\mathbf{b}_j\}\) under the canonical identification \(V\cong V^{**}\) of §5.2. (Note \(\operatorname{ev}_{\mathbf{v}}\in V^{**}\), not \(V^*\): evaluations at points of \(V\) are functionals on functionals.)

**5.15** \(\mathbf{b}^1(1,1)=(1+1)/2=1\); \(\mathbf{b}^1(1,-1)=(1-1)/2=0\). ✓

**5.16** \(\operatorname{ev}_{(3,1)}(\mathbf{b}^1)=\mathbf{b}^1(3,1)=\boxed2\).

**5.17** \(\psi\in\ker T^*\iff\psi\circ T=0\iff\psi|_{\operatorname{im}T}=0\): \((\operatorname{im}T)^\circ=\ker T^*\). Dimension: \(\dim\ker T^*=\dim W^*-\operatorname{rank}T^* = m-\operatorname{rank}T\), matching \(\dim(\operatorname{im}T)^\circ=m-\dim\operatorname{im}T\).

**5.18** \(\mathbf{e}^3\) (dual to \(x^2\) in monomial basis \(\{1,x,x^2\}\)): \(f(1)=0,f(x)=0,f(x^2)=1\).

**5.19** Restriction \(\rho:V^*\to(\operatorname{span}S)^*\), \(\rho(\varphi)=\varphi|_{\operatorname{span}S}\); \(\ker\rho=\{\varphi:\varphi|_{\operatorname{span}S}=0\}=S^\circ\). (Surjective in finite-dim by basis extension — row/column rank content.)

**5.20** Extend \(\{\mathbf{v}\}\) (independent singleton, \(\mathbf{v}\ne\mathbf0\)) to a basis (finite-dim extension theorem); dual functional to \(\mathbf{v}\) in that basis has value 1 at \(\mathbf{v}\): separates. Infinite-dim: algebraic dual is huge; canonical \(V\to V^{**}\) is injective but not surjective (missing functionals on \(V^*\) not given by evaluation) — statement of non-reflexivity, cardinality proof in references.
