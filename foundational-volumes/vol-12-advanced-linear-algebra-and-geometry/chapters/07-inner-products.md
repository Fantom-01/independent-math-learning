# 7. Inner Products, Orthogonality, and Gram–Schmidt

**Starting point:** Bilinear forms from Chapter 6; vectors from Volume 5.

**Destination:** Use inner products over \(\mathbb{R}\) and \(\mathbb{C}\) (conjugate symmetry, norms, Cauchy–Schwarz), orthonormal bases, Gram–Schmidt orthonormalisation, and orthogonal projections/complements.

## Readiness check

- **7.R1:** Dot product \((1,2)\cdot(3,-1)\) in \(\mathbb{R}^2\).
- **7.R2:** Norm of \((3,4)\).
- **7.R3:** Is \(\{(1,0),(0,1)\}\) orthonormal for the dot product? (Check norms + pairwise dot.)

## 7.1 Inner products

An **inner product** on \(V\) (over \(\mathbb{R}\), or Hermitian over \(\mathbb{C}\)) satisfies: conjugate-symmetry \(\langle\mathbf{u},\mathbf{v}\rangle=\overline{\langle\mathbf{v},\mathbf{u}\rangle}\); linearity in the **first** argument in this book's convention (mathematics texts vary — stated here, used consistently); \(\langle\mathbf{u},\mathbf{u}\rangle>0\) for \(\mathbf{u}\ne\mathbf0\). Norm \(\|\mathbf{u}\|=\sqrt{\langle\mathbf{u},\mathbf{u}\rangle}\). Standard: \(\langle\mathbf{u},\mathbf{v}\rangle=\sum u_i\overline{v_i}\) on \(\mathbb{C}^n\) (linear first slot), \(\sum u_iv_i\) on \(\mathbb{R}^n\). Function spaces: \(\langle f,g\rangle=\int_a^b f\overline{g}\) (finite intervals / square-integrable — hypotheses matter, §7.3).

**Cauchy–Schwarz** \(|\langle\mathbf{u},\mathbf{v}\rangle|\le\|\mathbf{u}\|\|\mathbf{v}\|\) (*proved*: \(0\le\|\mathbf{u}-t\mathbf{v}\|^2\) optimised over \(t\) (real case; complex case via phase rotation — standard argument sketched: choose \(t\) to make the cross term real negative). Equality iff dependent. **Parallelogram law** \(\|\mathbf{u}+\mathbf{v}\|^2+\|\mathbf{u}-\mathbf{v}\|^2=2\|\mathbf{u}\|^2+2\|\mathbf{v}\|^2\) (*direct expansion*). **Triangle inequality** follows from Cauchy–Schwarz (*proved* there).

### Worked example: complex inner product

\(\mathbf{u}=(1,i),\ \mathbf{v}=(i,1)\) in \(\mathbb{C}^2\) (linear-first convention): \(\langle\mathbf{u},\mathbf{v}\rangle=1\cdot\overline{i}+i\cdot\overline{1}=-i+i=0\): orthogonal despite both coordinates nonzero. \(\|\mathbf{u}\|=\sqrt2=\|\mathbf{v}\|\). Conjugate placement is load-bearing: with the opposite convention the value conjugates; orthogonality (zero) is convention-free, nonzero values are not — always state the convention (this book: linear in first argument).

## 7.2 Orthogonal sets, orthonormal bases, Gram–Schmidt

\(\mathbf{u}\perp\mathbf{v}\) if \(\langle\mathbf{u},\mathbf{v}\rangle=0\). Nonzero mutually orthogonal vectors are independent (*proved*: apply \(\langle\cdot,\mathbf{v}_j\rangle\) to a dependence relation). **Orthonormal basis**: orthonormal and spanning. **Gram–Schmidt** (*algorithm; correctness proved by construction*): from independent \(\mathbf{v}_1,\dots,\mathbf{v}_k\), set \(\mathbf{w}_1=\mathbf{v}_1\), \(\mathbf{w}_j=\mathbf{v}_j-\sum_{i<j}\langle\mathbf{v}_j,\hat{\mathbf{w}}_i\rangle\hat{\mathbf{w}}_i\), \(\hat{\mathbf{w}}_j=\mathbf{w}_j/\|\mathbf{w}_j\|\) (\(\mathbf{w}_j\ne\mathbf0\) by independence — the hypothesis that keeps denominators nonzero). Output orthonormal basis of the same span.

### Worked example: Gram–Schmidt in \(\mathbb{R}^2\)

\(\mathbf{v}_1=(1,1),\ \mathbf{v}_2=(1,0)\): \(\hat{\mathbf{w}}_1=(1/\sqrt2,1/\sqrt2)\); \(\langle\mathbf{v}_2,\hat{\mathbf{w}}_1\rangle=1/\sqrt2\); \(\mathbf{w}_2=(1,0)-\tfrac1{\sqrt2}(\tfrac1{\sqrt2},\tfrac1{\sqrt2})=(\tfrac12,-\tfrac12)\), \(\|\mathbf{w}_2\|=1/\sqrt2\), \(\hat{\mathbf{w}}_2=(1/\sqrt2,-1/\sqrt2)\). Check orthogonal: dot \(=1/2-1/2=0\) ✓.

:::figure gram-schmidt
Gram–Schmidt (§7.2 worked example): \(\mathbf{v}_2=(1,0)\) decomposed into its \(\hat{\mathbf{w}}_1\)-component (projection along \((1,1)/\sqrt2\)) and the perpendicular remainder \(\mathbf{w}_2=(1/2,-1/2)\) (dashed), whose direction is \(\hat{\mathbf{w}}_2\). The right angle at the foot is \(\langle\mathbf{w}_2,\hat{\mathbf{w}}_1\rangle=0\) by construction.
:::

:::figure orthogonal-complement
Decomposition \(\mathbf{v}=\mathbf{w}+\mathbf{w}^\perp\) with \(\mathbf{w}\in W\) (projection, along \(W\)) and \(\mathbf{w}^\perp\in W^\perp\) (perpendicular remainder), right angle at the foot of \(\mathbf{w}^\perp\) on \(W\). Finite-dimensionally \(V=W\oplus W^\perp\) (§7.3) with \(\dim W+\dim W^\perp=\dim V\).
:::

## 7.3 Orthogonal complement and projection

\(S^\perp=\{\mathbf{v}:\langle\mathbf{v},\mathbf{s}\rangle=0\ \forall\mathbf{s}\in S\}\) is a subspace (*closure by linearity of inner product in each slot*). Finite-dimensional: \(V=W\oplus W^\perp\) for any subspace \(W\) (*proved via orthonormal basis of \(W\) extended by Gram–Schmidt*), \(\dim W+\dim W^\perp=\dim V\) (compare annihilator, Chapter 5). **Orthogonal projection** onto \(W\) (orthonormal basis \(\{\mathbf{q}_i\}\)): \(P_W\mathbf{v}=\sum\langle\mathbf{v},\mathbf{q}_i\rangle\mathbf{q}_i\) — basis-independent (*the operator is characterised by \(\mathbf{v}-P_W\mathbf{v}\perp W\); uniqueness by direct sum*).

Boundary warning: in infinite dimensions \(W^\perp\) can be larger than expected / \(W\oplus W^\perp\) algebraic vs closure issues (Hilbert spaces complete the story — *stated; see references*). Function-space inner products \(\int f\overline{g}\) on all continuous functions on \([0,1]\) are fine (inner product space, incomplete norm) — projection formulas via finite orthonormal sets still work; infinite expansions need completeness care.

Common mistakes: (i) conjugate dropped in \(\mathbb{C}^n\); (ii) Gram–Schmidt on dependent input (\(\mathbf{w}_j=\mathbf0\), division by zero — independence hypothesis); (iii) assuming \(W^\perp\) complement in infinite dimensions without closure/completeness hypotheses.

### Guided practice

- **7.G1:** \(\langle(1,i),(i,1)\rangle\) in \(\mathbb{C}^2\) (linear-first) — recompute as in §7.1.
- **7.G2:** Orthonormalise \(\{(2,0),(1,1)\}\) in \(\mathbb{R}^2\) by Gram–Schmidt.

## Chapter summary

Inner products give norms with Cauchy–Schwarz (proved), orthogonality, and projections. Gram–Schmidt turns any independent set into an orthonormal basis of its span (independence is the licence). Finite-dimensionally \(V=W\oplus W^\perp\) with dimension additivity; infinite dimensions demand completeness hypotheses (labelled).

## Independent exercises

### A. Fluency

- **7.01:** \(\|(2,-1,2)\|\) in \(\mathbb{R}^3\).
- **7.02:** \(\langle(1,2),(2,1)\rangle\) real dot.
- **7.03:** \(\|\mathbf{u}-\mathbf{v}\|\) for \(\mathbf{u}=(1,0),\mathbf{v}=(0,1)\).
- **7.04:** Are \((1,1),(1,-1)\) orthogonal in \(\mathbb{R}^2\)? Norms?
- **7.05:** Cauchy–Schwarz equality case for \(\mathbf{u}=(1,1),\mathbf{v}=(2,2)\): values.
- **7.06:** Projection of \((3,4)\) onto \(\operatorname{span}\{(1,0)\}\).

### B. Understanding

- **7.07:** Why do mutually orthogonal nonzero vectors form an independent set (proof)?
- **7.08:** Where does Gram–Schmidt break for dependent input?
- **7.09:** Why state the linear-first vs linear-second convention (complex case)?

### C. Checks and counterexamples

- **7.10:** Claim: " \(\langle\mathbf{u},\mathbf{v}\rangle=0\) in \(\mathbb{C}^n\) (linear-first) iff \(\sum u_i v_i=0\)." Verdict?
- **7.11:** Claim: "Every subspace \(W\) in an inner product space satisfies \(V=W\oplus W^\perp\)." Missing hypothesis?

### D. Applications

- **7.12:** Fourier coefficient: \(\langle f,e_1\rangle\) with \(f(t)=t\) on \([0,2\pi]\), \(e_1(t)=\sin t\) (real inner product \(\int_0^{2\pi}\)): compute \(\int_0^{2\pi} t\sin t\,dt=-2\pi\) (integration by parts).
- **7.13:** Closest point: projection of \((1,2,3)\) onto plane \(z=0\) (span \(e_1,e_2\)).
- **7.14:** Orthonormal basis of \(\operatorname{span}\{(1,1,0),(0,1,1)\}\) via Gram–Schmidt (first vector normalised; second orthogonalised).

### E. Transfer and review

- **7.15:** Parallelogram check: \(\mathbf{u}=(1,0),\mathbf{v}=(0,1)\): LHS/RHS values.
- **7.16:** \(\dim W^\perp\) for \(W=\operatorname{span}\{(1,1)\}\) in \(\mathbb{R}^3\).
- **7.17:** \(\langle(i\mathbf{u}),\mathbf{v}\rangle=i\langle\mathbf{u},\mathbf{v}\rangle\) (linear-first) — verify with \(\mathbf{u}=(1,0),\mathbf{v}=(1,0)\) in \(\mathbb{C}^1\).
- **7.18:** Bessel: coefficients \(|\langle\mathbf{v},\mathbf{q}_1\rangle|^2+|\langle\mathbf{v},\mathbf{q}_2\rangle|^2\le\|\mathbf{v}\|^2\) for orthonormal pair — verify numeric example \(\mathbf{v}=(1,1,1)\), \(\mathbf{q}_1=e_1,\mathbf{q}_2=e_2\).
- **7.19:** Distance from point to subspace = norm of perpendicular component: \((0,0,5)\) to \(z=0\) plane value.

### F. Optional challenge

- **7.20:** Show \(\|\mathbf{u}+\mathbf{v}\|^2-\|\mathbf{u}\|^2-\|\mathbf{v}\|^2=2\operatorname{Re}\langle\mathbf{u},\mathbf{v}\rangle\) (expand; real case \(2\langle\mathbf{u},\mathbf{v}\rangle\) is §7.1's dot formula). Conclude orthogonality \(\iff\) Pythagoras \(\|\mathbf{u}+\mathbf{v}\|^2=\|\mathbf{u}\|^2+\|\mathbf{v}\|^2\) over \(\mathbb{R}\).

<!-- SOLUTIONS -->

**7.R1** \(3-2=\boxed1\).

**7.R2** \(\boxed5\).

**7.R3** Yes: norms \(1,1\), dot \(0\).

**7.G1** \(\langle(1,i),(i,1)\rangle=1\cdot(-i)+i\cdot1=\boxed0\).

**7.G2** \(\hat{\mathbf{w}}_1=(1,0)\); \(\mathbf{w}_2=(1,1)-1\cdot(1,0)=(0,1)\): orthonormal \(\boxed{\{(1,0),(0,1)\}}\) (already orthogonal after step 1).

**7.01** \(\sqrt{4+1+4}=\boxed3\).

**7.02** \(2+2=\boxed4\).

**7.03** \(\|(1,-1)\|=\boxed{\sqrt2}\).

**7.04** Dot \(=1-1=0\): orthogonal; norms \(\boxed{\sqrt2,\sqrt2}\).

**7.05** \(\langle\mathbf{u},\mathbf{v}\rangle=4\); \(\|\mathbf{u}\|\|\mathbf{v}\|=\sqrt2\cdot2\sqrt2=4\): equality (dependent vectors) ✓.

**7.06** \(\langle(3,4),e_1\rangle e_1=\boxed{(3,0)}\).

**7.07** If \(\sum a_i\mathbf{v}_i=\mathbf0\), take inner product with \(\mathbf{v}_j\): \(a_j\|\mathbf{v}_j\|^2=0\Rightarrow a_j=0\) (norms nonzero).

**7.08** \(\mathbf{w}_j=\mathbf0\) for dependent \(\mathbf{v}_j\) (it lies in the previous span), normalisation divides by \(0\).

**7.09** \(\mathbb{C}^n\) with linear-second convention conjugates every nonzero inner product; formulas (adjoints, projections) flip conjugates. Zero/orthogonality and norms are convention-free; coefficients are not.

**7.10** False: linear-first \(\langle\mathbf{u},\mathbf{v}\rangle=\sum u_i\overline{v_i}\); \(\sum u_iv_i\) (no conjugate) is a different (bilinear, not inner product) expression. §7.1 example: second sum \(=1\cdot i+i\cdot1=2i\ne0\) while inner product is \(0\).

**7.11** Finite-dimensionality (or completeness/closure in Hilbert space): in incomplete infinite-dim inner product spaces \(W\oplus W^\perp\) can be proper. Finite-dim proof via Gram–Schmidt (§7.3).

**7.12** \(\int_0^{2\pi}t\sin t\,dt=[-t\cos t+\sin t]_0^{2\pi}=-2\pi\): coefficient \(\boxed{-2\pi}\) (with \(\|e_1\|^2=\pi\) if normalised basis element \(e_1/\sqrt\pi\) is used, coefficient scales accordingly — state normalisation).

**7.13** \(\boxed{(1,2,0)}\) (drop \(z\)-component; residual \((0,0,3)\perp\) plane).

**7.14** \(\hat{\mathbf{w}}_1=(1,1,0)/\sqrt2\); \(\langle(0,1,1),\hat{\mathbf{w}}_1\rangle=1/\sqrt2\); \(\mathbf{w}_2=(0,1,1)-\tfrac12(1,1,0)=(-\tfrac12,\tfrac12,1)\), \(\|\mathbf{w}_2\|=\sqrt{1/4+1/4+1}=\sqrt{3/2}\); \(\hat{\mathbf{w}}_2=\mathbf{w}_2/\sqrt{3/2}\).

**7.15** LHS \(\|(1,1)\|^2+\|(1,-1)\|^2=2+2=4\); RHS \(2(1)+2(1)=4\) ✓.

**7.16** \(\dim W=1\), ambient 3: \(\dim W^\perp=\boxed2\) (plane \(x+y=0\)).

**7.17** LHS \(\langle i\cdot1,1\rangle=i\); RHS \(i\langle1,1\rangle=i\) ✓ (linear-first).

**7.18** Coeffs \(1,1\): squares sum \(2\le\|\mathbf{v}\|^2=3\) ✓ (Bessel; equality iff \(\mathbf{v}\) in their span).

**7.19** \(\boxed5\) (perpendicular component \((0,0,5)\)).

**7.20** Expand: \(\|\mathbf{u}+\mathbf{v}\|^2=\langle\mathbf{u}+\mathbf{v},\mathbf{u}+\mathbf{v}\rangle=\|\mathbf{u}\|^2+\|\mathbf{v}\|^2+\langle\mathbf{u},\mathbf{v}\rangle+\langle\mathbf{v},\mathbf{u}\rangle\) and conjugate symmetry gives \(2\operatorname{Re}\langle\mathbf{u},\mathbf{v}\rangle\). Over \(\mathbb{R}\) this is \(2\langle\mathbf{u},\mathbf{v}\rangle\), zero iff orthogonal: Pythagoras equivalence.
