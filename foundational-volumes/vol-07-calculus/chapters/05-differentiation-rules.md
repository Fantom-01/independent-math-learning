# 5. Computing Derivatives: Powers, Products, and Quotients

**Starting point:** The derivative definition and limit algebra from Chapters 2 and 4.

**Destination:** Differentiate polynomials and rational expressions efficiently, justify the rules, and use derivatives for tangents, normals, and marginal rates.

## Readiness check

- **5.R1:** Differentiate \(x^5\) using the power rule, if you know it; otherwise expand \((x+h)^5\) partially.
- **5.R2:** Differentiate \(3x^2\).
- **5.R3:** Expand \((x+1)(x+2)\).

## 5.1 Constants and powers

The derivative of a constant is zero:

\[
\frac{d}{dx}c=0.
\]

A constant function has no change, so every secant slope is zero.

For a positive integer \(n\),

\[
\frac{d}{dx}x^n=nx^{n-1}.
\]

This follows from the binomial expansion: the difference quotient is

\[
\frac{(x+h)^n-x^n}{h}
=nx^{n-1}+\text{terms containing }h,
\]

and the remaining terms vanish as \(h\to0\). The rule also holds for negative integer powers where defined, and for fractional powers on intervals where the expression is real and differentiable. Later the chain rule extends it to powers of functions.

### Worked example: a polynomial

\[
\frac{d}{dx}(4x^3-2x+9)=12x^2-2.
\]

The constant \(9\) contributes nothing. Each term is differentiated separately because the derivative of a sum is the sum of derivatives.

:::figure square-increment
Increasing the side of a square by \(\Delta x\) adds two strips of area \(x\,\Delta x\) and a small corner \((\Delta x)^2\). The leading change is \(2x\,\Delta x\), which is the power rule \(d(x^2)/dx=2x\) in geometric form.
:::

## 5.2 Sums, constant multiples, and higher derivatives

If \(f\) and \(g\) are differentiable and \(c\) is constant, then

\[
(f+g)'=f'+g',\qquad (cf)'=cf'.
\]

These follow directly from the limit definition. They let us differentiate term by term.

The derivative of \(f'\) is the **second derivative**, written \(f''\) or \(d^2f/dx^2\). Higher derivatives are defined similarly. For position \(s(t)\), the first derivative is velocity and the second is acceleration, with units of length per time squared.

## 5.3 The product rule

If \(f\) and \(g\) are differentiable, then

\[
(fg)'=f'g+fg'.
\]

The rule is not \((fg)'=f'g'\). A quick check with \(f(x)=g(x)=x\) shows the difference: \((x^2)'=2x\), while \(f'g'=1\).

The product rule can be remembered as "differentiate the first, keep the second; keep the first, differentiate the second." A limit proof writes

\[
f(x+h)g(x+h)-f(x)g(x)
=[f(x+h)-f(x)]g(x+h)+f(x)[g(x+h)-g(x)],
\]

divides by \(h\), and uses continuity of \(g\) at \(x\). Continuity is available because differentiability implies it.

### Worked example: a product

For \(y=(x^2+1)(x+3)\),

\[
y'=2x(x+3)+(x^2+1)=3x^2+6x+1.
\]

Expanding first gives \(x^3+3x^2+x+3\), whose derivative is the same. The product rule saves work when expansion is inconvenient.

## 5.4 The quotient rule

If \(g(x)\ne0\), then

\[
\left(\frac fg\right)'
=\frac{f'g-fg'}{g^2}.
\]

The numerator is a difference, so order matters. The denominator is squared, not just copied. The quotient rule follows from the product rule applied to \(f\cdot g^{-1}\), together with the chain rule for \(g^{-1}\); it can also be proved directly from the limit definition.

### Worked example: a rational function

\[
y=\frac{x^2+1}{x+1}.
\]

Then

\[
y'=\frac{2x(x+1)-(x^2+1)(1)}{(x+1)^2}
=\frac{x^2+2x-1}{(x+1)^2}.
\]

The formula is valid for \(x\ne-1\). At \(x=-1\) the original function is undefined and the graph has a vertical asymptote.

## 5.5 Negative and fractional powers

For \(x\ne0\),

\[
\frac{d}{dx}x^{-n}=-nx^{-n-1}.
\]

In particular,

\[
\frac{d}{dx}\frac1x=-\frac1{x^2},
\qquad
\frac{d}{dx}\frac1{x^2}=-\frac2{x^3}.
\]

For \(\sqrt{x}=x^{1/2}\) on \(x>0\),

\[
\frac{d}{dx}\sqrt{x}=\frac12x^{-1/2}=\frac1{2\sqrt{x}}.
\]

At \(x=0\), the derivative is not finite from the right, so the formula's domain is \(x>0\). Fractional powers need domain care: \(x^{2/3}\) is defined for all real \(x\), but its derivative formula involves \(x^{-1/3}\), which is undefined at \(0\).

## 5.6 Tangent and normal lines

The tangent at \(x=a\) has slope \(f'(a)\):

\[
y-f(a)=f'(a)(x-a).
\]

The **normal** is perpendicular to the tangent. If \(f'(a)\ne0\), its slope is \(-1/f'(a)\). If the tangent is horizontal, the normal is vertical; if the tangent is vertical, the normal is horizontal.

### Worked example: tangent to a cubic

For \(y=x^3\) at \(x=1\), \(f(1)=1\) and \(f'(1)=3\). The tangent is

\[
y-1=3(x-1),\qquad y=3x-2.
\]

The normal has slope \(-1/3\):

\[
y-1=-\frac13(x-1).
\]

## 5.7 Marginal rates

If \(C(q)\) is a cost function, \(C'(q)\) is the marginal cost: the approximate change in cost per additional unit near \(q\). If \(R(q)\) is revenue, \(R'(q)\) is marginal revenue. These are instantaneous rates, not exact increments for a one-unit change. The distinction matters when units are discrete.

### Guided practice

- **5.G1:** Differentiate \(f(x)=x^3-4x+7\).
- **5.G2:** Differentiate \(f(x)=(x^2+1)(x+3)\).

## Chapter summary

Constants differentiate to zero; powers follow \(nx^{n-1}\) on their domains. Sums and constant multiples differentiate termwise. Products use \(f'g+fg'\); quotients use \((f'g-fg')/g^2\) where \(g\ne0\). Negative and fractional powers extend the rule with domain restrictions. Tangents use the derivative; normals use the negative reciprocal. Marginal rates are derivatives with units.

## Independent exercises

### A. Fluency

- **5.01:** Differentiate \(f(x)=7\).
- **5.02:** Differentiate \(f(x)=x^8\).
- **5.03:** Differentiate \(f(x)=4x^3-2x+9\).
- **5.04:** Differentiate \(f(x)=(x^2+3x)(x-1)\).
- **5.05:** Differentiate \(f(x)=\dfrac{x^2+1}{x+1}\).
- **5.06:** Find the second derivative of \(f(x)=x^4-3x^2\).

### B. Understanding

- **5.07:** Find the tangent line to \(y=x^3\) at \(x=1\).
- **5.08:** Find the normal line to \(y=x^2\) at \(x=1\).
- **5.09:** Differentiate \(1/x^2\) and state where the formula is valid.

### C. Error analysis

- **5.10:** A learner writes \((fg)'=f'g'\). Disprove this with \(f(x)=g(x)=x\).
- **5.11:** A learner differentiates \(x^2/(x+1)\) as \(2x/(x+1)^2\), using only the denominator squared. Correct the derivative.

### D. Applications

- **5.12:** A cost function is \(C(x)=0.1x^2+5x+200\) dollars. Find the marginal cost at \(x=50\).
- **5.13:** The area of a circle is \(A(r)=\pi r^2\). Find \(dA/dr\) and interpret it.
- **5.14:** An object has position \(s(t)=2t^3-3t^2+4t\) metres. Find its velocity at \(t=2\) seconds.

### E. Transfer and review

- **5.15:** Differentiate \(f(x)=x(x+1)(x+2)\).
- **5.16:** Find the derivative of \(f(x)=\dfrac{x^2}{x+1}\) at \(x=2\).
- **5.17:** Differentiate \(f(x)=(2x+1)^2\) by expanding, then check with the product rule.
- **5.18:** Use the quotient rule to show \(\dfrac{d}{dx}x^{-1}=-x^{-2}\).
- **5.19:** Find the tangent line to \(y=1/x\) at \(x=2\).

### F. Optional challenge

- **5.20:** Find constants \(a,b\) so that \(f(x)=x^2+ax+b\) has tangent \(y=3x+1\) at \(x=1\).

<!-- SOLUTIONS -->

**5.R1** \(5x^4\).

**5.R2** \(6x\).

**5.R3** \(x^2+3x+2\).

**5.G1** Termwise: \(\boxed{3x^2-4}\).

**5.G2** Product rule: \(2x(x+3)+(x^2+1)=\boxed{3x^2+6x+1}\).

**5.01** A constant has zero rate of change: \(\boxed{0}\).

**5.02** \(\boxed{8x^7}\).

**5.03** \(\boxed{12x^2-2}\).

**5.04** Expand: \(x^3+2x^2-3x\), so the derivative is \(\boxed{3x^2+4x-3}\). Product rule gives the same.

**5.05** \(\dfrac{2x(x+1)-(x^2+1)}{(x+1)^2}=\boxed{\dfrac{x^2+2x-1}{(x+1)^2}}\), for \(x\ne-1\).

**5.06** First derivative \(4x^3-6x\); second derivative \(\boxed{12x^2-6}\).

**5.07** \(f(1)=1\), \(f'(1)=3\). Tangent: \(y-1=3(x-1)\), i.e. \(\boxed{y=3x-2}\).

**5.08** \(f(1)=1\), \(f'(1)=2\). Normal slope \(-1/2\): \(y-1=-\tfrac12(x-1)\), i.e. \(\boxed{y=-\tfrac12x+\tfrac32}\).

**5.09** Write \(x^{-2}\). Derivative \(-2x^{-3}=\boxed{-2/x^3}\), valid for \(x\ne0\).

**5.10** With \(f=g=x\), \((fg)=x^2\), so \((fg)'=2x\). But \(f'g'=1\cdot1=1\). Since \(2x\ne1\) in general, the claimed rule is false. The correct product rule gives \(1\cdot x+x\cdot1=2x\).

**5.11** The quotient rule needs the full numerator \(f'g-fg'\):

\[
\frac{2x(x+1)-x^2(1)}{(x+1)^2}
=\boxed{\frac{x^2+2x}{(x+1)^2}}.
\]

The learner omitted the \(-fg'\) term.

**5.12** \(C'(x)=0.2x+5\), so \(C'(50)=10+5=\boxed{15}\) dollars per item. Cost is increasing at about 15 dollars per additional item near 50.

**5.13** \(dA/dr=2\pi r\). This is the approximate increase in area per unit increase in radius. Geometrically, a thin outer ring of thickness \(dr\) has area about circumference times thickness.

**5.14** \(v(t)=s'(t)=6t^2-6t+4\). At \(t=2\), \(v=24-12+4=\boxed{16\text{ m/s}}\).

**5.15** Expand: \(x^3+3x^2+2x\), derivative \(\boxed{3x^2+6x+2}\). Product rule on \(x(x+1)\) times \((x+2)\) also works.

**5.16** \(f'(x)=\dfrac{2x(x+1)-x^2}{(x+1)^2}=\dfrac{x^2+2x}{(x+1)^2}\). At \(x=2\): \(8/9\). \(\boxed{8/9}\).

**5.17** Expanded: \(4x^2+4x+1\), derivative \(8x+4\). Product rule: \(2(2x+1)\cdot2=4(2x+1)=8x+4\). Both give \(\boxed{8x+4}\).

**5.18** Write \(x^{-1}=1/x\). The quotient rule with \(f=1\), \(g=x\) gives

\[
\frac{0\cdot x-1\cdot1}{x^2}=-\frac1{x^2}=\boxed{-x^{-2}}.
\]

**5.19** \(f(2)=1/2\) and \(f'(x)=-1/x^2\), so \(f'(2)=-1/4\). Tangent: \(y-\tfrac12=-\tfrac14(x-2)\), i.e. \(\boxed{y=1-\tfrac{x}{4}}\).

**5.20** The tangent value at \(x=1\) is \(3(1)+1=4\), so \(f(1)=1+a+b=4\). The tangent slope is \(f'(1)=2+a=3\), so \(a=1\). Then \(1+1+b=4\) gives \(b=2\). Thus \(\boxed{a=1,\ b=2}\), and \(f(x)=x^2+x+2\).
