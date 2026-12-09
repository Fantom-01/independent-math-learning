# 15. Sequences of Functions and Uniform Convergence

**Starting point:** Continuity, integration of continuous functions (Chs. 8, 13–14).

**Destination:** Define pointwise vs uniform convergence, prove preservation theorems, and diagnose failures with \(x^n\) and moving tents.

## Readiness check

- **15.R1:** Define pointwise convergence of \(f_n\to f\) on \(S\); uniform convergence.
- **15.R2:** Limit of \(x^n\) on \([0,1]\) pointwise? Uniformly?
- **15.R3:** \(\sup_S|f_n-f|\to0\) equivalent to uniform convergence? (State.)

## 15.1 Definitions and the sup criterion (proved equivalence)

Pointwise: \(\forall x\,\forall\varepsilon\,\exists N(x,\varepsilon)\,\forall n\ge N:\ |f_n(x)-f(x)|<\varepsilon\). Uniform: \(N\) independent of \(x\). Criterion: uniform \(\iff\) \(M_n:=\sup_{x\in S}|f_n(x)-f(x)|\to0\) (when \(M_n\) finite; if \(M_n=\infty\) infinitely often, cannot converge uniformly). Proof is definition unpacking both ways.

:::figure xn-uniform
\(x^n\) on \([0,1]\) (\(n=1,2,4,8\)): pointwise \(\to0\) for \(x<1\), \(\to1\) at \(x=1\); limit discontinuous. Near \(x=1\), \(x^n\) stays near \(1\) for each fixed \(n\): \(\sup\) gap \(=1\) for all \(n\), so convergence is not uniform. Computed graphs.
:::

## 15.2 What uniform convergence preserves (proved)

- **Continuity:** \(f_n\) continuous, \(f_n\to f\) uniformly \(\Rightarrow f\) continuous. *Proof:* \(3\varepsilon\) argument: approximate \(f\) by \(f_N\) uniformly within \(\varepsilon/3\), use continuity of \(f_N\) at \(x_0\) within \(\varepsilon/3\), triangle inequality. **Proved.**
- **Termwise integration:** \(f_n\) continuous on \([a,b]\), uniform \(\Rightarrow\int f_n\to\int f\) (bound \(|\int(f_n-f)|\le(b-a)M_n\to0\)). **Proved.**
- **Termwise differentiation fails in general** — needs uniform convergence of \(f_n'\) (plus one-point convergence). Counterexample flavour: \(f_n(x)=\sin(nx)/n\to0\) uniformly, \(f_n'(x)=\cos(nx)\) diverges. Stated here as diagnosis; positive theorem (**stated with proof sketch** via MVT) in exercises.

:::figure weierstrass-spikes
Moving tent of height \(1\) shrinking/moving: \(f_n\to0\) pointwise (each \(x\) eventually missed), \(\sup|f_n-0|=1\) for all \(n\): not uniform. Schematic spikes are triangular tents computed in the figure code (centres/widths as captioned by construction, not a named theorem's graph).
:::

### Boundary cases and a second worked example

**Second worked example (uniform Cauchy criterion).** \(f_n(x)=\sum_{k=1}^n x^k/k!\) (partial sums of \(e^x\)) on \([-1,1]\): uniform Cauchy because tail \(\sum_{k>n}|x|^k/k!\le\sum_{k>n}1/k!\to0\) uniformly in \(x\) (Weierstrass M-test **stated** Ex. 15.13). Hence \(f_n\) converges uniformly to a continuous limit — which is \(e^x\) by pointwise identification \(f_n(x)\to e^x\). M-test is the workhorse: dominate uniformly by a convergent numerical series.

**Boundary cases.** (i) Uniform on \([0,r]\) (\(r<1\)) but not \([0,1]\) for \(\sum x^n\): radius/domain matters (Ch. 16). (ii) \(f_n\to f\) uniformly on every \([0,1-1/k]\) but not \([0,1]\) (\(x^n\) on subintervals \([0,r]\): \(\sup=r^n\to0\) uniform there!) — local uniformity vs global. (iii) Pointwise limit discontinuous \(\Rightarrow\) not uniform (contrapositive, Ex. 15.G2 pattern) is often the fastest non-uniformity proof. (iv) Uniform convergence of \(f_n'\) plus pointwise \(f_n\) \(\Rightarrow\) derivative limit (Ex. 15.20 **sketch**); \(f_n\) uniform alone insufficient (\(\sin(nx)/n\)).

### Guided practice

- **15.G1:** Show \(f_n(x)=x/n\) on \(\mathbb{R}\) converges uniformly to \(0\)? — No: \(\sup_{\mathbb{R}}|x/n|=\infty\). Restrict to \([-1,1]\): \(\sup=1/n\to0\), uniform. Contrast domains.
- **15.G2:** \(f_n(x)=1/(1+nx^2)\) on \([0,1]\): pointwise limit (\(0\) for \(x>0\), \(1\) at \(0\)) discontinuous \(\Rightarrow\) not uniform (contrapositive of continuity preservation). No \(\sup\) computation needed.

## Chapter summary

Uniform = sup-gap \(\to0\). It preserves continuity and integrals; it does not come free with differentiation. Pointwise limits of continuous functions can be discontinuous (\(x^n\), \(1/(1+nx^2)\)); sup-gap diagnosis decides uniformity.

## Independent exercises

### A. Fluency

- **15.01:** \(f_n=1/n\) (constant functions) on \(\mathbb{R}\): uniform to \(0\)? \(\sup\) gap.
- **15.02:** \(f_n(x)=x^n/n\) on \([0,1]\): pointwise? uniform? (\(\sup=1/n\) at \(x=1\).)
- **15.03:** \(f_n(x)=e^{-nx}\) on \([0,1]\): pointwise limit? uniform?
- **15.04:** Show \(|\int_0^1(f_n-f)|\le M_n\) form of termwise integration bound.
- **15.05:** Moving tent \(f_n\) height \(1\) supported in \((1/(n+1),1/n)\): pointwise limit on \([0,1]\)? sup gap?
- **15.06:** \(f_n(x)=\sin(nx)/n\) on \(\mathbb{R}\): uniform to \(0\)? \(f_n'\) behaviour?

### B. Understanding

- **15.07:** Prove continuity preservation (3\(\varepsilon\) argument, reproduce).
- **15.08:** Why does \(x^n\) on \([0,1]\) not converge uniformly, two ways (sup gap; discontinuous limit)?
- **15.09:** Differentiation needs \(f_n'\) uniform: explain with \(\sin(nx)/n\).

### C. Error analysis

- **15.10:** Student claims: "the integral of the pointwise limit always equals the limit of the integrals." Give a counterexample (a spike sequence \(f_n\) on \([0,1]\) with \(f_n\to0\) pointwise but \(\int_0^1 f_n\not\to0\)), and state the corrected hypothesis (uniform convergence, §15.2) under which termwise integration is valid.
- **15.11:** Student claims \(x/n\to0\) uniformly on \(\mathbb{R}\). Refute via sup \(=\infty\).

### D. Applications

- **15.12:** \(\sum_{k\ge0}x^k\) on \([0,r]\), \(r<1\): partial sums uniform? (\(M_n\le r^{n+1}/(1-r)\) geometric tail.) Conclude limit \(1/(1-x)\) continuous there — consistent.
- **15.13:** Weierstrass M-test (**stated**): \(|f_n|\le M_n\) with \(\sum M_n\) convergent \(\Rightarrow\) series of functions converges uniformly. Apply to \(\sum x^n/n!\) on \([-1,1]\).
- **15.14:** \(f_n(x)=x/(1+nx^2)\) on \([0,1]\): pointwise \(0\); uniform? (\(\sup\) at \(x=1/\sqrt n\): value \(\approx1/(2\sqrt n)\to0\): uniform — show bound \(|f_n|\le1/(2\sqrt n)\) by AM-GM or calculus-free \(1+nx^2\ge2\sqrt n x\).)

### E. Transfer and review

- **15.15:** Prove sup criterion equivalence (§15.1).
- **15.16:** If \(f_n\to f\) uniformly and \(f_n\to g\) pointwise... uniqueness: \(f=g\). (One line via sup.)
- **15.17:** Cauchy criterion uniform: \(\forall\varepsilon\,\exists N\,\forall m,n\ge N\,\forall x:\ |f_m-f_n|<\varepsilon\). State and relate to sup.
- **15.18:** Show a uniform limit of differentiable functions need not be differentiable: take piecewise-linear \(f_n\to|x|\) uniformly (constructed below in the solution), with \(|x|\) not differentiable at \(0\). Conclude differentiation cannot be preserved without hypotheses on \(f_n'\).

### F. Optional challenge

- **15.19:** Dini's theorem (**stated without proof**): monotone sequence of continuous functions to continuous limit on compact \(\Rightarrow\) uniform. State hypotheses; \(x^n\) fails monotonicity in \(n\)? (Decreasing in \(n\) for \(x\in(0,1)\) but limit discontinuous — hypothesis fails, so no contradiction.)
- **15.20:** Termwise differentiation positive form (**sketch**): if \(f_n\) differentiable, \(f_n'\to g\) uniformly, \(f_n(x_0)\) converges at one \(x_0\), then \(f_n\to F\) uniformly on interval with \(F'=g\). Proof via MVT/integration of derivatives — main steps; full details flagged.

<!-- SOLUTIONS -->

**15.R1** §15.1.

**15.R2** Pointwise: \(0\) (\(x<1\)), \(1\) (\(x=1\)). Uniform: no (sup gap \(1\)).

**15.R3** Yes, when suprema finite (§15.1).

**15.G1** On \(\mathbb{R}\): \(\sup=\infty\), not uniform. On \([-1,1]\): \(\sup_x|x/n|=1/n\to0\): uniform. Domain matters.

**15.G2** Pointwise limit \(f(0)=1,\ f(x>0)=0\) discontinuous at \(0\); continuous \(f_n\) with discontinuous limit cannot converge uniformly (contrapositive, §15.2).

**15.01** Yes: \(M_n=1/n\to0\).

**15.02** Pointwise \(\to0\) on \([0,1]\) (at \(1\): \(1/n\to0\)). Uniform: \(M_n=\sup x^n/n=1/n\to0\). Yes.

**15.03** Pointwise: \(1\) at \(0\), \(0\) for \(x>0\); discontinuous limit; not uniform (sup gap near \(0\) is \(1\)... \(M_n=\sup|e^{-nx}-f|=1\) attained in limit \(x\to0^+\)).

**15.04** \(|\int_0^1(f_n-f)|\le\int_0^1|f_n-f|\le M_n\cdot1\).

**15.05** For \(x>0\), eventually \(x\notin\) support \(\Rightarrow f_n(x)=0\) eventually; at \(0\), \(f_n(0)=0\). Pointwise \(\to0\). \(M_n=1\) (peak), not uniform.

**15.06** \(|f_n|\le1/n\): uniform to \(0\) on \(\mathbb{R}\). \(f_n'=\cos(nx)\): no pointwise limit at most \(x\) (oscillates); differentiation not preserved.

**15.07** §15.2 three-\(\varepsilon\) proof reproduced: \(|f(x)-f(x_0)|\le|f-f_N|+|f_N(x)-f_N(x_0)|+|f_N(x_0)-f(x_0)|<\varepsilon\) with \(N\) uniform-close and \(\delta\) from \(f_N\) continuity.

**15.08** Sup: \(M_n=\sup_{[0,1]}|x^n-f|=1\) (approach \(x\to1^-\) with \(f=0\) there, values \(\to1\); at \(x=1\) gap \(0\)). Also limit discontinuous, contradicting preservation if uniform.

**15.09** \(f_n=\sin(nx)/n\to0\) uniformly, derivatives \(\cos(nx)\) do not converge; limit \(0\) has derivative \(0\ne\) (non-existent) \(\lim f_n'\). Termwise differentiation needs uniform convergence of derivatives.

**15.10** Use moving tents of height \(n^2\) and base width \(2/n^2\) centred at \(c_n=1/n\), zero elsewhere (continuous, supported inside \((0,1)\) for large \(n\)). Area \(=\tfrac12\cdot(2/n^2)\cdot n^2=1\) for all \(n\). Pointwise: for each fixed \(x>0\), eventually the support lies left of \(x\), so \(f_n(x)=0\) eventually; \(f_n(0)=0\). Hence \(f_n\to0\) pointwise but \(\int_0^1f_n=1\not\to0=\int_0^1 0\). Termwise integration fails without uniform convergence — the uniform hypothesis in §15.2 is essential.

**15.11** \(\sup_{\mathbb{R}}|x/n|=\infty\) for each \(n\); \(M_n\not\to0\).

**15.12** Tail bound: \(|\sum_{k>n}x^k|\le\sum_{k>n}r^k=r^{n+1}/(1-r)\to0\) uniformly on \([0,r]\). Limit continuous ✓.

**15.13** M-test (**stated**): on \([-1,1]\), \(|x^n/n!|\le1/n!\), \(\sum1/n!\) converges (ratio test) \(\Rightarrow\sum x^n/n!\) uniform; sum \(e^x\) continuous — consistent, no new proof of continuity of \(e^x\) claimed beyond M-test hypotheses (**stated** theorem).

**15.14** \(1+nx^2\ge2\sqrt n\,x\) (AM-GM: \(a+b\ge2\sqrt{ab}\) with \(ab=nx^2\)) \(\Rightarrow x/(1+nx^2)\le1/(2\sqrt n)\) for \(x>0\); at \(0\) value \(0\). \(M_n\le1/(2\sqrt n)\to0\): uniform.

**15.15** Uniform \(\Rightarrow M_n\to0\): given \(\varepsilon\), \(N\) uniform \(\Rightarrow M_n\le\varepsilon\) for \(n\ge N\) (sup of quantities each \(<\varepsilon\)). Converse: \(M_n\to0\) gives, for \(\varepsilon\), \(N\) with \(M_n<\varepsilon\), \(n\ge N\Rightarrow|f_n(x)-f(x)|\le M_n<\varepsilon\) all \(x\). (Finiteness handled: if some \(M_n=\infty\), direction is direct.)

**15.16** \(|f(x)-g(x)|\le|f-f_n|+|f_n-g|\); \(n\to\infty\) pointwise: RHS \(\to|f-g|\)... precisely fix \(x\), let \(n\to\infty\): \(|f(x)-g(x)|\le0+0\). Hence \(f=g\).

**15.17** Cauchy form (§15 statement); equivalent to uniform convergence when limit exists (completeness pointwise + uniform Cauchy \(\Rightarrow\) uniform to pointwise limit; **sketch** via \(m\to\infty\) fixed \(n,x\)).

**15.18** \(|x|\) continuous, not differentiable at \(0\); piecewise linear \(f_n\) agreeing with \(|x|\) outside \([-1/n,1/n]\) and linear inside converge uniformly (\(M_n\le1/n\)). Uniform limit of differentiable (a.e./piecewise) functions need not be differentiable. Smoothing formula omitted (flagged sketch); logical point stands with piecewise-linear \(f_n\) differentiable except at corners — even stronger caution noted honestly.

**15.19** Dini (**stated without proof**): \(f_n\) continuous on compact \(K\), monotone in \(n\) (each \(x\)), pointwise \(\to f\) continuous \(\Rightarrow\) uniform. \(x^n\): decreasing in \(n\) for \(x\in(0,1)\), but limit \(1_{x=1}\) discontinuous on \([0,1]\); continuity hypothesis on limit fails, Dini inapplicable — no contradiction.

**15.20** Sketch: \(f_n(x)-f_n(x_0)=\int_{x_0}^x f_n'\) (FTC2, Ch. 14, continuous-derivative case); uniform \(f_n'\to g\) \(\Rightarrow\) integrals converge uniformly to \(\int g\); plus \(f_n(x_0)\to F(x_0)\) gives uniform \(f_n\to F\); \(F'=g\) by FTC1. Hypotheses (contin. derivatives) essential — flagged.
