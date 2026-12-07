# 6. The Chain Rule and Composition

**Starting point:** Differentiation rules from Chapter 5 and function composition from Volume 3.

**Destination:** Differentiate composite functions confidently, track the inner derivative, and interpret chained rates with units.

## Readiness check

- **6.R1:** If \(f(u)=u^2\) and \(g(x)=3x+1\), write \(f(g(x))\).
- **6.R2:** Differentiate \(3x+1\).
- **6.R3:** Expand \((x+1)^3\).

## 6.1 Composition is not multiplication

The composition \(f\circ g\) is defined by

\[
(f\circ g)(x)=f(g(x)).
\]

The inner function \(g\) runs first, and its output becomes the input of \(f\). For \(f(u)=u^2\) and \(g(x)=3x+1\),

\[
f(g(x))=(3x+1)^2,
\]

not \(3x^2+1\). Parentheses matter.

A composition has a domain consisting of inputs \(x\) in the domain of \(g\) for which \(g(x)\) lies in the domain of \(f\). For \(f(u)=\sqrt u\) and \(g(x)=1-x^2\), we need \(1-x^2\ge0\), so the domain is \([-1,1]\).

:::figure chain-composition
A composition passes the input through an inner machine and then an outer machine. The derivative multiplies the outer local rate by the inner local rate.
:::

## 6.2 The chain rule

If \(g\) is differentiable at \(x\) and \(f\) is differentiable at \(g(x)\), then

\[
(f\circ g)'(x)=f'(g(x))\,g'(x).
\]

In Leibniz notation, if \(u=g(x)\) and \(y=f(u)\), then

\[
\frac{dy}{dx}=\frac{dy}{du}\frac{du}{dx}.
\]

The rule says: differentiate the outer function, leave the inner function in place, then multiply by the derivative of the inner function. The inner derivative is not optional.

### Worked example: a power

For \(y=(3x+1)^4\), take \(u=3x+1\) and \(y=u^4\). Then

\[
\frac{dy}{du}=4u^3,\qquad \frac{du}{dx}=3,
\]

so

\[
\frac{dy}{dx}=4(3x+1)^3\cdot3=12(3x+1)^3.
\]

Expanding \((3x+1)^4\) and differentiating gives the same result, but the chain rule is faster and generalises.

### Worked example: a square root

For \(y=\sqrt{x^2+1}\), write \(y=u^{1/2}\) with \(u=x^2+1\). Then

\[
\frac{dy}{dx}=\frac12u^{-1/2}\cdot2x=\frac{x}{\sqrt{x^2+1}}.
\]

The formula is valid for every real \(x\), since \(x^2+1>0\). At \(x=0\), the derivative is \(0\), matching the horizontal tangent at the minimum of the square root.

### Worked example: a reciprocal

For

\[
y=\frac{1}{2x+5}=(2x+5)^{-1},
\]

the outer derivative is \(-u^{-2}\) and the inner derivative is \(2\):

\[
y'=- (2x+5)^{-2}\cdot2=-\frac{2}{(2x+5)^2}.
\]

The expression is undefined at \(x=-5/2\), so the derivative formula has the same restriction.

## 6.3 Repeated composition

For three functions,

\[
\frac{d}{dx}f(g(h(x)))=f'(g(h(x)))\,g'(h(x))\,h'(x).
\]

Each layer contributes its local rate. For example,

\[
\frac{d}{dx}\sqrt{1+(x^2+1)^2}
=\frac{1}{2\sqrt{1+(x^2+1)^2}}\cdot2(x^2+1)\cdot2x
=\frac{2x(x^2+1)}{\sqrt{1+(x^2+1)^2}}.
\]

Work from the outside inward, and check that each factor is evaluated at the correct inner expression.

## 6.4 Chained rates and units

If \(y\) depends on \(u\) and \(u\) depends on \(t\), then

\[
\frac{dy}{dt}=\frac{dy}{du}\frac{du}{dt}.
\]

The units multiply: if \(dy/du\) is metres per litre and \(du/dt\) is litres per second, then \(dy/dt\) is metres per second.

### Worked example: expanding circle

The area of a circle is \(A=\pi r^2\). If the radius grows at \(dr/dt=2\) cm/s, then

\[
\frac{dA}{dt}=2\pi r\frac{dr}{dt}.
\]

When \(r=5\) cm,

\[
\frac{dA}{dt}=2\pi(5)(2)=20\pi\text{ cm}^2/\text{s}.
\]

The rate depends on the current radius even though \(dr/dt\) is constant. A chain rule computation is local: it describes the rate at that instant, not over a long period.

## 6.5 Domains and differentiability

The chain rule requires both derivatives to exist at the relevant points. For \(\sqrt{g(x)}\), the inner output must be positive for the derivative formula \(1/(2\sqrt{g(x)})\). At \(g(x)=0\), the outer square root has infinite one-sided slope, so the derivative may fail even though the composition is defined.

For fractional powers, the same caution applies. The function \(x^{2/3}\) is defined for all real \(x\), but its derivative \(\tfrac23x^{-1/3}\) is undefined at \(0\). The graph has a vertical tangent there.

## 6.6 Common mistakes

- Forgetting the inner derivative, as in differentiating \((2x+1)^2\) as \(2(2x+1)\) instead of \(4(2x+1)\).
- Applying the outer derivative at the wrong input, such as \(f'(x)\) instead of \(f'(g(x))\).
- Treating \(f(g(x))\) as \(f(x)g(x)\).
- Cancelling symbols inside a derivative as if they were ordinary fractions without checking the chain rule's hypotheses.

### Guided practice

- **6.G1:** Differentiate \((2x+3)^5\).
- **6.G2:** Differentiate \(\sqrt{x^2+1}\).

## Chapter summary

The chain rule differentiates compositions: outer derivative at the inner value times inner derivative. Leibniz notation makes the bookkeeping visible but is not ordinary fraction cancellation. Chained rates multiply units. Domains constrain where derivative formulas are valid. Repeated composition multiplies one factor per layer.

## Independent exercises

### A. Fluency

- **6.01:** Differentiate \((x^2+1)^3\).
- **6.02:** Differentiate \((3x-2)^4\).
- **6.03:** Differentiate \(\sqrt{4x+1}\).
- **6.04:** Differentiate \(\dfrac{1}{x^2+1}\).
- **6.05:** Differentiate \((x^3+x)^2\).
- **6.06:** Differentiate \(\left(\dfrac{x+1}{x-1}\right)^2\).

### B. Understanding

- **6.07:** Differentiate \(\sqrt{1-x^2}\) and state its domain.
- **6.08:** Differentiate \((x^2+2x+1)^3\) by recognising a perfect square.
- **6.09:** The radius of a circle grows at \(2\) cm/s. Find the rate of change of area when \(r=5\) cm.

### C. Error analysis

- **6.10:** A learner differentiates \((2x+1)^2\) as \(2(2x+1)\). Identify the missing factor and correct the answer.
- **6.11:** A learner differentiates \(\sqrt{3x+1}\) as \(1/(2\sqrt{3x+1})\). Correct the error.

### D. Applications

- **6.12:** An object's position is \(s(t)=(t^2+1)^2\) metres. Find its velocity at \(t=1\).
- **6.13:** A factory's cost is \(C(q)=100+2q\) dollars, and production is \(q(t)=5t\) units per hour. Find \(dC/dt\).
- **6.14:** Differentiate \((1-2x)^6\).

### E. Transfer and review

- **6.15:** Differentiate \(x\sqrt{x^2+1}\).
- **6.16:** Differentiate \(\left(\dfrac{x}{x+1}\right)^3\).
- **6.17:** Differentiate \(\sqrt{1+(x^2+1)^2}\).
- **6.18:** For \(g(x)=\sqrt{x}\) and \(f(u)=1/(u-1)\), find the domain of \(f(g(x))\).
- **6.19:** A sphere's volume is \(V=\tfrac43\pi r^3\). If \(dr/dt=0.5\) cm/s, find \(dV/dt\) when \(r=3\) cm.

### F. Optional challenge

- **6.20:** Prove the chain rule for an inner function \(g(x)=mx+b\), where \(m\) is constant.

<!-- SOLUTIONS -->

**6.R1** \(f(g(x))=(3x+1)^2\).

**6.R2** \(\boxed{3}\).

**6.R3** \(x^3+3x^2+3x+1\).

**6.G1** Outer power \(5u^4\), inner derivative \(2\): \(5(2x+3)^4\cdot2=\boxed{10(2x+3)^4}\).

**6.G2** With \(u=x^2+1\), \(y'=\tfrac12(x^2+1)^{-1/2}\cdot2x=\boxed{\dfrac{x}{\sqrt{x^2+1}}}\).

**6.01** \(3(x^2+1)^2\cdot2x=\boxed{6x(x^2+1)^2}\).

**6.02** \(4(3x-2)^3\cdot3=\boxed{12(3x-2)^3}\).

**6.03** \(\tfrac12(4x+1)^{-1/2}\cdot4=\boxed{\dfrac{2}{\sqrt{4x+1}}}\), for \(x>-1/4\).

**6.04** Write \((x^2+1)^{-1}\): \(-1(x^2+1)^{-2}\cdot2x=\boxed{-\dfrac{2x}{(x^2+1)^2}}\).

**6.05** \(2(x^3+x)(3x^2+1)=\boxed{2(x^3+x)(3x^2+1)}\).

**6.06** Let \(u=(x+1)/(x-1)\). Then \(y=u^2\) and \(u'=((x-1)-(x+1))/(x-1)^2=-2/(x-1)^2\). Thus

\[
y'=2u u'=2\frac{x+1}{x-1}\cdot\frac{-2}{(x-1)^2}
=\boxed{-\frac{4(x+1)}{(x-1)^3}}.
\]

**6.07** \(y'=\tfrac12(1-x^2)^{-1/2}\cdot(-2x)=\boxed{-x/\sqrt{1-x^2}}\). The domain is \(-1<x<1\); at \(x=\pm1\) the denominator is zero.

**6.08** \(x^2+2x+1=(x+1)^2\), so the function is \((x+1)^6\). Its derivative is \(\boxed{6(x+1)^5}\).

**6.09** \(A=\pi r^2\), so \(dA/dt=2\pi r\,dr/dt=2\pi(5)(2)=\boxed{20\pi\text{ cm}^2/\text{s}}\).

**6.10** The inner derivative of \(2x+1\) is \(2\). The correct derivative is \(2(2x+1)\cdot2=\boxed{4(2x+1)}\). The learner kept the outer derivative but omitted the inner factor.

**6.11** The inner derivative of \(3x+1\) is \(3\). The correct derivative is \(\boxed{3/(2\sqrt{3x+1})}\), for \(x>-1/3\).

**6.12** \(v=2(t^2+1)(2t)=4t(t^2+1)\). At \(t=1\), \(v=4(2)=\boxed{8\text{ m/s}}\).

**6.13** \(C=100+2(5t)=100+10t\), so \(dC/dt=\boxed{10}\) dollars per hour.

**6.14** \(6(1-2x)^5\cdot(-2)=\boxed{-12(1-2x)^5}\).

**6.15** Product and chain:

\[
y'=\sqrt{x^2+1}+x\cdot\frac{x}{\sqrt{x^2+1}}
=\frac{x^2+1+x^2}{\sqrt{x^2+1}}
=\boxed{\frac{2x^2+1}{\sqrt{x^2+1}}}.
\]

**6.16** \(y=u^3\), \(u=x/(x+1)\), \(u'=1/(x+1)^2\). Thus

\[
y'=3\left(\frac{x}{x+1}\right)^2\frac{1}{(x+1)^2}
=\boxed{\frac{3x^2}{(x+1)^4}}.
\]

**6.17** Outer square root, then the inside \(1+(x^2+1)^2\), then \(x^2+1\):

\[
y'=\frac{1}{2\sqrt{1+(x^2+1)^2}}\cdot2(x^2+1)\cdot2x
=\boxed{\frac{2x(x^2+1)}{\sqrt{1+(x^2+1)^2}}}.
\]

**6.18** Need \(x\ge0\) for \(\sqrt x\), and \(g(x)\ne1\) for the outer denominator, so \(x\ne1\). Domain: \(\boxed{[0,1)\cup(1,\infty)}\). At \(x=0\), \(g(0)=0\) is allowed in \(1/(u-1)\).

**6.19** \(dV/dt=4\pi r^2\,dr/dt=4\pi(9)(0.5)=\boxed{18\pi\text{ cm}^3/\text{s}}\).

**6.20** Let \(g(x)=mx+b\), so \(g(x+h)=g(x)+mh\). Then

\[
\frac{f(g(x+h))-f(g(x))}{h}
=\frac{f(g(x)+mh)-f(g(x))}{mh}\cdot m
\]

for \(m\ne0\). As \(h\to0\), the first factor tends to \(f'(g(x))\), so the limit is \(f'(g(x))m\). If \(m=0\), the composition is constant and both sides are zero. This proves the chain rule for linear inner functions; the general case requires a more careful argument about small changes.
