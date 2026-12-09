# 11. Mean Value Theorems and Consequences

**Starting point:** EVT (Ch. 9), differentiability (Ch. 10).

**Destination:** Prove Rolle \(\to\) Lagrange \(\to\) Cauchy MVT in order, derive monotonicity and Lipschitz conclusions, and state L'Hôpital with exact hypotheses.

## Readiness check

- **11.R1:** State Rolle's theorem with all hypotheses.
- **11.R2:** Fermat: interior max + differentiable \(\Rightarrow f'=0\). Where is EVT used?
- **11.R3:** If \(f'=0\) everywhere on an interval, what follows? (Name the theorem.)

## 11.1 Rolle, Lagrange, Cauchy (proved in sequence)

**Fermat (proved):** interior local max at \(c\), differentiable \(\Rightarrow f'(c)=0\) (one-sided quotients have opposite signs \(\le0,\ge0\), limit must be both). **Rolle (proved):** \(f\) continuous on \([a,b]\), differentiable on \((a,b)\), \(f(a)=f(b)\) \(\Rightarrow\exists c:\ f'(c)=0\). Proof: EVT gives max/min; if interior, Fermat; else both extremes at endpoints equal \(\Rightarrow f\) constant, any \(c\) works.

**Lagrange MVT (proved from Rolle):** apply Rolle to \(g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)\); get \(c\) with \(f'(c)=\frac{f(b)-f(a)}{b-a}\).

**Cauchy MVT (proved similarly):** \(g(x)=f(x)-\frac{f(b)-f(a)}{g_2(b)-g_2(a)}(g_2(x)-g_2(a))\) gives \(f'(c)(g_2(b)-g_2(a))=g_2'(c)(f(b)-f(a))\) under hypotheses (\(g_2'\) not both... precisely \(g_2(b)\ne g_2(a)\)).

:::figure mean-value-theorem
For \(f(x)=x^2\) on \([0,2]\), secant slope \(=2\), attained as tangent slope at \(x=1\) (amber). MVT guarantees such a \(c\); Rolle's proof exhibits the mechanism via EVT.
:::

## 11.2 Consequences (proved)

- \(f'\equiv0\) on interval \(\Rightarrow f\) constant (MVT on each \([a,x]\)).
- \(f'>0\) \(\Rightarrow\) strictly increasing; \(f'\ge0\) + ... (nondecreasing; strict needs care: \(f'\ge0\) alone gives nondecreasing, example \(x^3\) at \(0\) shows strict can still hold).
- \(|f'|\le M\Rightarrow |f(b)-f(a)|\le M|b-a|\) (Lipschitz).
- \(f'=g'\) everywhere \(\Rightarrow f-g\) constant.

**L'Hôpital's rule (stated without proof).** If \(f,g\) differentiable on punctured neighbourhood, \(g'\ne0\) there, \(\lim f=\lim g=0\) (or both \(\pm\infty\)), and \(\lim f'/g'\) exists (finite or infinite), then \(\lim f/g\) equals it. Hypotheses are essential; proof omitted by flag (uses Cauchy MVT repeatedly).

### Boundary cases and a second worked example

**Second worked example (Cauchy MVT in action).** On \([0,1]\), \(f(x)=x^2\), \(g(x)=x^3\): Cauchy gives \(c\in(0,1)\) with \(f'(c)(g(1)-g(0))=g'(c)(f(1)-f(0))\), i.e. \(2c=3c^2\), so \(c=2/3\) (exclude \(c=0\)). Check Lagrange separately: secant for \(f\) slope \(1\) at \(c=1/2\); for \(g\) slope \(1\) at \(c=1/\sqrt3\). Cauchy MVT interpolates ratios — the mechanism behind L'Hôpital (**stated**) and Taylor (Ch. 12 **proved** from it).

**Boundary cases.** (i) Rolle fails without \(f(a)=f(b)\): \(f(x)=x\) on \([0,1]\) has \(f'\equiv1\), no zero. (ii) MVT fails if differentiability fails inside: \(f(x)=|x|\) on \([-1,1]\), secant slope \(0\), but \(f'=\pm1\) never \(0\) — single bad point destroys conclusion. (iii) \(f'\equiv0\) on disconnected domain does not imply constant (different constants per component; interval hypothesis essential, Ex. 11.03 note). (iv) L'Hôpital converse false (Ex. 11.09 \((x+\sin x)/x\)).

### Guided practice

- **11.G1:** Apply Rolle to \(f(x)=x^2-3x+2\) on \([1,2]\): find \(c\).
- **11.G2:** Use MVT to bound \(|\sin x-\sin y|\le|x-y|\) (derivative \(\cos\), \(|\cos|\le1\) stated from Vol. 7).

## Chapter summary

Rolle (via EVT+Fermat) \(\Rightarrow\) Lagrange \(\Rightarrow\) Cauchy \(\Rightarrow\) Taylor remainder (Ch. 12). Monotonicity and Lipschitz bounds are MVT corollaries. L'Hôpital is powerful but hypothesis-bound and **stated without proof** here.

## Independent exercises

### A. Fluency

- **11.01:** Verify Rolle hypotheses and find \(c\) for \(f(x)=x^2-4\) on \([-2,2]\).
- **11.02:** MVT on \(f(x)=x^2\) on \([0,1]\): find \(c\).
- **11.03:** If \(f'(x)=0\) for all \(x\in(0,1)\), show \(f\) constant on \([0,1]\) (continuity at ends assumed).
- **11.04:** Bound \(|e^{0.5}-1|\) via MVT with \(|e^x|\le e^{0.5}\) on \([0,0.5]\)... give numeric bound \(\le0.5e^{0.5}\).
- **11.05:** Fermat fails at endpoint: \(f(x)=x\) on \([0,1]\), max at \(1\), \(f'=1\ne0\). Explain hypothesis.
- **11.06:** Cauchy MVT: \(f(x)=x^2,g(x)=x\) on \([0,1]\) gives which \(c\)?

### B. Understanding

- **11.07:** Prove Lagrange from Rolle by exhibiting \(g\) (§11.1).
- **11.08:** Why does \(f'\ge0\) not immediately give strictly increasing? Example where \(f'=0\) at a point yet strictly increasing (\(x^3\)).
- **11.09:** State L'Hôpital hypotheses and give a failure when \(f'/g'\) limit does not exist (\(f=x+\sin x\)-type \(\infty/\infty\) flavour: \((x+\sin x)/x\)).

### C. Error analysis

- **11.10:** Student applies MVT to \(f(x)=1/x\) on \([-1,1]\). Which hypotheses fail?
- **11.11:** Student concludes \(f'=0\) at interior max without differentiability (\(|x|\) min at \(0\)). Correct.

### D. Applications

- **11.12:** Show \(e^x\ge1+x\) for all real \(x\) via MVT/convexity argument (define \(g=e^x-1-x\), \(g'=e^x-1\) sign analysis).
- **11.13:** \(\ln(1+x)\le x\) for \(x>0\) via MVT on \(\ln\).
- **11.14:** Limit \(\lim_{x\to0}(\sin x)/x=1\) is standard (**stated**); L'Hôpital consistency check: \(\cos x/1\to1\). (No circularity: L'Hôpital stated, limit earlier flagged as standard.)

### E. Transfer and review

- **11.15:** Prove \(|f(b)-f(a)|\le M(b-a)\) from \(|f'|\le M\) (MVT).
- **11.16:** If \(f'=g'\) on interval, prove \(f-g\) constant.
- **11.17:** Mean value inequality trap: \(f(x)=x^{1/3}\) on \([-1,1]\) — hypotheses fail at \(0\) (not differentiable); MVT conclusion? Discuss.
- **11.18:** L'Hôpital: \(\lim_{x\to0}(e^x-1-x)/x^2=1/2\) using stated rule twice (flags: hypotheses checked each time).

### F. Optional challenge

- **11.19:** Prove Cauchy MVT from Rolle (§11.1 \(g\) construction) with hypotheses listed.
- **11.20:** Taylor preview: derive \(|R_1|\le \frac{M_2}{2}(x-a)^2\) shape from Cauchy MVT applied twice (**stated-as-derived**: full proof Ch. 12).

<!-- SOLUTIONS -->

**11.R1** Continuous on \([a,b]\), differentiable on \((a,b)\), \(f(a)=f(b)\Rightarrow\exists c\in(a,b):f'(c)=0\).

**11.R2** \(f'(c)=0\). EVT attainment at interior point is the input.

**11.R3** \(f\) constant on the interval.

**11.G1** \(f(1)=0=f(2)\); \(f'=2x-3=0\) at \(c=3/2\in(1,2)\).

**11.G2** MVT: \((\sin x-\sin y)= \cos(c)(x-y)\); \(|\cos c|\le1\).

**11.01** \(f(\pm2)=0\); \(f'=2x=0\) at \(c=0\).

**11.02** Secant slope \(1\); \(2c=1\Rightarrow c=1/2\).

**11.03** For \(x\in(0,1)\), MVT on \([0,x]\) (continuity on closed, differentiability inside): \(f(x)-f(0)=f'(c)x=0\).

**11.04** \(e^{0.5}-1=e^{c}\cdot0.5\) for some \(c\in(0,0.5)\); \(e^c\le e^{0.5}\); bound \(0.5e^{0.5}\approx0.824\). (True value \(\approx0.649\); bound valid, not sharp.)

**11.05** Fermat requires interior extremum; endpoint max gives no Fermat conclusion.

**11.06** Cauchy: \(f'(c)(1-0)=g'(c)(1-0)\Rightarrow2c=1\Rightarrow c=1/2\).

**11.07** §11.1 construction \(g(x)=f(x)-f(a)-K(x-a)\), \(K\) secant slope; \(g(a)=g(b)=0\); Rolle gives \(g'(c)=0\), i.e. \(f'(c)=K\).

**11.08** \(f'\ge0\) gives nondecreasing via MVT sign; strictness can fail (\(f\) constant on subinterval has \(f'=0\) there) — \(x^3\) shows \(f'(0)=0\) compatible with strict increase, so pointwise \(f'=0\) decides neither way alone.

**11.09** Hypotheses §11.2. \((x+\sin x)/x\to1\) exists, but \(f'/g'=(1+\cos x)/1\) has no limit: converse of L'Hôpital false; rule inapplicable, limit found by algebra (\(\sin x/x\to1\) stated).

**11.10** \(1/x\) discontinuous/not defined at \(0\in[-1,1]\); continuity on \([a,b]\) and differentiability on \((a,b)\) fail.

**11.11** Fermat needs differentiability at \(c\); \(|x|\) not differentiable at its minimiser \(0\). EVT still gives attainment; derivative conclusion unavailable.

**11.12** \(g(0)=0\); \(x>0\): \(g'>0\) \(\Rightarrow g>0\) (increasing, Ch. 11.2); \(x<0\): \(g'<0\) on \((x,0)\) \(\Rightarrow g(x)>g(0)=0\). Hence \(e^x\ge1+x\).

**11.13** \(\ln(1+x)-\ln1=\frac{x}{1+c}\) for \(c\in(0,x)\) (MVT, \((\ln)'=1/(1+\cdot)\) stated); \(\frac{x}{1+c}<x\).

**11.14** Both give \(1\); the standard limit was flagged as stated in Vol. 7; no new circularity introduced because L'Hôpital is only consistency-checked here, not used to prove \(\sin x/x\).

**11.15** \(f(b)-f(a)=f'(c)(b-a)\); absolute values.

**11.16** \((f-g)'=0\) everywhere \(\Rightarrow f-g\) constant by 11.03 pattern.

**11.17** \(f\) continuous on \([-1,1]\), differentiable except at \(0\) (vertical tangent). MVT conclusion \(f'(c)=1\) (secant slope \((1-(-1))/2\)) still holds with \(c\ne0\) appropriately — but the theorem *as stated* does not apply because differentiability on all of \((-1,1)\) fails. Direct solve: \(f'(c)=\frac13c^{-2/3}=1\Rightarrow c^{2/3}=1/3\Rightarrow c=\pm(1/3)^{3/2}\), so the conclusion happens to hold here — but hypothesis failure means MVT cannot be *cited* to prove it. (Stated honestly.)

**11.18** \(0/0\) forms; \(f'/g'=(e^x-1)/(2x)\to\) apply again: \(e^x/2\to1/2\). Hypotheses (differentiability, denominator derivative nonzero near \(0\)) hold on punctured neighbourhood. Rule **stated**, applications valid.

**11.19** \(K=\frac{f(b)-f(a)}{g_2(b)-g_2(a)}\) (denominator \(\ne0\) by hypothesis); \(h(x)=f(x)-f(a)-K(g_2(x)-g_2(a))\); \(h(a)=h(b)=0\); Rolle \(\Rightarrow h'(c)=0\Rightarrow f'(c)=Kg_2'(c)\), rearrange.

**11.20** Apply Cauchy MVT twice to \(f\) and quadratic auxiliaries starting from \(R_1(x)=f(x)-f(a)-f'(a)(x-a)\); full induction is Ch. 12 (**proved there**); here the shape \(R_n=O((x-a)^{n+1})\) with constant \(M_{n+1}/(n+1)!\) is announced.
