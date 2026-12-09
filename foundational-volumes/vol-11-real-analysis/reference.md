# Quick Reference · Glossary and Symbols

## Core definitions

\[
a_n\to L \iff \forall\varepsilon>0\ \exists N\ \forall n\ge N:\ |a_n-L|<\varepsilon.
\]

\[
f\text{ continuous at }x_0 \iff \forall\varepsilon>0\ \exists\delta>0\ \forall x:\ |x-x_0|<\delta\Rightarrow |f(x)-f(x_0)|<\varepsilon.
\]
\(s=\sup S\) iff \(s\) is an upper bound and every smaller number fails to be one. Cauchy: \(\forall\varepsilon>0\ \exists N\ \forall m,n\ge N:\ |a_m-a_n|<\varepsilon\).

## Theorems: proof status

- **Proved here:** algebra of limits; squeeze; monotone convergence (from completeness); Cauchy criterion in \(\mathbb{R}\); Bolzano–Weierstrass (sketched via bisection); comparison, ratio, root, alternating, integral (labelled scope) series tests; continuity of compositions; IVT and EVT (proved from completeness/supremum arguments); Rolle, Lagrange, Cauchy MVT; Taylor with Lagrange remainder (from Cauchy MVT); Darboux integrability criterion; FTC parts 1–2 (continuity hypotheses); uniform limits of continuous functions are continuous; power-series radius (Cauchy–Hadamard stated in limsup form, elementary ratio form proved for the cases used).
- **Stated without proof:** Heine–Borel (proof sketched by bisection in Ch. 7 in one direction); Darboux property of derivatives; L'Hôpital's rule (proof omitted; hypotheses listed); Baire category (named in Ch. 16 only); Weierstrass approximation (named only).

## Key inequalities and rates

Bernstein/Bernoulli \((1+x)^n\ge1+nx\ (x>-1)\); \(1/n\to0\), \(r^n\to0\ (|r|<1)\), \(n/r^n\to0\); geometric sum \(\sum_{k=0}^{n}r^k=(1-r^{n+1})/(1-r)\). MVT: \(|f(b)-f(a)|\le M(b-a)\) if \(|f'|\le M\). Taylor: \(f(x)=P_n(x)+R_n\), \(R_n=f^{(n+1)}(\xi)(x-a)^{n+1}/(n+1)!\). Upper–lower gap: \(U-L\le\varepsilon(b-a)\) characterises Riemann integrability.

## Glossary

- **Supremum / infimum:** least upper / greatest lower bound (may not belong to the set).
- **Limit point:** every neighbourhood contains a point of the set distinct from it.
- **Compact (in \(\mathbb{R}\)):** closed and bounded (Heine–Borel); every open cover has a finite subcover.
- **Uniform continuity:** one \(\delta\) works for all \(x\) in the domain for given \(\varepsilon\).
- **Cauchy sequence:** terms eventually pairwise close; in \(\mathbb{R}\), equivalent to convergent.
- **Absolute convergence:** \(\sum|a_n|\) converges; implies convergence, converse false.
- **Uniform convergence:** \(\sup_x|f_n-f|\to0\); permits termwise continuity/integration under stated hypotheses.

## Symbols

\(\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R}\); \(\sup,\inf\); \(\limsup,\liminf\) (Ch. 5); \(f_n\to f\) pointwise vs uniformly; \(U(f,P),L(f,P)\) upper/lower Darboux sums; \(|I|\) length of interval \(I\).

## Proof-status labels used

- **Proved:** argument in the chapter.
- **Sketched:** key idea given, routine steps left as exercise.
- **Stated without proof:** hypotheses in full; see a reference text for proof.
- **Schematic figure:** shape illustrative, not to scale; caption says so.
