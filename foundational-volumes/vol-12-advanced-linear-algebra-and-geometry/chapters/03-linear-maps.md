# 3. Linear Maps, Matrices as Representations, Rank–Nullity

**Starting point:** Bases and dimension from Chapter 2.

**Destination:** Define linear maps abstractly, compute kernel and image, prove rank–nullity, and understand matrices as coordinate-dependent representations of maps.

## Readiness check

- **3.R1:** Matrix of the map \((x,y)\mapsto(2x-y,x)\) in the standard basis (columns are images of \(e_i\)).
- **3.R2:** Kernel of that map: solve \(2x-y=0,\ x=0\).
- **3.R3:** Image dimension guess from 3.R2 via rank–nullity if domain dimension is 2.

## 3.1 Linear maps

\(T:V\to W\) is **linear** if \(T(\mathbf{u}+\mathbf{v})=T\mathbf{u}+T\mathbf{v}\) and \(T(a\mathbf{u})=aT\mathbf{u}\) for all \(\mathbf{u},\mathbf{v},a\). Equivalent single test: \(T(a\mathbf{u}+b\mathbf{v})=aT\mathbf{u}+bT\mathbf{v}\). Consequences (*proved* from linearity): \(T(\mathbf0)=\mathbf0\); \(T\) is determined by values on a basis (extend by coordinates — the extension formula); linear maps preserve combinations, dependence (images of independent vectors can become dependent if kernel meets their span — kernel is the obstruction).

### Worked example: the shift and differentiation

\(D:\mathbb{F}[x]\to\mathbb{F}[x]\), \(D(p)=p'\). Linear (differentiation rules). Kernel = constants (over \(\mathbb{R}/\mathbb{Q}\); over \(\mathbb{F}_p\), \(x^p\) also differentiates to \(0\) — characteristic matters again). Image = all polynomials (integrate termwise, char \(0\)). On \(\operatorname{span}\{1,x,x^2\}\), \(D\) has matrix (standard monomial basis) with columns \(D(1)=0,D(x)=1,D(x^2)=2x\): \(\begin{pmatrix}0&1&0\\0&0&2\\0&0&0\end{pmatrix}\).

## 3.2 Kernel, image, rank–nullity

\(\ker T=\{\mathbf{v}:T\mathbf{v}=\mathbf0\}\) (subspace, Chapter 1 test via linearity), \(\operatorname{im}T=\{T\mathbf{v}\}\) (subspace). \(T\) injective iff \(\ker T=\{\mathbf0\}\) (*proved*: \(T\mathbf{u}=T\mathbf{v}\Rightarrow T(\mathbf{u}-\mathbf{v})=\mathbf0\)).

**Rank–nullity theorem.** *For \(T:V\to W\) with \(\dim V=n\) finite: \(\dim\ker T+\dim\operatorname{im}T=n\).* (*Proof (sketched, standard): extend a basis of \(\ker T\) to a basis of \(V\); images of the extension vectors form a basis of \(\operatorname{im}T\) (spanning by linearity, independent because a relation would lift to a kernel vector in the span of the complement — the one step we label as the proof's core; full details in references.*) Surjective onto \(W\) iff \(\operatorname{im}T=W\); injective iff nullity \(0\), then \(\dim\operatorname{im}T=n\) (isomorphism onto image).

:::figure kernel-image
A linear map \(T:\mathbb{R}^3\to\mathbb{R}^2\) pictured schematically (ellipse = image plane \(\mathbb{R}^2\)): the kernel line \(\ker T\) (through the origin, \(\dim\ker=1\)) collapses to \(\mathbf0\); complementary directions map onto the image plane. Dimensions: \(\dim\ker=1,\ \dim\operatorname{im}=2,\ 1+2=3=n\) (rank–nullity). Fibres \(T^{-1}(\mathbf{w})\) are translates of \(\ker T\) (Figure 3.2).
:::

:::figure fibres-projection
Fibres of the projection \(T(x,y,z)=(x,y)\) (§3.2): vertical lines over points of the plane — translates of \(\ker T\) (the \(z\)-axis, highlighted). All points on a fibre share an image; moving along the kernel changes nothing. Rank–nullity \(1+2=3\) drawn.
:::

### Worked example: projection

\(T(x,y,z)=(x,y)\) from \(\mathbb{R}^3\) to \(\mathbb{R}^2\): \(\ker=\{(0,0,z)\}\) (nullity 1), \(\operatorname{im}=\mathbb{R}^2\) (rank 2): \(1+2=3\). Fibres are vertical lines — the dashed translates in the figure.

## 3.3 Matrices as representations; change of basis preview

Fix bases \(\mathcal{B}\) of \(V\), \(\mathcal{C}\) of \(W\). The **matrix** \([T]_{\mathcal{B}}^{\mathcal{C}}\) has columns = coordinates (in \(\mathcal{C}\)) of \(T(\mathbf{b}_j)\). Then \([T\mathbf{v}]_{\mathcal{C}}=[T]_{\mathcal{B}}^{\mathcal{C}}[\mathbf{v}]_{\mathcal{B}}\) (*proved* by linearity from the basis expansion). Same map, different bases \(\Rightarrow\) different matrices, related by change-of-basis matrices (Chapter 4): \([T]_{\mathcal{B}'}^{\mathcal{C}'}=P_{\mathcal{C}'\leftarrow\mathcal{C}}[T]_{\mathcal{B}}^{\mathcal{C}}P_{\mathcal{B}\leftarrow\mathcal{B}'}\) (equivalently \(P_{\mathcal{C}'\leftarrow\mathcal{C}}[T]_{\mathcal{B}}^{\mathcal{C}}P_{\mathcal{B}'\leftarrow\mathcal{B}}^{-1}\)) — formula stated here, derived in Chapter 4. Direction check: converting domain coordinates \(\mathcal{B}'\to\mathcal{B}\) uses \(P_{\mathcal{B}\leftarrow\mathcal{B}'}\); converting codomain coordinates \(\mathcal{C}\to\mathcal{C}'\) uses \(P_{\mathcal{C}'\leftarrow\mathcal{C}}\) (no inverse). Matrix multiplication corresponds to composition (in matching bases); transpose, rank (dimension computations: \(\operatorname{rank}=\dim\operatorname{im}\), \(\operatorname{nullity}=\dim\ker\) for the associated \(\mathbb{F}^n\to\mathbb{F}^m\) map) complete the bridge to Volume 5's computational practice.

Common mistakes: (i) testing linearity on products (\(T(\mathbf{u}\mathbf{v})\)) — products of vectors are meaningless here; (ii) assuming injective \(\Leftrightarrow\) surjective in infinite dimensions (shift, Chapter 2); (iii) reading a matrix's columns in the wrong basis order.

### Guided practice

- **3.G1:** Kernel/image/rank of \(T(x,y)=(x+y,x-y)\).
- **3.G2:** Matrix of differentiation \(D\) on \(\operatorname{span}\{1,x,x^2\}\) (see §3.1) — row/column convention check: first column?

## Chapter summary

Linear maps preserve combinations; they are fixed by basis values. Kernel and image are subspaces linked by rank–nullity (proof core labelled): injective \(\Leftrightarrow\) trivial kernel, surjective \(\Leftrightarrow\) full-rank image. Matrices represent maps relative to chosen bases — the map is basis-free, its matrix is not (Chapter 4 quantifies the change).

## Independent exercises

### A. Fluency

- **3.01:** \(T(x,y)=(x,0)\): kernel, image, dimensions.
- **3.02:** Linear? \(T(x)=x^2\) on \(\mathbb{R}\) (as \(\mathbb{R}\to\mathbb{R}\)): test \(T(1+1)\).
- **3.03:** Rank–nullity for \(T:\mathbb{R}^3\to\mathbb{R}^3\) with nullity 1: rank?
- **3.04:** \(D(1),D(x),D(x^2)\) values.
- **3.05:** Matrix \([T]\) for \(T(e_1)=(1,2),T(e_2)=(3,4)\) in standard bases.
- **3.06:** Is \(T(\mathbf{v})=\mathbf{v}+\mathbf{v}_0\) (\(\mathbf{v}_0\ne\mathbf0\) fixed) linear? Test \(T(\mathbf0)\).

### B. Understanding

- **3.07:** Why does a basis determine a linear map (extension formula)?
- **3.08:** Prove \(T\) injective iff \(\ker T=\{\mathbf0\}\) (one line each direction).
- **3.09:** Why can injective fail to imply surjective only in infinite dimensions (rank–nullity contrapositive)?

### C. Checks and counterexamples

- **3.10:** Claim: " \(T(x,y)=(x^2,y)\) is linear." Refute by additivity test.
- **3.11:** Claim: "Kernel trivial implies \(T\) is an isomorphism \(V\to W\) (same codomain)." Missing dimension condition?

### D. Applications

- **3.12:** Rotation by \(90^\circ\) in \(\mathbb{R}^2\): matrix, kernel, rank.
- **3.13:** Evaluation map \(\operatorname{ev}_1:\operatorname{span}\{1,x,x^2\}\to\mathbb{R}\), \(p\mapsto p(1)\): linear? kernel dimension (rank–nullity, domain dim 3, image 1-dim \(\mathbb{R}\) if nonzero)?
- **3.14:** Trace map on \(2\times2\) matrices \(A\mapsto\operatorname{tr}A\): linear by formula; kernel = trace-zero matrices, dimension 3 (basis exhibit).

### E. Transfer and review

- **3.15:** \(T(x,y,z)=(x+z,y+z,z)\): matrix, kernel dim by solving.
- **3.16:** Composition: \([S\circ T]=[S][T]\) in standard bases — verify with \(T(x,y)=(y,x)\), \(S(x,y)=(x+y,0)\) by acting on \((1,2)\).
- **3.17:** Fibres: \(T(x,y)=(x+y)\): level sets are lines parallel to \(\ker\) (direction \((1,-1)\)) — state.
- **3.18:** \(T\) injective on finite-dim \(V\) with \(\dim W=\dim V\): conclude bijective (rank–nullity).
- **3.19:** Matrix of identity in any basis pair (same basis both sides): identity matrix, why?

### F. Optional challenge

- **3.20:** Shift \(S\) on \(\mathbb{F}[x]\): injective (kernel \(0\): \(xp=0\Rightarrow p=0\)), not surjective (\(1\notin\operatorname{im}\)). Explain precisely which finite-dimensional theorem fails and why rank–nullity's proof breaks (no finite basis to extend).

<!-- SOLUTIONS -->

**3.R1** \(T(e_1)=(2,1)\), \(T(e_2)=(-1,0)\): \(\boxed{\begin{pmatrix}2&-1\\1&0\end{pmatrix}}\) (columns).

**3.R2** \(x=0\) and \(-y=0\): kernel \(\boxed{\{\mathbf0\}}\).

**3.R3** Rank \(=\boxed2\) (nullity 0).

**3.G1** \(\ker=\{\mathbf0\}\) (\(x+y=x-y=0\Rightarrow x=y=0\)); image \(\mathbb{R}^2\) (e.g. \((1,1)=T(1,0)\), \((1,-1)=T(0,1)\)); rank \(\boxed2\), nullity \(0\).

**3.G2** Columns \(D(1)=\mathbf0,D(x)=1,D(x^2)=2x\): first column \(\boxed{\mathbf0}\), matrix as in §3.1.

**3.01** Ker \(=\{(0,y)\}\) dim 1; image \(=\{(x,0)\}\) dim 1; \(1+1=2\).

**3.02** No: \(T(1+1)=4\ne T(1)+T(1)=2\).

**3.03** Rank \(=3-1=\boxed2\).

**3.04** \(\boxed{0,1,2x}\).

**3.05** \(\boxed{\begin{pmatrix}1&3\\2&4\end{pmatrix}}\).

**3.06** No: \(T(\mathbf0)=\mathbf{v}_0\ne\mathbf0\) (linear maps fix \(\mathbf0\)).

**3.07** \(\mathbf{v}=\sum a_i\mathbf{b}_i\Rightarrow T\mathbf{v}=\sum a_iT\mathbf{b}_i\) forced by linearity; prescribed basis values therefore determine \(T\) everywhere (existence: this formula defines a linear map — check by combinations).

**3.08** (\(\Rightarrow\)) \(T\mathbf{v}=\mathbf0=T\mathbf0\Rightarrow\mathbf{v}=\mathbf0\) by injectivity. (\(\Leftarrow\)) \(T\mathbf{u}=T\mathbf{v}\Rightarrow T(\mathbf{u}-\mathbf{v})=\mathbf0\in\ker\Rightarrow\mathbf{u}=\mathbf{v}\).

**3.09** Finite-dim: injective \(\Rightarrow\) nullity 0 \(\Rightarrow\) rank \(=n=\dim V\); if also \(\dim W=n\), image is \(n\)-dim subspace of \(W\), hence \(W\): surjective. Infinite-dim rank–nullity unavailable; shift is the counterexample.

**3.10** \(T((1,0)+(0,1))=T(1,1)=(1,1)\); \(T(1,0)+T(0,1)=(1,0)+(0,1)=(1,1)\) — that pair passes; use \(T((1,0)+(1,0))=T(2,0)=(4,0)\ne(1,0)+(1,0)=(2,0)\). Nonlinear.

**3.11** Need \(\dim V=\dim W\) (and finite): e.g. inclusion \(\mathbb{R}^1\hookrightarrow\mathbb{R}^2\), \(a\mapsto(a,0)\) is injective with trivial kernel but not surjective onto \(\mathbb{R}^2\).

**3.12** \(R(x,y)=(-y,x)\); matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\); kernel \(\{\mathbf0\}\), rank \(\boxed2\) (isomorphism).

**3.13** Linear (evaluation respects sums/scalars pointwise). Nonzero (\(p=1\mapsto1\)): image \(\mathbb{R}\) rank 1, nullity \(3-1=\boxed2\) (e.g. \(1-x,\ x-x^2\)? Basis of kernel: \(x-1,\ x^2-1\) both vanish at 1 — independent, dim ≥2, equality by rank–nullity).

**3.14** \(\operatorname{tr}(aA+bB)=a\operatorname{tr}A+b\operatorname{tr}B\) (diagonal linearity). Kernel dim: \(4-1=3\) (rank–nullity; trace map onto \(\mathbb{R}\) via \(E_{11}\)); basis e.g. \(E_{12},E_{21},E_{11}-E_{22}\).

**3.15** Matrix \(\begin{pmatrix}1&0&1\\0&1&1\\0&0&1\end{pmatrix}\); kernel: \(z=0\), \(x+z=0\), \(y+z=0\Rightarrow x=y=z=0\): nullity 0, rank \(\boxed3\) (invertible triangular).

**3.16** \(T(1,2)=(2,1)\); \(S(2,1)=(3,0)\). Matrices: \([S]=\begin{pmatrix}1&1\\0&0\end{pmatrix}\), \([T]=\begin{pmatrix}0&1\\1&0\end{pmatrix}\); product \([S][T](1,2)^T=[S](2,1)^T=(3,0)^T\). Matches.

**3.17** Fibres \(x+y=c\) are lines direction \((1,-1)=\ker\) direction (kernel: \(x+y=0\)). Translates of kernel, as theory requires.

**3.18** Injective \(\Rightarrow\) nullity 0 \(\Rightarrow\) rank \(=n\); image \(n\)-dim subspace of \(n\)-dim \(W\) is \(W\) (subspace of equal finite dimension equals ambient — basis extension). Bijective.

**3.19** \(T=I\): columns \(T(\mathbf{b}_j)=\mathbf{b}_j\), coordinates in same basis are \(e_j\): identity matrix.

**3.20** Rank–nullity needs a finite basis to extend and count. In \(\mathbb{F}[x]\), \(\ker S=\{\mathbf0\}\) yet \(\operatorname{im}S=\{p:\text{constant term }0\}\ne\mathbb{F}[x]\): injective \(\not\Rightarrow\) surjective. The proof breaks at "extend kernel basis to a finite basis of \(V\)" — no finite basis exists.
