# 9. Implicit Differentiation and Inverse Functions

**Starting point:** The chain rule, exponential and logarithmic derivatives, and inverse functions.

**Destination:** Differentiate relations that do not define \(y\) explicitly, find inverse-function slopes, and use logarithmic differentiation safely.

## Readiness check

- **9.R1:** Solve \(y^2=9\) for real \(y\).
- **9.R2:** Find the inverse of \(f(x)=2x+3\).
- **9.R3:** Differentiate \(x^3\).

## 9.1 Relations versus functions

An equation such as

\[
x^2+y^2=25
\]

describes a circle. It does not define \(y\) as a single function of \(x\) on the whole circle: for each \(x\) between \(-5\) and \(5\), there are two possible \(y\) values. Near a point with \(y\ne0\), however, one branch can be treated as a differentiable function \(y(x)\).

**Implicit differentiation** differentiates both sides with respect to \(x\), treating \(y\) as a function of \(x\). Every occurrence of \(y\) contributes a chain-rule factor \(y'\).

### Worked example: a circle

Differentiate \(x^2+y^2=25\):

\[
2x+2y\,y'=0.
\]

Thus, where \(y\ne0\),

\[
y'=-\frac{x}{y}.
\]

At \((3,4)\), the slope is \(-3/4\). At \((3,-4)\), it is \(3/4\). The sign depends on the branch. At \((\pm5,0)\), the denominator is zero and the tangent is vertical; the derivative is not finite there.

:::figure implicit-circle
The circle has two branches near most x-values. The tangent slope \(-x/y\) depends on the chosen point, and the formula fails where \(y=0\).
:::

## 9.2 Differentiating products and powers implicitly

For \(xy=4\), the product rule gives

\[
y+xy'=0,
\]

so \(y'=-y/x\) for \(x\ne0\). For \(x^2+xy+y^2=7\),

\[
2x+y+xy'+2y\,y'=0,
\]

so

\[
y'=-\frac{2x+y}{x+2y},
\]

provided \(x+2y\ne0\).

The derivative often depends on both \(x\) and \(y\). To evaluate it at a point, substitute both coordinates. Do not replace \(y\) by a constant during differentiation: \(y\) is a function of \(x\), even when its formula is not written explicitly.

## 9.3 Higher derivatives implicitly

Differentiating \(y'=-x/y\) again requires the quotient and chain rules:

\[
y''=-\frac{y-xy'}{y^2}.
\]

Substituting \(y'=-x/y\) gives

\[
y''=-\frac{y+x^2/y}{y^2}
=-\frac{x^2+y^2}{y^3}.
\]

On the circle \(x^2+y^2=25\), this is \(-25/y^3\). The expression is valid where \(y\ne0\). Higher implicit derivatives can become complicated; the goal is usually a local formula, not a global explicit function.

## 9.4 Inverse functions

If \(f\) is one-to-one on an interval, it has an inverse \(f^{-1}\). The graph of the inverse is the reflection of the graph of \(f\) across \(y=x\). A point \((a,b)\) on the graph of \(f\) corresponds to \((b,a)\) on the inverse.

**Inverse Function Theorem (used, not fully proved here).** If \(f\) is differentiable at \(a\), \(f'(a)\ne0\), and \(f\) has an inverse near \(a\), then the inverse is differentiable at \(b=f(a)\), and

\[
(f^{-1})'(b)=\frac{1}{f'(a)}.
\]

The derivative is evaluated at the input \(a\) of \(f\), not at the output \(b\). A common mistake is to use \(f'(b)\).

### Worked example: a cubic

Let \(f(x)=x^3\). At \(a=2\), \(b=8\), and \(f'(2)=12\). The inverse is \(f^{-1}(y)=y^{1/3}\), whose derivative at \(8\) is

\[
\frac13 8^{-2/3}=\frac13\cdot\frac14=\frac1{12}.
\]

This agrees with the theorem.

### When the theorem does not apply

For \(f(x)=x^3\) at \(a=0\), \(f'(0)=0\). The inverse \(f^{-1}(y)=y^{1/3}\) has a vertical tangent at \(0\); its derivative is not finite. The condition \(f'(a)\ne0\) is essential. The inverse can exist and still fail to be differentiable at the corresponding point.

:::figure inverse-slope
Reflecting a graph across \(y=x\) swaps horizontal and vertical changes. A tangent slope \(m\ne0\) becomes \(1/m\).
:::

## 9.5 Logarithmic differentiation

For a positive function \(y=f(x)\), differentiate \(\ln y=\ln f(x)\):

\[
\frac{y'}y=\frac{f'(x)}{f(x)}.
\]

This is useful when \(f\) is a product, quotient, or variable power. For \(y=x^x\) with \(x>0\),

\[
\ln y=x\ln x,
\]

so

\[
\frac{y'}y=\ln x+1,
\qquad
y'=x^x(\ln x+1).
\]

The base and exponent both vary; the power rule alone does not apply.

For \(y=x^2e^x\),

\[
\ln y=2\ln x+x,
\qquad
\frac{y'}y=\frac2x+1,
\]

so \(y'=x^2e^x(2/x+1)=xe^x(x+2)\).

## 9.6 Domains and branches

Implicit formulas can hide restrictions. The circle's derivative \(-x/y\) is undefined at the left and right extremes. The inverse of sine requires a restricted range; otherwise arcsine would not be a function. When solving \(y^2=x\), the two branches \(y=\sqrt x\) and \(y=-\sqrt x\) have different signs and derivatives.

Always record the branch and the domain when interpreting an implicit derivative. A formula valid on one branch may not apply on another.

### Guided practice

- **9.G1:** Find \(dy/dx\) for \(x^2+y^2=25\).
- **9.G2:** For \(f(x)=x^3\), find the derivative of the inverse at \(y=8\).

## Chapter summary

Implicit differentiation treats \(y\) as \(y(x)\), so every \(y\) term contributes \(y'\). The result may depend on both coordinates and may fail where a denominator vanishes. The inverse-function slope is the reciprocal of the original slope at the corresponding input. Logarithmic differentiation converts products and variable powers into sums. Domains and branches are part of the answer.

## Independent exercises

### A. Fluency

- **9.01:** Find \(dy/dx\) for \(x^2+y^2=16\).
- **9.02:** Find \(dy/dx\) for \(xy=4\).
- **9.03:** Find \(dy/dx\) for \(x^2+xy+y^2=7\).
- **9.04:** Find \(dy/dx\) for \(y^2=x^3\).
- **9.05:** Find the derivative of the inverse of \(f(x)=5x-2\).
- **9.06:** Find the derivative of the inverse of \(f(x)=x^3+1\) at \(y=9\).

### B. Understanding

- **9.07:** Find the derivative of the inverse of \(f(x)=\sqrt{x}\) at \(y=3\).
- **9.08:** Use logarithmic differentiation to differentiate \(y=x^x\) for \(x>0\).
- **9.09:** Use logarithmic differentiation to differentiate \(y=x^2e^x\) for \(x>0\).

### C. Error analysis

- **9.10:** A learner differentiates \(x^2+y^2=25\) as \(2x=0\), treating \(y\) as constant. Explain the error and give the correct derivative.
- **9.11:** A learner computes the inverse slope of \(f(x)=x^2\) at \(y=4\) as \(1/f'(4)=1/8\). Correct the reasoning.

### D. Applications

- **9.12:** Find the tangent line to \(x^2+y^2=25\) at \((3,4)\).
- **9.13:** Find the tangent line to \(x^2+xy=6\) at \((2,1)\).
- **9.14:** For \(f(x)=x^2+1\) on \(x\ge0\), find the derivative of the inverse at \(y=5\).

### E. Transfer and review

- **9.15:** Find \(dy/dx\) for \(y^3+y=x\).
- **9.16:** For \(f(x)=x+\sin x\), find the derivative of the inverse at \(y=0\).
- **9.17:** Use logarithmic differentiation to differentiate \(y=(1+x)^{1/x}\) for \(x>0\).
- **9.18:** Derive \(\dfrac{d}{dx}\arcsin x=1/\sqrt{1-x^2}\) using implicit differentiation.
- **9.19:** Find \(dy/dx\) at \((1,2)\) for \(x^3+y^3=9\).

### F. Optional challenge

- **9.20:** State the inverse-function derivative theorem, explain why \(f'(a)\ne0\) is needed, and illustrate with \(f(x)=x^3\) at \(a=0\).

<!-- SOLUTIONS -->

**9.R1** \(y=\pm3\).

**9.R2** Solve \(y=2x+3\): \(x=(y-3)/2\). Inverse: \(\boxed{f^{-1}(x)=(x-3)/2}\).

**9.R3** \(\boxed{3x^2}\).

**9.G1** Differentiate: \(2x+2yy'=0\), so \(\boxed{y'=-x/y}\) for \(y\ne0\).

**9.G2** \(f'(x)=3x^2\), and \(f(2)=8\), so the inverse slope at \(8\) is \(1/f'(2)=1/12\). \(\boxed{1/12}\).

**9.01** \(2x+2yy'=0\), so \(\boxed{y'=-x/y}\), \(y\ne0\).

**9.02** Product rule: \(y+xy'=0\), so \(\boxed{y'=-y/x}\), \(x\ne0\).

**9.03** \(2x+y+xy'+2yy'=0\), so \(\boxed{y'=-\dfrac{2x+y}{x+2y}}\), where \(x+2y\ne0\).

**9.04** \(2yy'=3x^2\), so \(\boxed{y'=\dfrac{3x^2}{2y}}\), \(y\ne0\).

**9.05** \(f'(x)=5\), so the inverse slope is \(\boxed{1/5}\). Indeed the inverse is \((x+2)/5\).

**9.06** At \(y=9\), solve \(x^3+1=9\), so \(x=2\). \(f'(2)=12\), hence the inverse slope is \(\boxed{1/12}\).

**9.07** \(f(x)=\sqrt x\) has inverse \(x^2\) on \(x\ge0\). At \(y=3\), the original input is \(x=9\), and \(f'(9)=1/6\). The inverse slope is \(1/(1/6)=\boxed{6}\). Directly, the inverse \(y^2\) has derivative \(2y=6\) at \(y=3\).

**9.08** \(\ln y=x\ln x\), so \(y'/y=\ln x+1\). Thus \(\boxed{y'=x^x(\ln x+1)}\).

**9.09** \(\ln y=2\ln x+x\), so \(y'/y=2/x+1\). Thus \(y'=x^2e^x(2/x+1)=\boxed{xe^x(x+2)}\).

**9.10** \(y\) is a function of \(x\) on a branch, so differentiating \(y^2\) gives \(2yy'\), not zero. The correct relation is \(2x+2yy'=0\), so \(\boxed{y'=-x/y}\) where \(y\ne0\).

**9.11** The inverse slope uses the input \(x\) where \(f(x)=4\), namely \(x=2\), not \(x=4\). Since \(f'(2)=4\), the inverse slope is \(\boxed{1/4}\), not \(1/8\).

**9.12** \(y'=-x/y=-3/4\) at \((3,4)\). Tangent: \(y-4=-\tfrac34(x-3)\), i.e. \(\boxed{y=-\tfrac34x+\tfrac{25}{4}}\).

**9.13** Differentiate: \(2x+y+xy'=0\), so \(y'=-(2x+y)/x\). At \((2,1)\), \(y'=-5/2\). Tangent: \(y-1=-\tfrac52(x-2)\), i.e. \(\boxed{y=-\tfrac52x+6}\).

**9.14** At \(y=5\), \(x^2+1=5\), so \(x=2\) on the chosen branch. \(f'(2)=4\), so the inverse slope is \(\boxed{1/4}\).

**9.15** \(3y^2y'+y'=1\), so \(\boxed{y'=\dfrac{1}{3y^2+1}}\).

**9.16** \(f(0)=0\) and \(f'(x)=1+\cos x\), so \(f'(0)=2\). The inverse slope at \(0\) is \(\boxed{1/2}\).

**9.17** \(\ln y=\frac1x\ln(1+x)\). Then

\[
\frac{y'}y=-\frac{\ln(1+x)}{x^2}+\frac{1}{x(1+x)}.
\]

Thus

\[
\boxed{y'=(1+x)^{1/x}\left(\frac{1}{x(1+x)}-\frac{\ln(1+x)}{x^2}\right)}.
\]

**9.18** Let \(y=\arcsin x\), so \(\sin y=x\) with \(-\pi/2\le y\le\pi/2\). Differentiate: \(\cos y\,y'=1\). On the chosen range, \(\cos y\ge0\), so \(\cos y=\sqrt{1-\sin^2y}=\sqrt{1-x^2}\). Therefore \(y'=1/\sqrt{1-x^2}\) for \(-1<x<1\).

**9.19** \(3x^2+3y^2y'=0\), so \(y'=-x^2/y^2\). At \((1,2)\): \(\boxed{-1/4}\).

**9.20** If \(f\) is differentiable at \(a\), \(f'(a)\ne0\), and an inverse exists near \(a\), then \((f^{-1})'(f(a))=1/f'(a)\). The nonzero derivative ensures the graph has a non-horizontal tangent, which reflects to a non-vertical tangent of finite reciprocal slope. For \(f(x)=x^3\) at \(a=0\), \(f'(0)=0\); the inverse \(y^{1/3}\) has a vertical tangent at \(0\), and its derivative is not finite. Thus the condition cannot simply be dropped.
