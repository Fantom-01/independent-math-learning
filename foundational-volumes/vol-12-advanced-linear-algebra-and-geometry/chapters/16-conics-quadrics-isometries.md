# 16. Conics, Quadrics, Isometries, and Applications

**Starting point:** Quadratic forms and signature (Chapter 6); affine/projective geometry (Chapter 15).

**Destination:** Classify conics and quadrics by completing squares/signature, classify plane isometries by fixed points/determinant, and assemble SVD/PCA as applications of the spectral theorem.

## Readiness check

- **16.R1:** Complete the square: \(x^2+2x\) as \((x+1)^2-1\)?
- **16.R2:** Matrix \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) (rotation \(90^\circ\)): determinant? Fixed nonzero vectors?
- **16.R3:** Eigenvalues of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\) (Chapter 9: 1, 3).

## 16.1 Conics by signature and completing squares

A **conic** is \(Q(x,y)+L(x,y)+c=0\) (\(Q\) quadratic homogeneous part). Over \(\mathbb{R}\), completing squares (congruence, Chapter 6) + translation classifies: definite \(Q\) (signature \((2,0)\) or \((0,2)\)): ellipse (or point/empty by constant); indefinite \((1,1)\): hyperbola (or two lines, degenerate); degenerate \(Q\) (rank 1): parabola or pair of lines/empty. Projective closure (Chapter 15) unifies: parabola meets line at infinity in one (double) point, ellipse in none (real), hyperbola in two.

### Worked example: \(x^2+4xy+5y^2=5\)

\(Q=(x+2y)^2+y^2\) (Exercise 6.15): definite. Translate \(u=x+2y\): \(u^2+y^2=5\): circle radius \(\sqrt5\) in \((u,y)\)-coordinates (ellipse in \((x,y)\) — congruence distorts Euclidean shape; signature classifies affine type, metric type needs eigenvalues §16.3).

## 16.2 Quadrics in \(\mathbb{R}^3\)

Similarly \(Q(x,y,z)+L+c=0\) with \(Q\) ternary. Classification needs the signature of \(Q\), its rank, and the sign/value of the constant after completing squares and normalising it to \(+1\), \(-1\), or \(0\) on the right-hand side: e.g. signature \((2,1)\) with right-hand side \(+1\) is a hyperboloid of one sheet, while the same \(Q\) with right-hand side \(-1\) is a hyperboloid of two sheets (multiplication by \(-1\) swaps \((p,q)\) and flips the constant sign, so the pair (signature, constant sign) is the invariant data). Rank \(2\) with indefinite signature gives hyperbolic/elliptic paraboloids or cylinders by the constant; rank \(<3\) gives cylinders/paraboloids ( \(Q\) independent of a direction after rotation — *stated classification via congruence + translation, proof by successive completing squares, sketched*). Volume 10 Chapter 2's quadric pictures are the metric (eigenvalue) refinements of these affine types.

### Worked example: \(x^2+y^2-z^2=1\)

Already diagonal: signature \((2,1)\): hyperboloid of one sheet (Volume 10 §2.3). \(x^2+y^2-z^2=-1\): multiply \(-1\): \(z^2-x^2-y^2=1\): two sheets (signature of \(Q\) still \((2,1)\) — constant side matters: classification needs \((Q\text{-signature}, \text{sign of constant after completion})\); stated).

:::figure conic-types
Conics by quadratic signature (three pictured): ellipse \(x^2/a^2+y^2/b^2=1\) (definite, bounded), hyperbola \(x^2/a^2-y^2/b^2=1\) (indefinite, two branches), parabola \(y=x^2\) (degenerate \(Q=y^2\) rank 1 after completion). The degenerate pair of lines \(x^2-y^2=0\) (indefinite, constant 0) is not pictured. Completing squares moves between these normal forms affinely; Euclidean congruence (rotations) preserves the drawn shapes' angles.
:::

:::figure isometry-types
Plane isometries (§16.3): translation (no fixed points), rotation (one centre), reflection (fixed line), glide reflection (no fixed points, mirror line dashed — \(T(x,y)=(x+1,-y)\) of the worked example). Determinant of the linear part (+1 rotations/translations, −1 reflections/glides) plus fixed-point sets separate the four types.
:::

## 16.3 Isometries of the plane (and space)

An **isometry** preserves distances: \(T(\mathbf{x})=Q\mathbf{x}+\mathbf{b}\) with \(Q\) orthogonal (\(Q^{\mathsf{T}}Q=I\), Chapters 7–8: unitary/orthogonal maps).

**Plane classification (stated with fixed-point proof ideas).** Orientation-preserving (\(\det Q=1\)): rotation (incl. identity) — a nontrivial rotation has exactly one fixed point (solve \((Q-I)\mathbf{x}=-\mathbf{b}\): \(Q-I\) is invertible when the rotation angle is nonzero, since eigenvalue 1 is absent), or translation (no fixed points: corresponds to \(Q=I,\mathbf{b}\ne\mathbf0\)). Orientation-reversing (\(\det Q=-1\)): reflection across a line (fixed line) or glide reflection (reflection + slide along mirror: no fixed points). (*Proof status: stated without proof here beyond the fixed-point equations displayed; classification of orthogonal \(2\times2\) matrices (rotation/reflection forms) makes it a computation — sketched: \(Q\) orthogonal \(2\times2\) is rotation or reflection by columns orthonormal (Volume 5).*) In \(\mathbb{R}^3\) (Chasles): rotation about an axis, translation, screw motion (rotation + translation along the axis), reflection, glide reflection, and rotatory reflection (rotation composed with reflection in a perpendicular plane; orientation-reversing, \(\det Q=-1\), with no fixed points unless it reduces to a reflection) — *stated*.

### Worked example: recognising a glide

\(T(x,y)=(x+1,-y)\): linear part \(\operatorname{diag}(1,-1)\) (reflection across \(x\)-axis) plus translation \((1,0)\) along the mirror: glide reflection. Fixed points: \(x+1=x\) impossible: none. Determinant \(-1\): orientation-reversing ✓ classification by recipe.

## 16.4 Applications: SVD and PCA (spectral consequences)

**Singular value decomposition (stated).** *Any real \(m\times n\) matrix \(A\) factors \(A=U\Sigma V^{\mathsf{T}}\) (\(U,V\) orthogonal, \(\Sigma\) diagonal nonnegative-sorted singular values).* Proof engine: spectral theorem (Chapter 11) applied to \(A^{\mathsf{T}}A\) and \(AA^{\mathsf{T}}\) (*stated without proof here; the eigenbasis assembly is standard, see references*). Singular values are \(\sqrt{\text{eigenvalues of }A^{\mathsf{T}}A}\). **PCA:** covariance \(C=\frac1N X^{\mathsf{T}}X\) symmetric PSD: eigenvectors = principal axes, eigenvalues = variances (Chapter 11 §11.3 inertia: PSD \(\iff\) all eigenvalues \(\ge0\) for symmetric). Least squares (Chapter 8) via SVD: \(\Sigma^+\) pseudoinverse (*named*).

### Worked example: SVD of a diagonal matrix

\(A=\operatorname{diag}(3,-1)\): singular values \(3,1\); \(A=U\Sigma V^{\mathsf{T}}\) with \(\Sigma=\operatorname{diag}(3,1)\), \(U=I\), \(V=\operatorname{diag}(1,-1)\) (flipping sign column): \(U\Sigma V^{\mathsf{T}}=\operatorname{diag}(3,1)\operatorname{diag}(1,-1)=\operatorname{diag}(3,-1)=A\) ✓ (signs absorbed into orthogonal factors — singular values are nonnegative by definition).

Common mistakes: (i) affine vs Euclidean classification conflated (circle \(u^2+y^2=5\) example: affine circle, Euclidean ellipse in xy — metric needs orthogonalising the completing-square change); (ii) isometry = orthogonal linear part forgotten translation freedom; (iii) singular values = eigenvalues of \(A\) (only for normal \(A\) do they coincide up to absolute value).

### Guided practice

- **16.G1:** Classify conic \(x^2-y^2=1\) by signature.
- **16.G2:** Is \(T(x,y)=(-x+2,y)\) an isometry? Type? (Reflection across vertical line \(x=1\) part... linear diag(-1,1), det -1: reflection.)

## Chapter summary

Conics/quadrics classify affinely by quadratic-form signature plus constant after completing squares (method sketched, classification stated with examples): definite/indefinite/degenerate trichotomy, refined metrically by eigenvalues. Plane isometries \(Q\mathbf{x}+\mathbf{b}\) (\(Q\) orthogonal) classify as translations, rotations, reflections, glides by determinant/fixed points (stated). SVD/PCA are spectral-theorem corollaries (stated): \(A^{\mathsf{T}}A\) eigenvectors give principal axes and singular values.

## Independent exercises

### A. Fluency

- **16.01:** Signature of \(Q\) in \(x^2+y^2=4\) (conic type).
- **16.02:** Type of \(x^2-y^2=1\).
- **16.03:** \(\det\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) and isometry type (rotation angle).
- **16.04:** Fixed points of \(T(x,y)=(x+1,y)\) (translation).
- **16.05:** Singular values of \(\operatorname{diag}(3,-1)\) (sorted).
- **16.06:** \(Q=x^2+y^2+z^2\) signature in \(\mathbb{R}^3\).

### B. Understanding

- **16.07:** Why does signature alone not finish conic classification (constant term)?
- **16.08:** How are isometries detected from \((Q,\mathbf{b})\) (det + fixed points)?
- **16.09:** Why are singular values nonnegative (definition via \(A^{\mathsf{T}}A\) eigenvalues)?

### C. Checks and counterexamples

- **16.10:** Claim: " \(x^2+2xy+y^2=1\) is an ellipse." Verdict by completing square \((x+y)^2=1\).
- **16.11:** Claim: "Every orientation-reversing isometry is a reflection." Refute (glide).

### D. Applications

- **16.12:** Ellipsoid \(4x^2+y^2+4z^2=16\) quadric type + axes (Volume 10 recall).
- **16.13:** \(T(x,y)=(y,x)\) isometry type (reflection across \(y=x\): fixed line \(y=x\), det \(-1\)).
- **16.14:** PCA: covariance \(\operatorname{diag}(3,1)\): principal axis \(e_1\), variance \(3\).

### E. Transfer and review

- **16.15:** Complete square \(x^2+2xy+2y^2=2\) classification ((x+y)²+y²=2 ellipse-type).
- **16.16:** Rotation isometry fixed point: \(R_{90}\mathbf{x}+\mathbf{b}\) with \(\mathbf{b}=(1,0)\): solve \((R-I)\mathbf{x}=-\mathbf{b}\) for centre (compute: \(-x-y=-1,\ x-y=0\Rightarrow x=y=1/2\): centre \((1/2,1/2)\)).
- **16.17:** Hyperboloid \(x^2+y^2-z^2=1\) vs \(=-1\): sheet count difference (stated §16.2).
- **16.18:** Parabola as degenerate conic: homogenise \(y=x^2\) and find its point(s) at infinity (\(Z=0\)) and the contact multiplicity — state them.
- **16.19:** Orthogonal \(2\times2\) classification: columns orthonormal \(\Rightarrow\) rotation or reflection form (state).

### F. Optional challenge

- **16.20:** Screw motion preview (\(\mathbb{R}^3\), stated): rotation about \(z\)-axis + translation along axis has no fixed points and is not a pure rotation/translation — identify from \((Q,\mathbf{b})\): \(Q\) rotation about \(z\), \(\mathbf{b}\parallel\) axis nonzero. Why is this not conjugate (affinely) to a rotation? (Fixed-point set empty invariant under conjugacy.)

<!-- SOLUTIONS -->

**16.R1** \(\boxed{(x+1)^2-1}\).

**16.R2** \(\det=1\); no nonzero fixed vectors (\(R\mathbf{v}=\mathbf{v}\Rightarrow\mathbf{v}=\mathbf0\) for \(90^\circ\) rotation: \(( -y,x)=(x,y)\Rightarrow x=y=0\)).

**16.R3** \(\boxed{3,1}\).

**16.G1** \(Q=x^2-y^2\) signature \((1,1)\): \(\boxed{\text{hyperbola (indefinite)}}\).

**16.G2** Linear part \(\operatorname{diag}(-1,1)\) orthogonal, det \(-1\): \(\boxed{\text{reflection across }x=1}\) (fixed line \(x=1\): \(-1+2=1\) ✓).

**16.01** \((2,0)\) definite: \(\boxed{\text{ellipse (circle radius 2)}}\).

**16.02** \((1,1)\): \(\boxed{\text{hyperbola}}\).

**16.03** \(\det=1\): rotation by \(\boxed{90^\circ}\).

**16.04** None: \(x+1=x\) impossible: \(\boxed{\text{translation, no fixed points}}\).

**16.05** \(\boxed{3,1}\) (sorted descending, §16.4 worked example).

**16.06** \(\boxed{(3,0)}\) positive definite.

**16.07** Constant after completion decides empty/point/degenerate vs genuine curve and sheet counts: \(Q=1\) vs \(Q=-1\) vs \(Q=0\) with same signature give different real loci (§16.2 hyperboloids).

**16.08** \(\det Q\): orientation; fixed points solve \((Q-I)\mathbf{x}+\mathbf{b}=\mathbf0\): none/one point/line distinguishes translation/glide, rotation, reflection (plane list §16.3).

**16.09** Singular values defined as \(\sqrt{\lambda_i(A^{\mathsf{T}}A)}\); \(A^{\mathsf{T}}A\) symmetric PSD (eigenvalues \(\ge0\) by \(\mathbf{v}^{\mathsf{T}}A^{\mathsf{T}}A\mathbf{v}=\|A\mathbf{v}\|^2\ge0\) + spectral theorem): square roots real nonnegative.

**16.10** False: \((x+y)^2=1\) is two parallel lines \(x+y=\pm1\) (degenerate rank-1 \(Q\)), not ellipse. Signature \((1,0,1)\) + constant.

**16.11** False: glide \(T(x,y)=(x+1,-y)\) (§16.3): orientation-reversing, no fixed points, not a reflection.

**16.12** Divide 16: \(x^2/4+y^2/16+z^2/4=1\): ellipsoid semi-axes \(\boxed{2,4,2}\) (Volume 10 §2.3).

**16.13** Reflection across line \(y=x\): fixed points \((t,t)\), \(\det\begin{pmatrix}0&1\\1&0\end{pmatrix}=-1\).

**16.14** Principal axis \(e_1\) (largest eigenvalue 3): variance \(\boxed3\) along \(x\); second axis \(e_2\) variance 1.

**16.15** \((x+y)^2+y^2=2\): definite \(Q\) (signature (2,0)), ellipse-type (affine circle in \((u,y)\) coords).

**16.16** \(R_{90}(x,y)=(-y,x)\); \((-y+1,x)=(x,y)\Rightarrow -y+1=x,\ x=y\): \(x=y=1/2\): centre \(\boxed{(1/2,1/2)}\) (rotation centre, unique fixed point).

**16.17** \(=1\): one sheet (connected waist); \(=-1\): two sheets (separated by gap at \(z=0\) — traces empty for \(|z|<1\)). Same \(Q\) signature, constant sign decides (§16.2).

**16.18** Parabola \(y=x^2\): homogenise with \(x=X/Z,\ y=Y/Z\) to get \(YZ=X^2\) in \([X:Y:Z]\). At infinity \(Z=0\): \(X^2=0\Rightarrow X=0\), giving the single point \([0:1:0]\) (vertical direction), with double contact — the parabola is tangent to the line at infinity there (stated).

**16.19** Orthonormal columns \(\mathbf{q}_1,\mathbf{q}_2\) in \(\mathbb{R}^2\): \(\mathbf{q}_2=\pm\) rotate90\((\mathbf{q}_1)\): \(+\) gives rotation matrix (\(\det1\)), \(-\) gives reflection (\(\det-1\)) — \(2\times2\) orthogonal classification (Volume 5 computation).

**16.20** Screw: \(Q\) = rotation about \(z\) (eigenvalue 1 along axis), \(\mathbf{b}=c\hat{\mathbf{z}}\), \(c\ne0\): fixed point needs \((Q-I)\mathbf{x}=-\mathbf{b}\): \(z\)-component \(0=-c\) impossible: no fixed points. Conjugacy (change of coordinates) preserves existence of fixed points (bijection transports fixed sets), so screw \(\not\sim\) rotation (which has fixed axis) nor translation (\(Q=I\) differs: conjugacy preserves linear part conjugacy class). Stated Chasles classification §16.3.
