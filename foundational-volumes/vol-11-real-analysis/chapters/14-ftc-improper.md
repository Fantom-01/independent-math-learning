# 14. Fundamental Theorem of Calculus and Improper Integrals

**Starting point:** Riemann integral (Ch. 13), continuity/differentiability (Chs. 8, 10).

**Destination:** Prove both FTC parts under exact hypotheses, handle improper integrals as limits, and state where continuity is essential.

## Readiness check

- **14.R1:** State FTC Part 1 (\(F(x)=\int_a^x f\)) and Part 2 (\(\int_a^b f'=F(b)-F(a)\)).
- **14.R2:** Does FTC1 need \(f\) continuous at \(x\)? What if merely integrable?
- **14.R3:** Define \(\int_0^\infty e^{-x}dx\) as a limit. Value?

## 14.1 FTC Part 1 (proved for continuous \(f\))

Let \(f\) continuous on \([a,b]\), \(F(x)=\int_a^x f\). Then \(F'(x)=f(x)\). *Proof:* \(\frac{F(x+h)-F(x)}h-f(x)=\frac1h\int_x^{x+h}(f(t)-f(x))dt\); bound by \(\sup|f-f(x)|\to0\) (continuity). **Continuity at \(x\) is used.** If \(f\) merely integrable, \(F\) is continuous everywhere and differentiable at continuity points of \(f\) with \(F'=f\) there (**stated** extension; proof via Lebesgue points omitted — flagged).

:::figure integral-function
\(F(x)=\int_0^x(0.5t+1)dt=x^2/4+x\) (red, value \(3\) at \(x=2\), green dot) accumulates area under \(f\) (black). FTC1: slope of red at \(x\) equals height of black graph.
:::

## 14.2 FTC Part 2 (proved)

If \(F'=f\) on \([a,b]\) with \(f\) continuous (or merely integrable with \(F\) differentiable everywhere — hypotheses stated precisely in proof), then \(\int_a^b f=F(b)-F(a)\). *Proof for continuous \(f\):* \(G(x)=F(x)-\int_a^x f\) has \(G'=0\) (FTC1) \(\Rightarrow G\) constant \(=0\). The general version (integrals of derivatives) needs care (e.g. \(F\) differentiable everywhere, \(f=F'\) integrable): **stated** with hypotheses; this book uses continuous case plus explicitly checked cases.

**Warning example (stated):** \(F(x)=x^2\sin(1/x^2)\) type derivatives can fail Riemann integrability (unbounded near \(0\)) — FTC2 cannot be invoked blindly. Flagged; construction details omitted.

## 14.3 Improper integrals

\(\int_a^\infty f=\lim_{R\to\infty}\int_a^R f\) if limit exists finite; similarly at singular endpoints. **Comparison (sketch-proved via monotonicity of integrals):** \(0\le f\le g\) eventually, \(\int g\) conv \(\Rightarrow\int f\) conv. \(p\)-integrals: \(\int_1^\infty x^{-p}\) converges iff \(p>1\); \(\int_0^1x^{-p}\) converges iff \(p<1\) (antiderivative computations, **proved** by evaluation).

### Boundary cases and a second worked example

**Second worked example (FTC1 fails at a jump, precisely where).** \(f(t)=0\) for \(t<0\), \(f(t)=1\) for \(t\ge0\) on \([-1,1]\), \(F(x)=\int_{-1}^x f\). For \(x<0\): \(F(x)=0\), slope \(0=f(x)\). For \(x>0\): \(F(x)=x\), slope \(1=f(x)\). At \(x=0\): left slope \(0\), right slope \(1\), \(F'(0)\) does not exist, and \(f\) is discontinuous at \(0\) — exactly as FTC1's continuity hypothesis predicts. \(F\) is still continuous everywhere (Ex. 14.15 Lipschitz for bounded \(f\)).

**Boundary cases.** (i) Improper at both ends: \(\int_{-\infty}^{\infty}\) needs independent limits both tails (PV symmetric limit can exist while improper diverges, Ex. 14.20). (ii) \(p=1\) diverges at both \(0\) and \(\infty\) logarithmically — the borderline case. (iii) FTC2 with \(f\) continuous is proved; with \(F'=f\) \(f\) unbounded near endpoint, Riemann integral may not exist (warning §14.2 **stated**). (iv) Comparison for improper integrals needs eventual sign control or absolute comparison (\(|f|\le g\)).

### Guided practice

- **14.G1:** \(F(x)=\int_0^x\cos t\,dt\); find \(F'\) and \(F(2\pi)\) (use FTC1 + Vol. 7 integral \(\sin\)).
- **14.G2:** Evaluate \(\int_1^\infty x^{-2}dx\) as improper limit.

## Chapter summary

FTC1 (continuity \(\Rightarrow F'=f\), proved) and FTC2 (antiderivative evaluation, proved in continuous case) identify Darboux integral with Vol. 7 antiderivative calculus — under hypotheses. Improper integrals are limits; comparison and \(p\)-tests govern them.

## Independent exercises

### A. Fluency

- **14.01:** \(\frac{d}{dx}\int_0^x t^2dt\) at \(x=3\).
- **14.02:** \(\int_0^1 3x^2dx\) via FTC2.
- **14.03:** \(\int_0^\infty e^{-x}dx\) value.
- **14.04:** \(\int_0^1 x^{-1/2}dx\) (improper at \(0\)): converge? value?
- **14.05:** \(\int_1^\infty 1/x\,dx\): converge?
- **14.06:** \(F(x)=\int_2^x\frac{dt}{t}\); \(F'(1)\)? Domain care: \(x>0\).

### B. Understanding

- **14.07:** Prove FTC1 bound step (§14.1 integral average estimate).
- **14.08:** Why does FTC1 conclusion fail (\(F'=f\) everywhere) for merely integrable \(f\)? Give step-function example: \(F\) piecewise linear, corners at jumps.
- **14.09:** Comparison test for improper integrals: state hypotheses (positivity essential?).

### C. Error analysis

- **14.10:** Student: "\(\int_0^1 1/x^2 dx = [-1/x]_0^1\) finite." Correct (diverges; antiderivative blow-up).
- **14.11:** Student applies FTC2 to unbounded derivative-type \(F\) without integrability check. State the missing hypothesis.

### D. Applications

- **14.12:** \(\int_0^\pi\sin x\,dx=2\) via antiderivative \(-\cos\).
- **14.13:** Area between \(y=x^2\) and \(y=x\) on \([0,1]\): \(\int_0^1(x-x^2)=1/6\) (setup + FTC2).
- **14.14:** \(\int_1^e\frac{dx}{x}=1\) via \(\ln\).

### E. Transfer and review

- **14.15:** Prove: \(F(x)=\int_a^x f\) continuous if \(f\) integrable (**sketch**: \(|F(x+h)-F(x)|\le\int_x^{x+h}|f|\le M|h|\) for bounded \(f\) — Lipschitz, proved here for bounded case).
- **14.16:** \(p\)-test at \(\infty\): \(\int_1^\infty x^{-p}\) iff \(p>1\) (antiderivative cases \(p=1\) log diverge, \(p\ne1\) power).
- **14.17:** \(\int_0^1x^{-p}\) iff \(p<1\) similarly; boundary \(p=1\) both diverge (log).
- **14.18:** If \(f\) continuous and \(F'=f\), \(F\) unique up to constant on interval (MVT, Ch. 11).

### F. Optional challenge

- **14.19:** Length/arc (**stated**): \(L=\int_a^b\sqrt{1+(f')^2}\) for \(C^1\) \(f\) — formula stated, derivation (sup of polygonal lengths) omitted. State hypotheses.
- **14.20:** Cauchy principal value warning: \(\int_{-1}^1 dx/x\) symmetric limit \(0\) exists as PV but improper integral diverges (both sides \(+\infty\) magnitude). Explain why PV \(\ne\) convergence.

<!-- SOLUTIONS -->

**14.R1** §14.1–14.2 statements.

**14.R2** FTC1 \(F'(x)=f(x)\) needs continuity at \(x\) (proved); merely integrable gives \(F'=f\) only at continuity points (**stated**).

**14.R3** \(\lim_{R\to\infty}\int_0^R e^{-x}=1\).

**14.G1** \(F'(x)=\cos x\); \(F(2\pi)=\sin2\pi-\sin0=0\).

**14.G2** \(\lim_R\int_1^R x^{-2}=[-1/x]_1^R=1-1/R\to1\).

**14.01** \(x^2\) at \(3\): \(9\).

**14.02** \([x^3]_0^1=1\).

**14.03** \(1\).

**14.04** Converges: \([2\sqrt x]_0^1=2\) as \(\lim_{\varepsilon\to0^+}\int_\varepsilon^1=2\).

**14.05** Diverges: \(\ln R\to\infty\).

**14.06** \(F'(x)=1/x\) for \(x>0\); at \(x=1\): \(1\). (Lower limit \(2>0\), interval stays positive.)

**14.07** \(\left|\frac1h\int_x^{x+h}(f(t)-f(x))dt\right|\le\sup_{|t-x|\le|h|}|f(t)-f(x)|\to0\) by continuity (for \(h>0\); \(h<0\) similar with interval reversed).

**14.08** Step \(f=1\) on \([0,1)\), \(2\) on \([1,2]\): \(F\) is \(x\) then \(2x-1\); at \(x=1\), left slope \(1\), right slope \(2\); \(F'(1)\) does not exist. Continuity of \(f\) at the point is exactly what's needed.

**14.09** \(0\le f\le g\) on \([A,\infty)\), \(\int_A^\infty g\) converges \(\Rightarrow\int f\) converges. Positivity gives monotone partial integrals bounded above \(\Rightarrow\) limit exists. Without sign control, cancellation needs absolute comparison.

**14.10** \(\int_\varepsilon^1 x^{-2}dx=1/\varepsilon-1\to\infty\): diverges. Antiderivative evaluation at singular endpoint invalid.

**14.11** FTC2 needs \(f=F'\) *integrable* (boundedness in Riemann sense) plus \(F\) differentiable appropriately; unbounded derivatives break Darboux integrability (§14.2 warning, stated).

**14.12** \([-\cos x]_0^\pi=1-(-1)=2\).

**14.13** \(\int_0^1(x-x^2)=[x^2/2-x^3/3]_0^1=1/2-1/3=1/6\).

**14.14** \([\ln x]_1^e=1-0=1\).

**14.15** \(|F(x+h)-F(x)|=|\int_x^{x+h}f|\le\int_x^{x+h}|f|\le M|h|\) (\(h>0\)); continuity (even Lipschitz) follows. Uses \(|f|\le M\) boundedness + integral monotonicity (Ch. 13).

**14.16** \(p>1\): \(\int_1^R=\frac{1-R^{1-p}}{p-1}\to\frac1{p-1}\). \(p=1\): \(\ln R\to\infty\). \(p<1\): \(R^{1-p}/(1-p)\to\infty\).

**14.17** \(p<1\): \(\int_\varepsilon^1=\frac{1-\varepsilon^{1-p}}{1-p}\to\frac1{1-p}\). \(p\ge1\): diverges (\(\varepsilon^{1-p}\) blows up; \(p=1\) log).

**14.18** Difference \(H=F-G\) has \(H'=0\) \(\Rightarrow H\) constant (Ch. 11). On disconnected domains constants may differ per component — interval hypothesis essential.

**14.19** **Stated without proof:** for \(f\in C^1[a,b]\), arc length \(\int_a^b\sqrt{1+f'(x)^2}dx\). Hypotheses: \(f'\) continuous. Derivation via polygonal supremum omitted (flagged).

**14.20** PV: \(\lim_{\varepsilon\to0^+}\bigl(\int_{-1}^{-\varepsilon}+\int_\varepsilon^1\bigr)dx/x=0\) by odd cancellation, but each side diverges separately (\(\pm\infty\)). Improper convergence requires *independent* limits; PV is a weaker symmetric notion, not convergence.
