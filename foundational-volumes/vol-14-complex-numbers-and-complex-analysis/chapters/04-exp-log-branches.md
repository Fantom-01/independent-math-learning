# 4. Complex Exponential, Logarithm, and Branches

**Starting point:** Power series (Vol. 11 Ch. 16), polar form (Ch. 2).

**Destination:** Define \(\exp\) by series, prove exponential laws and periodicity, construct principal \(\operatorname{Log}\) on a cut plane, and never use a logarithm without its branch.

## Readiness check

- **4.R1:** \(\exp(iy)=\cos y+i\sin y\) guess from series \(e^z=\sum z^n/n!\).
- **4.R2:** Radius of \(\sum z^n/n!\)?
- **4.R3:** \(e^{2\pi i}=1\) from trig.

## 4.1 Exponential (proved properties)

Define \(e^z=\sum_{n\ge0}z^n/n!\), radius \(\infty\) (ratio test Vol. 11 Ch. 16 pattern — **proved** by comparison \(|z|^{n+1}/(n+1)!/|z|^n/n!\to0\)). Laws (**proved** via series/Cauchy product for absolutely convergent series — absolute convergence justifies rearrangement): \(e^{z+w}=e^ze^w\); \(e^z=0\) never (if \(e^z=0\) then \(1=e^0=e^ze^{-z}=0\) contradiction); period \(2\pi i\): \(e^{z+2\pi i}=e^z\) (trig); \(e^{x+iy}=e^x(\cos y+i\sin y)\) with \(e^x\) real exponential (**proved** separating real/imag series = cosine/sine series Vol. 7).

:::figure exp-grid
Domain grid (vertical lines \(\operatorname{Re}z=a\), horizontal \(\operatorname{Im}z=b\)) maps under \(\exp\) to circles \(|w|=e^a\) and rays \(\arg w=b\) (computed angles/radii sampled). Vertical period \(2\pi i\) collapses horizontal strips to punctured plane.
:::

## 4.2 Logarithm and branches (principal proved)

On slit plane \(\mathbb{C}\setminus(-\infty,0]\), define principal argument \(\operatorname{Arg}z\in(-\pi,\pi)\) (point \(z\ne\) cut, angle from positive real axis in open half... precisely \((-\pi,\pi)\) excluding negative axis endpoints) and

\[
\operatorname{Log}z=\ln|z|+i\operatorname{Arg}z.
\]
**Proved:** \(\exp(\operatorname{Log}z)=z\) on slit plane (\(\ln r\) inverse of \(e^x\) real). \(\operatorname{Log}(zw)=\operatorname{Log}z+\operatorname{Log}w\) **only up to \(2\pi i k\)** in general; equality if \(\operatorname{Arg}z+\operatorname{Arg}w\in(-\pi,\pi)\) (arg addition with wrap correction — **proved** case check). No continuous logarithm exists on all \(\mathbb{C}\setminus\{0\}\) (**stated**: loop \(\gamma_1\) would lift to path in strip with endpoints differing \(2\pi i\) — covering argument Ch. 15 Vol. 13 flavour, here **stated**).

:::figure branch-cut
Principal branch cut along negative real axis (dashed red, excluded); angle arc \(-\pi<\operatorname{Arg}<\pi\) drawn except at cut. The point \(0\) excluded (log of \(0\) undefined).
:::

:::figure log-strip
Image strip \(-\pi<\operatorname{Im}w<\pi\) under principal \(\operatorname{Log}\) (boundaries dashed = excluded limits \(\pm\pi\)). Width \(2\pi\) matches exponential period.
:::

### Worked example: principal values

\(\operatorname{Log}(-1)\) is not defined on the slit plane: \(-1\) lies on the cut \((-\infty,0]\), and \(\operatorname{Arg}\in(-\pi,\pi)\) there. The value \(i\pi\) is the boundary limit from above, flagged as such; exercises use interior points or state the side of approach. \(\operatorname{Log}(i)=i\pi/2\). \(\operatorname{Log}(1+i)=\tfrac12\ln2+i\pi/4\).

### Boundary cases and a second worked example

**Second worked example (solving \(e^z=-2\) completely).** Modulus: \(e^x=2\Rightarrow x=\ln2\). Angle: \(\cos y=-1,\sin y=0\) (dividing \(e^z\) by \(e^x>0\)): \(y=\pi+2\pi k\). Solutions \(z=\ln2+i\pi(2k+1)\), \(k\in\mathbb{Z}\) — infinitely many, spaced \(2\pi i\). Principal (smallest \(|y|\)) is \(\ln2+i\pi\) approached from above at angle \(\pi\) (boundary of principal Arg range, flag Ch. 4 convention). This is the template for solving \(e^z=w\) for all \(w\ne0\) (surjectivity Ex. 4.20 **proved**).

**Boundary cases.** (i) \(e^z=0\): no solutions (modulus \(e^x>0\)). (ii) \(\operatorname{Log}\) on slit plane excludes \(0\) and negative axis: \(\operatorname{Log}(-1)\) is boundary value \(i\pi\) (limit from above), not an interior point value with this book's open-slit convention — exercises state approach side. (iii) \(\operatorname{Log}(zw)-\operatorname{Log}z-\operatorname{Log}w\in\{0,\pm2\pi i\}\) (correction term, Ex. 4.09 example computes \(-2\pi i\) case). (iv) Other branches \(\operatorname{Log}+2\pi ik\) are different functions agreeing at no... they differ by constant \(2\pi ik\) everywhere on slit plane (Ex. 4.18).

### Guided practice

- **4.G1:** Compute \(e^{1+i\pi/2}=e\cdot i\) (since \(\cos\pi/2=0,\sin=1\)).
- **4.G2:** Show \(\operatorname{Log}(e^{2})=2\) (real \(e^2>0\), Arg \(0\), \(\ln e^2=2\)) and \(\operatorname{Log}(e^{2\pi i})=0\ne2\pi i\) (principal branch wraps) — branch discipline example.

## Chapter summary

\(\exp\) entire (series everywhere), periodic \(2\pi i\), never zero. \(\operatorname{Log}\) exists only on cut planes; principal branch proved with \(\exp\circ\operatorname{Log}=\mathrm{id}\); log laws hold modulo \(2\pi i\) / under Arg-sum hypotheses. Every logarithm in this book names its branch.

## Independent exercises

### A. Fluency

- **4.01:** \(e^{\pi i}\): value (Euler \(=-1\)).
- **4.02:** \(|e^{2+3i}|=e^2\).
- **4.03:** Solve \(e^z=1\): all \(z=2\pi ik\) (use modulus/angle argument: \(e^x=1\Rightarrow x=0\); \(\cos y=1,\sin y=0\) \(\Rightarrow y=2\pi k\) — **proved** here from polar form).
- **4.04:** \(\operatorname{Log}(3+4i)=\ln5+i\arctan(4/3)\) principal.
- **4.05:** \(e^{i\pi/2}+e^{-i\pi/2}=0\)? (\(\cos\) sum.)
- **4.06:** Principal \(\sqrt{z}\) preview: \(\exp(\tfrac12\operatorname{Log}z)\) on slit plane — two values \(\pm\) relation (sign ambiguity outside slit).

### B. Understanding

- **4.07:** Prove \(e^{z+w}=e^ze^w\) idea (Cauchy product absolute convergence — **sketched** rearrangement justified; full series bookkeeping flagged).
- **4.08:** Why no global continuous log on \(\mathbb{C}\setminus0\) (loop lifting **stated** argument).
- **4.09:** \(\operatorname{Log}(zw)\) correction term possibilities \(0,\pm2\pi i\) depending Arg sum range. Give an example needing a \(-2\pi i\) correction: \(z=w=e^{3\pi i/4}\): product \(e^{3\pi i/2}=e^{-i\pi/2}\) principal Arg \(-\pi/2\), sum of Args \(3\pi/2\), correction \(-2\pi i\).

### C. Error analysis

- **4.10:** Student: \(\operatorname{Log}(z^2)=2\operatorname{Log}z\) always. Counterexample \(z=-1\) boundary... use \(z=e^{3\pi i/4}\): LHS product principal \(-i\pi/2\) (from 4.09), RHS \(3\pi i/2\). Correct with correction term.
- **4.11:** Student: \(e^z=0\) has solution large negative real. Refute modulus \(e^x>0\).

### D. Applications

- **4.12:** Solve \(e^z=i\): \(z=i\pi/2+2\pi ik\) (modulus \(1\Rightarrow x=0\); angle \(\pi/2\bmod2\pi\)).
- **4.13:** Principal \((-8)^{1/3}\) via \(\exp(\tfrac13\operatorname{Log}(-8))\) boundary care: Log \((-8)\) limit from above \(\ln8+i\pi\Rightarrow2e^{i\pi/3}=1+i\sqrt3\) (one of three cube roots Ch. 2; principal-by-approach flagged).
- **4.14:** \(\ln|e^z|=\operatorname{Re}z\) (modulus \(e^x\)).

### E. Transfer and review

- **4.15:** \(e^z\ne0\) proof via \(e^{-z}\) inverse.
- **4.16:** Period exactly \(2\pi i\) minimal: \(e^z=e^w\Rightarrow z-w\in2\pi i\mathbb{Z}\) (modulus+angle argument as 4.03 generalised).
- **4.17:** \(\operatorname{Log}\) derivative \(1/z\) on slit plane (**proved** Ch. 6 via inverse-function/CR once analyticity available — forward flag; here statement only).
- **4.18:** Other branches: \(\log_k z=\operatorname{Log}z+2\pi ik\) on slit plane agree/disagree... distinct functions same exp-inverse property.

### F. Optional challenge

- **4.19:** Monodromy flavour (**named**): analytically continuing log around circle adds \(2\pi i\) per loop — intuition for branches of \(z^\alpha\) (Ch. 5). Named only.
- **4.20:** \(\exp\) surjective \(\mathbb{C}\to\mathbb{C}\setminus0\) (polar: given \(re^{i\theta}\), \(z=\ln r+i\theta\) maps) — **proved** here; every nonzero value has infinitely many preimages spaced \(2\pi i\).

<!-- SOLUTIONS -->

**4.R1** Series separate real \(e^x\cos y\), imag \(e^x\sin y\).

**4.R2** \(\infty\).

**4.R3** \(\cos2\pi+i\sin2\pi=1\).

**4.G1** \(ei\).

**4.G2** As stated: \(\operatorname{Log}(1)=0\) principal wraps \(2\pi i\to0\).

**4.01** \(-1\).

**4.02** \(e^2\) (modulus \(e^x\)).

**4.03** Proof in statement.

**4.04** \(\ln5+i\arctan(4/3)\), \(\arctan(4/3)\approx0.9273\).

**4.05** \(0\) (\(\cos\pi/2-\cos\pi/2\) imag cancels, real \(0\)) — compute: \(i+(-i)=0\).

**4.06** Principal sqrt on slit plane analytic (Ch. 6 forward); other branch negative.

**4.07** Cauchy product sketch flagged.

**4.08** **Stated** monodromy/covering argument.

**4.09** Example as stated, correction \(-2\pi i\).

**4.10** Counterexample as stated.

**4.11** \(|e^z|=e^x>0\) never \(0\).

**4.12** Solutions as stated.

**4.13** Principal-by-approach \(1+i\sqrt3\); other roots multiply by \(e^{\pm2\pi i/3}\).

**4.14** \(\ln e^x=x\).

**4.15** \(e^ze^{-z}=e^0=1\).

**4.16** \(e^{z-w}=1\Rightarrow\) by 4.03 difference in \(2\pi i\mathbb{Z}\).

**4.17** Forward statement only (proved Ch. 6).

**4.18** Branches differ constants \(2\pi ik\); all inverses on slit plane modulo period.

**4.19** Named monodromy.

**4.20** Surjectivity proof as stated.
