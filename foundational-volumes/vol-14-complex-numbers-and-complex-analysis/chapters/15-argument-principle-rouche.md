# 15. Argument Principle and Rouché's Theorem

**Starting point:** Residues (Ch. 11), winding (Vol. 13 Chs. 7/15 flavour), contours (Ch. 7).

**Destination:** Count zeros minus poles by winding of \(f\circ\gamma\), prove Rouché from the stated principle, and locate polynomial roots rigorously.

## Readiness check

- **15.R1:** Argument principle statement (\(N-P\) formula).
- **15.R2:** \(f(z)=z\) on \(|z|=1\): \(f'/f=1/z\) integral?
- **15.R3:** Rouché hypothesis \(|g|<|f|\) on contour \(|f+g|\) zeros?

## 15.1 Argument principle (stated precise form)

**Theorem (argument principle — stated without proof).** Let \(f\) analytic on open containing positively oriented closed contour \(\gamma\) except poles inside, \(f\ne0\) on \(\gamma\). Then

\[
\frac1{2\pi i}\oint_\gamma\frac{f'(z)}{f(z)}dz=N-P,
\]
\(N\) zeros inside counted multiplicity, \(P\) poles inside counted order; equivalently winding \(n(f\circ\gamma,0)=N-P\). Proof omitted (**stated**; idea: factor \(f(z)=(z-a)^m g(z)\) locally, \(f'/f=m/(z-a)+g'/g\), residues add — **sketched reduction** in exercises; global factorisation across domain needs partial fractions of poles/zeros beyond scope).

:::figure argument-principle
Contour with marked zero (red) and pole (green) inside: winding of image curve around \(0\) counts difference per stated theorem. Multiplicities: double zero counts twice (stated).
:::

### Worked example: \(f(z)=z^2-1\) on \(|z|=2\)

Zeros \(\pm1\) inside (\(N=2\)), no poles (\(P=0\)): \(\oint f'/f=2\pi i\cdot2=4\pi i\). Direct residue check: \(f'/f=2z/(z^2-1)=\frac1{z-1}+\frac1{z+1}\) residues \(1+1=2\) ✓ (residue theorem **stated** Ch. 11 consistency).

## 15.2 Rouché (proved from argument principle)

**Theorem.** On contour \(\gamma\), if \(|g(z)|<|f(z)|\) everywhere on \(\gamma\) (\(f,g\) analytic inside/on except poles... standard form: \(f,g\) analytic on/inside, strict inequality on \(\gamma\)), then \(f\) and \(f+g\) have same number of zeros inside counting multiplicity.

*Proof (from stated argument principle):* \(h_t=f+tg\), \(0\le t\le1\): never \(0\) on \(\gamma\) (\(|h_t|\ge|f|-t|g|>0\)); zero count \(N(t)=\frac1{2\pi i}\oint h_t'/h_t\) continuous integer \(\Rightarrow\) constant (**proved** modulo stated principle + integral continuity in \(t\) — continuity of integral under uniform convergence **sketched** Vol. 11 rules). Hence \(N(0)=N(1)\). **Dependency flagged: proved from stated argument principle.**

### Worked example: \(p(z)=z^3+10z\) roots inside the unit circle (proved via Rouché)

On \(|z|=1\) split \(p=f+g\) with \(f(z)=10z\), \(g(z)=z^3\). Then \(|g(z)|=1<10=|f(z)|\) everywhere on \(|z|=1\). By Rouché, \(p\) and \(f\) have the same number of zeros inside \(|z|=1\) counting multiplicity. \(f\) has exactly one (simple zero at \(0\)). Hence \(p\) has exactly one zero inside the unit disc (counted with multiplicity; indeed \(p(z)=z(z^2+10)\) has zeros \(0,\pm i\sqrt{10}\), only \(0\) inside). **Proved** from the stated argument principle, as flagged in §15.2. (Choosing a valid dominant split and verifying the strict inequality at *every* contour point is the skill being trained; tempting splits like \(f=2z\) for \(z^4+2z+1\) on \(|z|=1\) fail strictness at \(z=1\).)

### Boundary cases and a second worked example

**Second worked example (Rouché annulus count).** \(p(z)=z^4-5z^2+4=(z^2-1)(z^2-4)\) (Ex. 15.12 restated as worked example with checks): on \(|z|=3/2\), dominant term \(-5z^2\): \(|{-5z^2}|=11.25\), \(|z^4+4|\le(3/2)^4+4=9.0625<11.25\) ✓ strict everywhere by reverse triangle (actually need \(\max_{|z|=3/2}|z^4+4|\le|z|^4+4\) by triangle — bound valid). Rouché: \(p\) has same zeros inside \(|z|=3/2\) as \(-5z^2\): \(2\) counting multiplicity (double zero at \(0\) of dominant). Exact roots \(\pm1\) inside ✓, \(\pm2\) outside ✓ consistent. On \(|z|=1/2\): dominant constant \(4\): \(|z^4-5z^2|\le1/16+5/4=1.3125<4\) ✓: \(0\) zeros inside \(1/2\) (exact roots \(\pm1,\pm2\) outside ✓).

**Boundary cases.** (i) Zero on contour: argument principle hypothesis \(f\ne0\) on \(\gamma\) fails — counts undefined. (ii) Rouché strictness: equality at one contour point breaks homotopy \(h_t\ne0\) argument (Ex. 15.09). (iii) Multiplicity: dominant \(5z^2\) double zero counts \(2\) (Ex. 15.10 correction). (iv) Poles: meromorphic Rouché **stated** extension only (§15 Ex. 15.16).

### Guided practice

- **15.G1:** \(f(z)=z^3-2z+10\) on \(|z|=2\): dominant constant \(10\) vs \(|z^3-2z|\le8+4=12\not<10\) fails — enlarge/use \(|z|=3\): \(|10|<27-6\) reverse: split \(f_0=z^3\) (\(27\)) vs \(|{-2z+10}|\le6+10=16<27\) ✓: \(3\) zeros inside \(|z|=3\). (Worked with \(|z|=3\).)
- **15.G2:** Every degree \(d\) polynomial has \(d\) roots in \(\mathbb{C}\) counting multiplicity via Rouché on large circle: \(f=a_dz^d\), \(|g|<|f|\) for large \(R\) (leading dominance estimate Ch. 13 Ex. 13.09 pattern) \(\Rightarrow\) \(N=d\). Alternative FTA proof (cf. Liouville Ch. 13 proved) — consistency of two proofs noted.

## Chapter summary

Argument principle **stated** (\(N-P\) winding/residue). Rouché **proved from it** (homotopy integer constancy). Root-location dominance arguments are rigorous with explicit contour inequalities.

## Independent exercises

### A. Fluency

- **15.01:** \(f(z)=z\) on \(|z|=1\): \(N-P=1\) (integral \(2\pi i\)).
- **15.02:** \(f(z)=1/z\) meromorphic: \(f'/f=-1/z\): integral \(-2\pi i\): \(N-P=-1\) (\(P=1\)) ✓ stated principle.
- **15.03:** Zeros of \(z^2+1\) inside \(|z|=2\): \(2\) (argument principle application **stated**).
- **15.04:** Rouché split \(z^4+5z^2+1\) on \(|z|=1\): dominant constant \(1\)? \(|5z^2+z^4|\le6\) no. Dominant \(5z^2\) on \(|z|=1\): \(|z^4+1|\le2<5\) ✓: \(2\) zeros inside (counted mult., both at... \(5z^2\) double zero \(0\) transfers).
- **15.05:** \(e^z\) no zeros: argument principle \(N=0\) any contour (consistent).
- **15.06:** \(f(z)=z-3\) on \(|z|=2\): \(N=0\) (zero outside) integral \(0\) via \(f'/f=1/(z-3)\) residue pole outside — Cauchy Ch. 8.

### B. Understanding

- **15.07:** Factorisation sketch for argument principle (local \((z-a)^m\) residue contribution \(m\)).
- **15.08:** Rouché proof steps (§15.2) — continuity+integer.
- **15.09:** Strict inequality essential: \(|g|\le|f|\) allows contour zero at equality point (\(f+g\) zero on \(\gamma\) breaks count).

### C. Error analysis

- **15.10:** Student counts distinct zeros ignoring multiplicity. Correct: argument principle counts multiplicity (factor \((z-a)^m\)).
- **15.11:** Student applies Rouché with \(|g|<|f|\) only at sample points. Correct: every point of contour, explicit max estimate needed.

### D. Applications

- **15.12:** \(p(z)=z^4-5z^2+4\): roots \(\pm1,\pm2\) exact factorisation \((z^2-1)(z^2-4)\); Rouché annulus counts: \(|z|=1/2\): dominant \(4\)? \(|z^4-5z^2|\le1/16+5/4<4\) \(\Rightarrow0\) inside \(1/2\) ✓; \(|z|=3/2\): dominant \(-5z^2\)? \(|z^4+4|\le5.06+4=9.06\), \(|{-5z^2}|=11.25\) ✓ \(\Rightarrow2\) inside \(3/2\); total \(4\) on large circle \(\Rightarrow\) remaining \(2\) in annulus — consistent exact roots (**stated licence** Rouché proved-from-stated chain).
- **15.13:** \(z^5+z+1\) on \(|z|=1\): split \(f=z+1\) fails at \(-1\) on contour — state failure honestly; use \(|z|=1.2\) with \(f=z^5\) dominant: \(|z|=1.2\): \(|z+1|\le2.2<1.2^5\approx2.49\) ✓ \(\Rightarrow5\) zeros inside \(1.2\) (true all roots bounded by \(1+1\) Cauchy bound flavour **stated**).
- **15.14:** Hurwitz flavour (**named**): uniform limits of analytic zero-free functions... named only.

### E. Transfer and review

- **15.15:** Winding definition \(n(f\circ\gamma,0)=\frac1{2\pi i}\oint (f\circ\gamma)'/(f\circ\gamma)\)... composition derivative chain rule **stated** Ch. 6 — equivalence to \(N-P\) is argument principle.
- **15.16:** Rouché with poles (meromorphic form, **stated** extension): if \(f,g\) are meromorphic with the same poles inside (counted with order) and \(|g|<|f|\) on \(\gamma\), then \(f\) and \(f+g\) have the same \(N-P\). (This chapter proves only the analytic case; the meromorphic statement is **stated**, flagged.)
- **15.17:** \(f'/f\) residues at zero order \(m\): \(m\); at pole order \(m\): \(-m\) (Laurent log-derivative computation **sketched**: \(f=(z-a)^mg\), \(f'/f=m/(z-a)+g'/g\) analytic second term).
- **15.18:** \(p(z)=z^3-1\) on \(|z|=2\): \(3\) roots inside via 15.G2 pattern (\(|z^3|=8>|{-1}|\) dominant).

### F. Optional challenge

- **15.19:** Eneström–Kakeya flavour (**named**): polynomial roots annulus from coefficient ratios (min/max \(|a_k/a_{k+1}|\)) — named theorem statement only.
- **15.20:** Fundamental theorem via Rouché (15.G2) vs Liouville (Ch. 13): compare dependencies (argument principle **stated** vs Liouville proved) — honest bookkeeping exercise.

<!-- SOLUTIONS -->

**15.R1** §15.1.

**15.R2** \(2\pi i\) (\(N=1\)).

**15.R3** Same count inside (**proved from stated** principle).

**15.G1** \(3\) zeros inside \(|z|=3\) as worked.

**15.G2** \(d\) roots large circle (leading dominance).

**15.01** \(1\).

**15.02** \(-1\).

**15.03** \(2\) **stated** principle application (zeros \(\pm i\) inside \(|z|=2\) direct).

**15.04** \(2\) inside.

**15.05** \(0\) consistent (exp never \(0\) Ch. 4 proved).

**15.06** \(0\) Cauchy (Ch. 8 formula \(a=3\) outside contour \(\Rightarrow\) integral of analytic-inside integrand \(1/(z-3)\) zero by Cauchy theorem **stated** Goursat Ch. 8 licence).

**15.07** Local factorisation residue sketch §15.1 (global proof **stated**).

**15.08** §15.2 steps.

**15.09** Equality permits \(f+g=0\) on \(\gamma\): e.g. \(f(z)=z\), \(g(z)=-z\) on \(|z|=1\) has \(|g|=|f|\) everywhere and \(f+g\equiv0\) on \(\gamma\), breaking the \(h_t\ne0\) homotopy — strictness is load-bearing. (Non-strict Rouché conclusions can fail exactly at such contour zeros.)

**15.10** Multiplicity correction.

**15.11** Uniform contour estimate required (triangle inequalities on whole circle as examples).

**15.12** Counts \(0,2,\) annulus \(2\) consistent factorisation.

**15.13** \(5\) inside \(1.2\) as worked (root bound \(|z|\le1+\max|a_k/a_d|\) **stated** Cauchy bound flavour).

**15.14** Hurwitz **named only**.

**15.15** Winding equivalence = argument principle **stated**.

**15.16** Analytic Rouché proved-from-stated; meromorphic extension **stated** (same proof with \(P\) fixed if poles shared — flagged).

**15.17** Log-derivative residues \(m,-m\) local computation (**sketched** \(g'/g\) analytic: \(g(a)\ne0\)).

**15.18** \(3\) via dominance.

**15.19** Eneström–Kakeya **named statement**: roots in annulus \(\min|a_k/a_{k+1}|\le|z|\le\max|a_k/a_{k+1}|\) (positive coefficients form **stated**). Named only.

**15.20** Dependency comparison: Rouché route depends on **stated** argument principle; Liouville route (Ch. 13) uses proved Cauchy estimates + leading-term estimate — FTA fully proved there; here alternative conditional proof. Bookkeeping as stated.
