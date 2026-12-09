# 8. Continuity and Discontinuities

**Starting point:** \(\varepsilon\)-\(\delta\) language (Ch. 1), topology of \(\mathbb{R}\) (Ch. 7).

**Destination:** Prove continuity from the definition, classify discontinuities, and use sequential continuity correctly.

## Readiness check

- **8.R1:** Write the \(\varepsilon\)-\(\delta\) definition of \(f\) continuous at \(x_0\).
- **8.R2:** Is \(f(x)=x^2\) continuous at \(2\)? Give \(\delta(\varepsilon)\) or argue via limits.
- **8.R3:** Define right-continuity at \(x_0\).

## 8.1 Definition and sequential criterion

\(f\) defined near \(x_0\) is **continuous at \(x_0\)** if \(\forall\varepsilon>0\,\exists\delta>0\,\forall x:\ |x-x_0|<\delta\Rightarrow|f(x)-f(x_0)|<\varepsilon\). **Sequential criterion (proved for \(\mathbb{R}\to\mathbb{R}\)):** \(f\) continuous at \(x_0\) iff \(x_n\to x_0\Rightarrow f(x_n)\to f(x_0)\) for every sequence. \((\Rightarrow)\) is direct; \((\Leftarrow)\) by contrapositive using the negation (Ch. 1): if discontinuous at \(x_0\), some \(\varepsilon_0\) has points arbitrarily close with \(|f(x)-f(x_0)|\ge\varepsilon_0\); choose \(x_n\) within \(1/n\) to build a counterexample sequence.

Continuity on a set means at every point of the set (one-sided at endpoints relative to the domain).

### Worked example: \(f(x)=x^2\) at \(x_0=2\)

\(|x^2-4|=|x-2||x+2|\). Restrict \(\delta\le1\) so \(|x+2|\le5\); then \(|x^2-4|<5\delta\). Given \(\varepsilon>0\) take \(\delta=\min(1,\varepsilon/5)\). The \(\min\) trick — first confine, then estimate — is the standard polynomial proof pattern.

:::figure continuity-epsilon-delta
At \(x_0=1\) for \(f(x)=x^2-1\), \(\varepsilon=0.9\) is met by \(\delta=0.4\): the \(\delta\)-band around \(1\) maps into the \(\varepsilon\)-band around \(0\). Smaller \(\varepsilon\) may need smaller \(\delta\) — pointwise, \(\delta\) may depend on \(x_0\).
:::

## 8.2 Algebra and composition (proved via sequential criterion or \(\varepsilon\)-\(\delta\))

Sums, products, quotients (\(g(x_0)\ne0\)), and compositions of continuous functions are continuous. Polynomials and rational functions are continuous on their domains; \(\sin,\cos,\exp,\log\) continuity is assumed from Volume 7 constructions (**stated**; their limits were established there — flagged here).

## 8.3 Discontinuity types

At \(x_0\) where \(f\) defined: **removable** if \(\lim_{x\to x_0}f(x)\) exists finite but \(f(x_0)\) differs/absent limit mismatch fixable by redefinition; **jump** if both one-sided limits exist finite but unequal; **essential** otherwise (oscillation like \(\sin(1/x)\) at \(0\), or infinite blow-up like \(1/x\)).

:::figure discontinuity-types
Left: jump discontinuity (\(x\) for \(x<0\), \(x+1\) for \(x\ge0\)) — one-sided limits \(0\) and \(1\). Right: \(\sin(1/x)\), essential oscillation with no one-sided limit at \(0\). Both computed from the named functions (right panel omits \(|x|<0.05\) where oscillation is too rapid to draw faithfully — axis values still exact).
:::

Common mistake: "\(f\) continuous at \(x_0\)" requires \(f\) defined at \(x_0\) and limit equals value; a limit existing nearby is not enough.

### Boundary cases and a second worked example

**Second worked example (sequential test in action).** Prove \(\sin x\) continuous at \(0\) sequentially: assume \(x_n\to0\); then \(\sin x_n\to\sin0=0\) by standard limit \(\sin h/h\to1\) (**stated** Vol. 7) and squeeze \(|\sin x_n|\le|x_n|\) (**stated** \(|\sin t|\le|t|\)): \(|\sin x_n-\sin0|\le|x_n|\to0\). Sequential criterion then gives continuity — no \(\delta\) needed once squeeze for \(\sin\) is available. Boundary: the estimate \(|\sin t|\le|t|\) for all real \(t\) is exactly what fails for \(\sin(1/x)\)-type oscillation at the level of limits (Ex. 8.10 sequences).

**Boundary cases.** (i) \(f\) defined only on one side of \(x_0\) in its domain: continuity is relative to domain (one-sided at endpoints). (ii) Removable discontinuity is the only type fixable by redefining one value. (iii) \(f(x)=x^2\sin(1/x)\) continuous at \(0\) (squeeze, Ex. 8.16) but derivative discontinuous there (Ch. 10) — continuity of \(f\) vs \(f'\) separate. (iv) Composition needs \(f\) continuous *at* \(g(x_0)\), not merely somewhere (Ex. 8.09 constant-\(g\) counterexample shows hypothesis sharpness in one direction).

### Guided practice

- **8.G1:** Prove \(f(x)=1/x\) continuous at \(x_0=2\) with explicit \(\delta(\varepsilon)\).
- **8.G2:** Classify the discontinuity of \(f(x)=\sin(1/x)\) (define \(f(0)=0\)) at \(0\) using sequences \(x_n=1/(2\pi n)\) and \(1/(2\pi n+\pi/2)\).

## Chapter summary

Continuity is \(\varepsilon\)-\(\delta\) (equivalently sequential in \(\mathbb{R}\)). Algebra/composition preserve it. Removable/jump/essential discontinuities are distinguished by one-sided limits; \(\sin(1/x)\) shows limits can fail by oscillation, not just by mismatch.

## Independent exercises

### A. Fluency

- **8.01:** Prove \(f(x)=3x+1\) continuous everywhere (\(\delta=\varepsilon/3\)).
- **8.02:** Classify at \(0\): \(f(x)=x^2/x\) for \(x\ne0\), \(f(0)=5\).
- **8.03:** Classify at \(0\): \(f(x)=1\) if \(x<0\), \(2\) if \(x\ge0\) (jump? value?).
- **8.04:** Show \(f(x)=|x|\) continuous at \(0\) directly.
- **8.05:** Is \(f(x)=\lfloor x\rfloor\) continuous at \(1\)? At \(1/2\)?
- **8.06:** Prove \(f(x)=x^3-2x\) continuous at \(1\) (factor or bound).

### B. Understanding

- **8.07:** Prove the sequential criterion \((\Leftarrow)\) direction carefully (§8.1 sketch — reproduce with negation).
- **8.08:** Why must \(\delta\) be allowed to depend on \(x_0\)? Contrast with uniform continuity (Ch. 9) via \(1/x\).
- **8.09:** Composition: give a continuous \(g\) and \(f\) discontinuous at \(g(x_0)\) with \(f\circ g\) continuous — why no contradiction?

### C. Error analysis

- **8.10:** Student: "\(\lim_{x\to0}\sin(1/x)=0\) since \(\sin\) is bounded and \(1/x\) ... " Refute with sequences.
- **8.11:** Student finds \(\delta\) for one \(\varepsilon\) and declares continuity. Correct the quantifiers.

### D. Applications

- **8.12:** Prove \(f(x)=e^x\) continuity at \(0\) *assuming* \(\lim_{h\to0}e^h=1\) (stated from Vol. 7): composition/algebra step only.
- **8.13:** Thomae-type function: \(f(x)=1/q\) if \(x=p/q>0\) in lowest terms, \(f(x)=0\) if \(x\) irrational or \(x\le0\). Prove \(f\) is discontinuous at each rational \(x_0>0\) (use irrational sequences \(x_n\to x_0\) with \(f(x_n)=0\ne f(x_0)\)).
- **8.14:** Prove quotient rule continuity: \(f/g\) continuous where \(g\ne0\) (sequential criterion).

### E. Transfer and review

- **8.15:** Prove: continuous at \(x_0\) \(\Rightarrow\) \(|f|\) continuous at \(x_0\) (reverse triangle).
- **8.16:** \(f(x)=x^2\sin(1/x)\), \(f(0)=0\): prove continuous at \(0\) by squeeze (\(|f|\le x^2\)).
- **8.17:** Show \(f(x)=1/x\ (x\ne0), f(0)=0\) discontinuous at \(0\) (essential/infinite type).
- **8.18:** Right-continuous but not left at \(0\): example and one-sided \(\varepsilon\)-\(\delta\) statement.

### F. Optional challenge

- **8.19:** Prove the set of discontinuities of a monotone function on \([a,b]\) is countable (**stated sketch**: jumps sum \(\le f(b)-f(a)\); only finitely many jumps \(>1/k\) for each \(k\)). Flag proof level honestly.
- **8.20:** Dirichlet function \(1_{\mathbb{Q}}\): discontinuous everywhere. Prove via sequences (rationals and irrationals both \(\to x_0\)).

<!-- SOLUTIONS -->

**8.R1** As in §8.1.

**8.R2** Yes: §8.1 pattern with \(x_0=2\): \(|x^2-4|=|x-2||x+2|\), \(\delta=\min(1,\varepsilon/5)\) works (\(|x+2|\le5\) when \(\delta\le1\) near \(2\) up to \(|x-2|<1\)).

**8.R3** \(\forall\varepsilon>0\,\exists\delta>0\,\forall x\in(x_0-\delta,x_0]:\) ... precisely \(x_0\le x<x_0+\delta\Rightarrow|f(x)-f(x_0)|<\varepsilon\).

**8.G1** \(|1/x-1/2|=|x-2|/(2|x|)\). For \(|x-2|<1\), \(|x|>1\), so \(<|x-2|/2<\varepsilon\) if \(\delta=\min(1,2\varepsilon)\).

**8.G2** \(x_n=1/(2\pi n)\to0\), \(f=0\); \(y_n=1/(2\pi n+\pi/2)\to0\), \(f=1\). Sequential limits differ \(\Rightarrow\) no limit \(\Rightarrow\) essential discontinuity at \(0\) (even though \(f(0)=0\) matches one sequence).

**8.01** \(|(3x+1)-(3x_0+1)|=3|x-x_0|<\varepsilon\) if \(\delta=\varepsilon/3\).

**8.02** For \(x\ne0\), \(f=x\to0\); \(f(0)=5\ne0\): removable discontinuity (redefine \(f(0)=0\) fixes).

**8.03** Jump (one-sided limits \(1\) vs \(2\) unequal); value \(2\) equals right limit.

**8.04** \(||x|-|0||=|x|<\varepsilon\) if \(\delta=\varepsilon\).

**8.05** At \(1\): jump discontinuity (left limit \(0\), value/right \(1\)). At \(1/2\): continuous (locally constant \(0\)).

**8.06** \(|x^3-2x-(1-2)|=|x-1||x^2+x-1|\); for \(|x-1|<1\), \(|x^2+x-1|\le\) bounded by \(5\) say; \(\delta=\min(1,\varepsilon/5)\).

**8.07** Suppose sequential continuity holds but \(f\) discontinuous at \(x_0\): some \(\varepsilon_0>0\) and for each \(n\) a point \(x_n\) with \(|x_n-x_0|<1/n\) and \(|f(x_n)-f(x_0)|\ge\varepsilon_0\). Then \(x_n\to x_0\) but \(f(x_n)\not\to f(x_0)\), contradiction.

**8.08** For \(1/x\) at \(x_0\to0^+\), required \(\delta\) shrinks with \(x_0\) (steeper graph). Pointwise continuity allows \(\delta(x_0,\varepsilon)\); uniform (Ch. 9) forbids dependence on \(x_0\).

**8.09** Example: \(g\equiv0\) constant (continuous), \(f=\sin(1/x)\) discontinuous at \(0=g(x)\); \(f\circ g\) constant \(f(0)\) is continuous. Composition theorem needs \(f\) continuous *at* \(g(x_0)\) (or \(g\) constant-type exceptions); no contradiction.

**8.10** \(x_n=1/(2\pi n)\Rightarrow f=0\); \(y_n=1/(2\pi n+\pi/2)\Rightarrow f=1\). Different sequential limits, no limit. Boundedness of \(\sin\) does not force limit \(0\).

**8.11** Continuity is \(\forall\varepsilon\,\exists\delta\). One \(\varepsilon\) shows nothing; must produce \(\delta(\varepsilon)\) for arbitrary given \(\varepsilon>0\).

**8.12** \(e^{x_0+h}=e^{x_0}e^h\) (exponent law, Vol. 7); \(|e^{x_0+h}-e^{x_0}|=e^{x_0}|e^h-1|<\varepsilon\) for \(|h|\) small since \(e^h\to1\) assumed. Hence continuous everywhere given the stated limit.

**8.13** At rational \(x_0=p/q>0\), \(f(x_0)=1/q>0\). Choose irrationals \(x_n\to x_0\); then \(f(x_n)=0\not\to1/q\), so \(f\) is discontinuous at \(x_0\) by the sequential criterion. (Remark: \(f\) is in fact continuous at irrationals — proof: rationals in a bounded interval with denominator \(<1/\varepsilon\) are finite in number, so some \(\delta\)-neighbourhood of an irrational \(x_0\) contains none of them; flag: continuity at irrationals stated here as remark, discontinuity at rationals proved as asked.)

**8.14** Sequential: \(x_n\to x_0\Rightarrow f(x_n)\to f(x_0), g(x_n)\to g(x_0)\ne0\); algebra of sequence limits (Ch. 4) gives \((f/g)(x_n)\to f(x_0)/g(x_0)\). Hence continuous by sequential criterion.

**8.15** \(\bigl||f(x)|-|f(x_0)|\bigr|\le|f(x)-f(x_0)|<\varepsilon\) for \(|x-x_0|<\delta\).

**8.16** \(|x^2\sin(1/x)|\le x^2\to0\); sequential squeeze; \(f(0)=0\). Continuous at \(0\) (though not differentiable there — Ch. 10 remark).

**8.17** \(x_n=1/n\to0\), \(f(x_n)=n\to\infty\); no finite limit. Essential (infinite) discontinuity.

**8.18** Take \(f(x)=1\) for \(x<0\), \(f(x)=0\) for \(x\ge0\). At \(0\): right-hand limit \(0=f(0)\) (constant \(0\) on \([0,\delta)\) for any \(\delta\)), so \(f\) is right-continuous at \(0\); left-hand limit is \(1\ne0\), so \(f\) is not left-continuous, hence discontinuous at \(0\). Right-continuity is the \(\varepsilon\)-\(\delta\) condition restricted to \(x\in[0,\delta)\).

**8.19** Monotone \(f\) on \([a,b]\): at each interior \(x\), \(f(x^-)\le f(x)\le f(x^+)\) exist (sup/inf of values); jump \(j(x)=f(x^+)-f(x^-)\ge0\). Sum of jumps over any finite set \(\le f(b)-f(a)\); hence \(\{x:j(x)>1/k\}\) finite for each \(k\); discontinuities \(=\) countable union over \(k\) of finite sets \(=\) countable. **Sketch-level**: one-sided limit existence uses monotone convergence (Ch. 4) — main steps given, details flagged.

**8.20** At any \(x_0\): rationals \(r_n\to x_0\) with \(f=1\); irrationals \(s_n\to x_0\) with \(f=0\). Sequential limits \(1\ne0\); discontinuous everywhere.
