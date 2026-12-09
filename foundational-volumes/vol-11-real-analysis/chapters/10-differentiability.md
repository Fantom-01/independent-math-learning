# 10. Differentiability

**Starting point:** Continuity (Ch. 8); limits of difference quotients (Vol. 7 informal, now rigorous).

**Destination:** Define derivative rigorously, prove algebra/composition rules, and separate differentiability from continuity with sharp counterexamples.

## Readiness check

- **10.R1:** Define \(f'(x_0)\) as a limit.
- **10.R2:** Does differentiable at \(x_0\) imply continuous at \(x_0\)? Sketch.
- **10.R3:** Is \(|x|\) differentiable at \(0\)? Why not?

## 10.1 Definition, one-sided derivatives, algebra

\(f'(x_0)=\lim_{h\to0}\frac{f(x_0+h)-f(x_0)}{h}\) when the limit exists (two-sided). One-sided derivatives \(f'_-,f'_+\) (one-sided \(h\)). **Theorem (proved).** Differentiable at \(x_0\) \(\Rightarrow\) continuous at \(x_0\): \(f(x_0+h)-f(x_0)=h\cdot\frac{f(x_0+h)-f(x_0)}h\to0\cdot f'(x_0)=0\).

**Algebra/composition (stated with proof sketches via limit algebra, Ch. 4):** sum, product, quotient (\(g(x_0)\ne0\)), chain rule: if \(f\) differentiable at \(g(x_0)\) and \(g\) at \(x_0\), then \((f\circ g)'(x_0)=f'(g(x_0))g'(x_0)\). The naive difference-quotient multiplication proof has a gap when \(g(x_0+h)=g(x_0)\) (division by zero in intermediate step); the correct proof uses the \(o(h)\) form \(g(x_0+h)=g(x_0)+g'(x_0)h+o(h)\). Flagged here; the \(o(h)\) characterisation: differentiable iff \(f(x_0+h)=f(x_0)+f'(x_0)h+\varepsilon(h)h\) with \(\varepsilon(h)\to0\).

### Worked example: \(|x|\) not differentiable at \(0\)

Right difference quotient: \(h>0\): \((|h|-0)/h=1\). Left: \(h<0\): \(|h|/h=-1\). One-sided limits differ \(\Rightarrow\) derivative at \(0\) does not exist (but \(|x|\) is continuous there).

:::figure corner-nondifferentiable
\(|x|\) has a corner at \(0\): left slope \(-1\), right slope \(+1\). Continuity holds; differentiability fails — the standard separation example, computed exactly.
:::

## 10.2 Differentiable but badly behaved derivative

\(f(x)=x^2\sin(1/x)\) (\(f(0)=0\)) is differentiable everywhere: at \(0\), difference quotient \(=x\sin(1/x)\to0\), so \(f'(0)=0\); off \(0\), \(f'(x)=2x\sin(1/x)-\cos(1/x)\), discontinuous at \(0\). So derivatives need not be continuous (but they do have Darboux property, Ch. 9 Ex. 9.19, **stated**).

Also \(f(x)=x^{1/2}\) at \(0^+\): infinite derivative (vertical tangent) — derivative does not exist finite; \(x\mapsto x^2\) at \(0\) has zero derivative with horizontal tangent.

### Boundary cases and a second worked example

**Second worked example (one-sided derivatives decide).** Clean case: \(f(x)=|x-1|\) at \(x_0=1\): difference quotient for \(h>0\) is \(1\), for \(h<0\) is \(-1\) (shift \(|x|\) case). Hence not differentiable at \(1\), differentiable elsewhere with \(f'(x)=\pm1\) by side — derivative function is the sign function off \(1\), discontinuous at \(1\) where it does not exist. This mirrors \(x^2\sin(1/x)\) (exists everywhere, discontinuous derivative) — two distinct ways \(f'\) can misbehave at a point.

**Boundary cases.** (i) \(f'(x_0)=0\) does not imply local extremum (\(x^3\) at \(0\), Ex. 10.17). (ii) Infinite one-sided derivative (\(x^{1/2}\) at \(0^+\)) is not differentiability in the finite sense. (iii) Differentiability at endpoints of \([a,b]\) means one-sided derivative relative to interval (Ch. 11 Rolle hypotheses). (iv) \(f\) differentiable everywhere \(\Rightarrow\) continuous everywhere (proved), converse false (\(|x|\)).

### Guided practice

- **10.G1:** Prove \(\frac{d}{dx}x^n=nx^{n-1}\) at \(x_0\) for \(n=2,3\) directly from the definition (factor \(h\)), general \(n\) stated.
- **10.G2:** Show \(f(x)=\sqrt{|x|}\) is not differentiable at \(0\) (difference quotient unbounded).

## Chapter summary

Differentiability is existence of the difference-quotient limit; it implies continuity, strictly stronger. Algebra and chain rule hold (chain proof needs \(o(h)\) care). Corners kill differentiability; \(x^2\sin(1/x)\) shows derivatives can be discontinuous.

## Independent exercises

### A. Fluency

- **10.01:** Compute derivative of \(x^2-3x\) at \(x_0=2\) from definition.
- **10.02:** Left/right derivatives of \(|x+1|\) at \(-1\)?
- **10.03:** Is \(f(x)=x+|x|\) differentiable at \(0\)? One-sided quotients.
- **10.04:** Derivative of \(\sin x\) at \(0\) from definition uses \(\lim_{h\to0}\sin h/h=1\) (**stated** from Vol. 7): compute.
- **10.05:** Show \(f(x)=5\) (constant) has derivative \(0\) everywhere.
- **10.06:** \(f(x)=x\) for \(x\ne0\), \(f(0)=1\): differentiable at \(0\)? Continuous?

### B. Understanding

- **10.07:** Prove differentiable \(\Rightarrow\) continuous (reproduce).
- **10.08:** Why is the elementary chain-rule proof incomplete? State the \(o(h)\) fix.
- **10.09:** Continuous \(\not\Rightarrow\) differentiable: two examples with different failure modes (corner; infinite slope \(\sqrt{|x|}\)).

### C. Error analysis

- **10.10:** Student: "\(f'(0)\) exists because \(|x|\) has slopes \(\pm1\)." Correct via one-sided limits.
- **10.11:** Student differentiates \(1/x\) at \(0\) by formula. What fails?

### D. Applications

- **10.12:** Tangent line to \(y=x^2\) at \((2,4)\): equation via derivative \(4\).
- **10.13:** Chain rule: derivative of \(\sin(x^2)\) at \(x=0\) via stated chain rule (needs \(\cos\) at \(0\), \(\sin h/h\to1\) ingredients flagged).
- **10.14:** Show \(f(x)=|x|^3\) differentiable at \(0\) with \(f'(0)=0\) (quotient \(|h|^2\to0\) with sign).

### E. Transfer and review

- **10.15:** Product rule at a point from definition for \(x\cdot x^2\) explicitly.
- **10.16:** Prove \(f(x)=x^2\sin(1/x)\) differentiable at \(0\) with \(f'(0)=0\).
- **10.17:** Show \(f'(x_0)=0\) does not imply a local extremum: \(f(x)=x^3\) at \(0\) has \(f'(0)=0\) but \(0\) is neither a local max nor a local min (Fermat converse is false).
- **10.18:** Show \(f(x)=\lfloor x\rfloor\) not differentiable (not continuous) at integers.

### F. Optional challenge

- **10.19:** Prove: if \(f'_-(x_0)=f'_+(x_0)\) (finite) then \(f'(x_0)\) exists equal to them (definition chase).
- **10.20:** Weierstrass-adjacent warning: continuous nowhere differentiable functions exist (**stated without proof** — Weierstrass function named; no construction here). State precisely what is being claimed and why Ch. 4–9 examples do not provide one.

<!-- SOLUTIONS -->

**10.R1** \(\lim_{h\to0}[f(x_0+h)-f(x_0)]/h\).

**10.R2** Yes: §10.1 factorisation \(f(x_0+h)-f(x_0)=h\cdot(\text{quotient})\to0\).

**10.R3** No: one-sided slopes \(-1\ne+1\).

**10.G1** \(n=2\): \([(x_0+h)^2-x_0^2]/h=2x_0+h\to2x_0\). \(n=3\): expand, terms with \(h\) vanish. General \(n\) by binomial theorem (**stated** step).

**10.G2** Quotient \(=\sqrt{|h|}/h\); \(h>0\): \(1/\sqrt h\to\infty\); no finite limit.

**10.01** \(f(2+h)-f(2)=(4+4h+h^2)-6-3h-(-2)=h^2+h\); dividing by \(h\) and letting \(h\to0\) gives \(1\). Value \(\boxed1\).

**10.02** Left \(-1\), right \(+1\) at \(-1\) (shift of \(|x|\) case).

**10.03** \(h>0\): \((h+h)/h=2\). \(h<0\): \((h-h)/h=0\). Differ \(\Rightarrow\) not differentiable at \(0\).

**10.04** \([\sin h-\sin0]/h=\sin h/h\to1\): \(f'(0)=1\) using stated standard limit.

**10.05** Quotient \(0/h=0\to0\).

**10.06** Not continuous at \(0\) (limit \(0\ne f(0)=1\)); hence not differentiable.

**10.07** As §10.1.

**10.08** Splitting \([f(g(x_0+h))-f(g(x_0))]/[g(x_0+h)-g(x_0)]\cdot[g(x_0+h)-g(x_0)]/h\) divides by \(g(x_0+h)-g(x_0)\), possibly \(0\). Fix: \(o(h)\) expansions multiply correctly (differentiability \(\iff f(x_0+h)=f(x_0)+f'(x_0)h+o(h)\)).

**10.09** \(|x|\) corner (finite unequal one-sided); \(\sqrt{|x|}\) infinite slope. Both continuous, neither differentiable at \(0\).

**10.10** Existence requires *equal* one-sided limits; \(\pm1\) unequal proves non-existence.

**10.11** \(f\) undefined at \(0\); derivative formula \(-1/x^2\) applies only on domain \(x\ne0\). At \(0\) no derivative (not even continuous).

**10.12** Slope \(2x|_{x=2}=4\); line \(y-4=4(x-2)\).

**10.13** Stated chain rule: \(\cos(0)\cdot2\cdot0=0\).

**10.14** \(||h|^3|/|h|=h^2\to0\) (sign: \(|h|^3/h=h|h|\to0\)). \(f'(0)=0\).

**10.15** \(x^3\) at \(x_0\): quotient \([(x_0+h)^3-x_0^3]/h=3x_0^2+3x_0h+h^2\to3x_0^2\), matching product rule \(1\cdot x_0^2+x_0\cdot2x_0\).

**10.16** Quotient \(=h\sin(1/h)\); \(|h\sin(1/h)|\le|h|\to0\).

**10.17** \(f(x)=x^3\): \(f'(0)=0\) but \(f\) strictly increasing, \(0\) neither local max nor min. Fermat (max/min \(\Rightarrow f'=0\)) needs interior + differentiability; converse false.

**10.18** At integer \(k\): discontinuous (jump), hence not differentiable.

**10.19** Given \(\varepsilon\), each one-sided limit gives \(\delta_\pm\); take \(\delta=\min\); two-sided quotient within \(\varepsilon\) of common value for \(0<|h|<\delta\).

**10.20** Claim (**stated without proof**): there exists \(f:\mathbb{R}\to\mathbb{R}\) continuous everywhere and differentiable nowhere (Weierstrass, 1872). Our examples (\(|x|\), \(\sqrt{|x|}\)) fail differentiability at single points only.
