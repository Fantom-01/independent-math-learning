# 12. Taylor's Theorem with Remainder

**Starting point:** Cauchy MVT (Ch. 11).

**Destination:** Prove Taylor's theorem with Lagrange remainder from Cauchy MVT, and use it for estimates with explicit error control.

## Readiness check

- **12.R1:** Write the degree-\(n\) Taylor polynomial of \(f\) at \(a\).
- **12.R2:** For \(e^x\) at \(0\), degree \(2\) polynomial is?
- **12.R3:** What does \(R_n=O((x-a)^{n+1})\) mean as \(x\to a\)?

## 12.1 Statement and proof (proved)

**Taylor's theorem.** Let \(f\) be \(n\) times differentiable on an interval \(I\) containing \(a,x\), with \(f^{(n+1)}\) existing on the interior segment. Then

\[
f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k+R_n,\qquad
R_n=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}
\]
for some \(\xi\) strictly between \(a\) and \(x\) (Lagrange remainder).

*Proof (sketched induction via Cauchy MVT, main steps).* Define \(R_n(x)\) as \(f(x)-P_n(x)\). Fix \(x\); auxiliary \(F(t)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(t)}{k!}(x-t)^k\), \(G(t)=(x-t)^{n+1}\). \(F(x)=0\); \(F(a)=R_n(x)\); \(G(x)=0\), \(G(a)=(x-a)^{n+1}\). Cauchy MVT: \(F'(\xi)/G'(\xi)=F(a)/G(a)\) form gives \(F'(t)=-\frac{f^{(n+1)}(t)}{n!}(x-t)^n\) (telescoping derivatives), \(G'(t)=-(n+1)(x-t)^n\); substitute: \(R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}\). Telescoping computation shown; interval hypotheses (continuity/differentiability of \(F,G\) on \([a,x]\)) must be checked — flagged as the routine-but-essential step. **Proof level: sketched with computations given.**

:::figure taylor-approximations
\(e^x\) (black) with degree-2 Taylor \(1+x+x^2/2\) (dashed, diverges from \(e^x\) for \(|x|\) large) and degree-4 (amber, tracks on a wider interval). Theorem quantifies the gap via \(e^\xi x^{5}/5!\).
:::

## 12.2 Uses and limits

Remainder bounds require bounding \(f^{(n+1)}\) on the segment: \(|R_n|\le\frac{M_{n+1}}{(n+1)!}|x-a|^{n+1}\). Analyticity (remainder \(\to0\) for fixed \(x\) as \(n\to\infty\)) is a separate question (Ch. 16 power series); Taylor polynomial \(\ne\) series sum without that check. Classic caution: \(f(x)=e^{-1/x^2}\) (\(f(0)=0\)) has all derivatives \(0\) at \(0\) yet \(f\not\equiv0\) (**stated example**; derivative computations omitted — flagged).

### Boundary cases and a second worked example

**Second worked example (choosing degree by remainder).** Approximate \(\ln(1.2)\) to guaranteed error \(<10^{-4}\) using degree \(n\) at \(0\), \(x=0.2\): \(R_n=\frac{(-1)^n}{n+1}\frac{x^{n+1}}{(1+\xi)^{n+1}}\)-form via \(f^{(n+1)}(\xi)=(-1)^n n!/(1+\xi)^{n+1}\), so \(|R_n|\le x^{n+1}/(n+1)\) (since \((1+\xi)^{-(n+1)}\le1\)). Need \(0.2^{\,n+1}/(n+1)<10^{-4}\): \(n+1=4\): \(0.0016/4=4\times10^{-4}\) too big; \(n+1=5\): \(0.00032/5=6.4\times10^{-5}\) works. Degree \(4\) suffices by this bound (alternating refinements could sharpen, **stated**).

**Boundary cases.** (i) Remainder at endpoint \(x\) where \(f^{(n+1)}\) blows up (e.g. \(\ln(1+x)\) at \(x=-1\) side): theorem requires differentiability on segment including approach to endpoint. (ii) \(x=a\): \(R_n=0\) trivially; \(\xi\) degenerate — statement is for \(x\ne a\). (iii) Large \(|x-a|\): Taylor polynomial is a local object; degree \(4\) for \(e^x\) at \(x=10\) is useless (Fig. 12.1 divergence). (iv) \(C^\infty\) non-analytic \(e^{-1/x^2}\) (**stated**): all Taylor polynomials \(0\) at \(0\), function nonzero — Taylor data need not determine \(f\) without analyticity (Ch. 16).

### Guided practice

- **12.G1:** Taylor-expand \(\sin x\) at \(0\) to degree \(3\) with remainder form.
- **12.G2:** Bound \(|\,e^{0.1}-(1+0.1+0.1^2/2)\,|\) using \(|R_2|\le e^{0.1}(0.1)^3/6\) numerically.

## Chapter summary

Taylor with Lagrange remainder is proved (sketch + telescoping computation) from Cauchy MVT — no circular appeal to series. Always bound the \((n+1)\)-st derivative on the whole segment; polynomial approximation without remainder control is numerology.

## Independent exercises

### A. Fluency

- **12.01:** Degree-1 Taylor of \(\ln(1+x)\) at \(0\) with \(R_1\) exact form via \(\xi\).
- **12.02:** \(e^x\) degree-3 at \(0\): polynomial and \(R_3\).
- **12.03:** \(\cos x\) degree-2 at \(0\) with remainder.
- **12.04:** Bound \(|\sqrt{1.01}-1.005|\) via Taylor of \(\sqrt{1+x}\) at \(0\), \(x=0.01\), degree 1 (\(M_2\) bound on segment).
- **12.05:** Verify \(R_0\) is exactly MVT.
- **12.06:** \((1+x)^\alpha\) degree-1 at \(0\) remainder shape.

### B. Understanding

- **12.07:** Why Cauchy MVT, not Lagrange MVT, in the proof? (Auxiliary ratio.)
- **12.08:** Remainder \(\to0\) as \(x\to a\) for fixed \(n\): rate? As \(n\to\infty\) for fixed \(x\): different question — explain.
- **12.09:** \(e^{-1/x^2}\) caution: what does it refute? (Flagged stated example.)

### C. Error analysis

- **12.10:** Student sums infinite Taylor series of \(\sin\) at \(x=10\) claiming equality. What check is missing? (Convergence to \(f\) — here true eventually, but must be verified; radius \(=\infty\) is Ch. 16.)
- **12.11:** Student bounds \(R_n\) using \(f^{(n+1)}(a)\) instead of \(\sup\) on segment. Correct it.

### D. Applications

- **12.12:** \(\ln(1.1)\approx0.1-0.005=0.095\) with alternating remainder bound \(|R_2|\le x^3/3\)-type estimate for \(x=0.1\) (derive via \(\xi\)).
- **12.13:** Degree needed: \(e^{0.1}\) to error \(<10^{-6}\) using \(M=e^{0.1}\), find \(n\).
- **12.14:** Show \(\sin x=x-x^3/6+O(x^5)\) as \(x\to0\) (remainder form).

### E. Transfer and review

- **12.15:** Prove \(R_1=\frac{f''(ξ)}2(x-a)^2\) is the natural sharpening of MVT (compare Ch. 11).
- **12.16:** Taylor for \(1/(1-x)\) at \(0\), degree 2, remainder \(x^3/(1-ξ)^2\) form.
- **12.17:** Bound \(\ln2\) using degree-3 Taylor at \(0\) for \(\ln(1+x)\) at \(x=1\)? Remainder segment \([0,1]\), \(f^{(4)}(\xi)=-6/(1+\xi)^4\); compute bound.
- **12.18:** Peano form: \(f(x)=P_n(x)+o((x-a)^n)\) — state hypotheses (only \(n\) derivatives at \(a\)) vs Lagrange (needs \(n+1\) on segment). (**Stated.**)

### F. Optional challenge

- **12.19:** Reproduce the telescoping \(F'(t)\) computation (§12.1) in full.
- **12.20:** \((\star)\) Analyticity: \(f\) analytic at \(a\) if Taylor series converges to \(f\) near \(a\). \(\sin,e^x\) are (**stated**); \(e^{-1/x^2}\) is not at \(0\). Distinguish from \(C^\infty\).

<!-- SOLUTIONS -->

**12.R1** \(\sum_{k=0}^n f^{(k)}(a)(x-a)^k/k!\) with \(f^{(0)}=f\).

**12.R2** \(1+x+x^2/2\).

**12.R3** \(|R_n|\le C|x-a|^{n+1}\) near \(a\).

**12.G1** \(x-x^3/6+R_3\) with degree \(n=3\): the remainder uses \(f^{(4)}=\sin\), so \(R_3=\frac{\sin(\xi)}{4!}x^4=\sin(\xi)x^4/24\) for some \(\xi\) between \(0\) and \(x\).

**12.G2** \(|R_2|\le e^{0.1}(0.001)/6\approx1.84\times10^{-4}\); true error \(e^{0.1}-1.105\approx1.70\times10^{-4}\), consistent.

**12.01** \(P_1=x\); \(R_1=-\frac{x^2}{2(1+\xi)^2}\), \(\xi\) between \(0,x\).

**12.02** \(1+x+x^2/2+x^3/6\); \(R_3=e^\xi x^4/24\).

**12.03** \(1-x^2/2\); degree-2 remainder uses \(f'''=\sin\): \(R_2=\sin(\xi)x^3/6\). (Cleaner: degree-3 polynomial equals degree-2 since odd coefficient is \(0\), with \(R_3=-\cos(\xi)x^4/24\).)

**12.04** \(\sqrt{1+x}=1+x/2+R_1\), \(R_1=-\frac{x^2}{8(1+\xi)^{3/2}}\), \(|R_1|\le x^2/8=1.25\times10^{-5}\) at \(x=0.01\). So \(\sqrt{1.01}=1.005\pm1.25\times10^{-5}\) bound.

**12.05** \(n=0\): \(R_0=f'(\xi)(x-a)\) — Lagrange MVT exactly.

**12.06** \(1+\alpha x+\frac{\alpha(\alpha-1)}2(1+\xi)^{\alpha-2}x^2\) (degree-1 remainder).

**12.07** The auxiliary construction yields a ratio \(F(a)/G(a)=F'(\xi)/G'(\xi)\) with *two* functions \(F,G\); Cauchy MVT is exactly the ratio form. Lagrange alone compares one function to a line, insufficient for the \((x-t)^{n+1}\) denominator.

**12.08** Fixed \(n\), \(x\to a\): \(R_n=O((x-a)^{n+1})\) (needs \(f^{(n+1)}\) bounded near \(a\)). Fixed \(x\ne a\), \(n\to\infty\): terms \((x-a)^{n+1}/(n+1)!\) involve growing derivatives — convergence to \(f(x)\) is analyticity, Ch. 16. Different limits.

**12.09** Refutes "all derivatives zero \(\Rightarrow f\equiv0\) near \(a\)" / Taylor polynomial determines \(f\). Example **stated without derivative computations** (flagged); Taylor series at \(0\) is identically \(0\ne f\).

**12.10** Missing: proof that remainder \(\to0\) as \(n\to\infty\) at that \(x\) (radius/analyticity). For \(\sin\) radius \(=\infty\) (**stated**, Ch. 16) so conclusion holds — but the *check* is required in general.

**12.11** Lagrange remainder has \(f^{(n+1)}(\xi)\) for unknown \(\xi\) in segment; bound needs \(\sup|f^{(n+1)}|\) over segment (or an explicit enclosure), not the endpoint value.

**12.12** \(\ln(1+x)=x-x^2/2+\frac{x^3}{3(1+\xi)^3}\) (\(f'''(\xi)=2/(1+\xi)^3\), \(R_2=f'''x^3/6=x^3/(3(1+\xi)^3)\)). At \(x=0.1\): \(0\le R_2\le0.001/3\approx3.3\times10^{-4}\) (since \((1+\xi)^{-3}\le1\) for \(\xi>0\) and \(R_2\ge0\)), so \(\ln1.1\in[0.095,\,0.09534]\). True value \(\ln1.1\approx0.0953102\): consistent.

**12.13** Need \(e^{0.1}(0.1)^{n+1}/(n+1)!<10^{-6}\). \(n+1=4\): \(1.105\times10^{-4}/24\approx4.6\times10^{-6}\) too big. \(n+1=5\): \(\approx9.2\times10^{-8}<10^{-6}\). So degree \(n=4\) suffices by this bound.

**12.14** Degree-4 Taylor of \(\sin\): \(x-x^3/6+0x^4+R_4\), \(R_4=\sin(\xi)x^5/120\); \(|R_4|\le|x|^5/120=O(x^5)\).

**12.15** \(R_0=f'(a)(x-a)+R_1\) with \(R_1=\frac12f''(\xi)(x-a)^2\): MVT linear approximation plus quadratic error — exactly the refinement.

**12.16** \(1+x+x^2+R_2\) with \(f(x)=(1-x)^{-1}\), \(f'''(x)=6(1-x)^{-4}\), so \(R_2=f'''(\xi)x^3/3!=x^3/(1-\xi)^4\), \(\xi\) between \(0\) and \(x\).

**12.17** \(\ln(1+x)\) degree 3 at \(x=1\): \(1-1/2+1/3=5/6\approx0.8333\). \(R_3=f^{(4)}(\xi)/4!\), \(f^{(4)}=-6/(1+\xi)^4\), \(|R_3|\le6/24=0.25\) crude (true \(\ln2\approx0.6931\), error \(\approx0.1402\le0.25\) valid). Sharper bound uses \(\xi\in(0,1)\Rightarrow(1+\xi)^{-4}\le1\) same crude; alternating refinement omitted.

**12.18** Peano (**stated without proof**): \(f\) \(n\)-times differentiable at \(a\) ( derivatives at point) \(\Rightarrow f(x)=P_n(x)+o((x-a)^n)\). Lagrange needs \(f^{(n+1)}\) on segment for exact \(\xi\) form. Hypotheses differ; do not conflate.

**12.19** \(F(t)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(t)}{k!}(x-t)^k\). Differentiate: terms telescope: derivative of \(\frac{f^{(k)}(t)}{k!}(x-t)^k\) is \(\frac{f^{(k+1)}(t)}{k!}(x-t)^k-\frac{f^{(k)}(t)}{(k-1)!}(x-t)^{k-1}\) (for \(k\ge1\)); sum collapses to \(-\frac{f^{(n+1)}(t)}{n!}(x-t)^n\) with sign conventions per §12.1 (all intermediate cancel). Full line-by-line expansion is the exercise; result as stated.

**12.20** Analytic \(\Rightarrow C^\infty\) with Taylor convergence; converse false: \(e^{-1/x^2}\) \(C^\infty\) at \(0\) (all derivatives \(0\), **stated**) but not analytic there. \(\sin,e^x\) analytic everywhere (**stated**, proved via remainder \(n\to\infty\) in Ch. 16 for \(e^x\) sketch).
