# 7. Exponential and Logarithmic Functions

**Starting point:** Exponential laws from Volume 2, the chain rule from Chapter 6, and inverse functions from Volume 3.

**Destination:** Differentiate exponential and logarithmic functions, interpret growth and decay rates, and understand why the base \(e\) is natural.

## Readiness check

- **7.R1:** Simplify \(e^{a+b}\).
- **7.R2:** Evaluate \(\ln(e^2)\).
- **7.R3:** Differentiate \(x^2\).

## 7.1 The exponential function

For a positive base \(a\ne1\), the exponential function \(a^x\) is defined for all real \(x\). Its key property is

\[
a^{x+y}=a^xa^y.
\]

Repeated equal growth factors produce exponential change. If a quantity doubles every fixed time, it is exponential in time.

The number \(e\) is approximately \(2.718281828\). It is defined as the base for which the graph of \(a^x\) has slope exactly \(1\) at \(x=0\). Equivalently,

\[
\lim_{h\to0}\frac{e^h-1}{h}=1.
\]

This limit is the reason \(e\) is the natural base for calculus.

## 7.2 Derivative of the exponential

Using the definition and the law \(e^{x+h}=e^xe^h\),

\[
\frac{d}{dx}e^x
=\lim_{h\to0}\frac{e^{x+h}-e^x}{h}
=e^x\lim_{h\to0}\frac{e^h-1}{h}
=e^x.
\]

The exponential function is its own derivative. Its value and its rate of change agree at every point. This is a special property, not a coincidence of notation.

By the chain rule,

\[
\frac{d}{dx}e^{g(x)}=e^{g(x)}g'(x).
\]

For example,

\[
\frac{d}{dx}e^{3x}=3e^{3x},
\qquad
\frac{d}{dx}e^{-x}=-e^{-x},
\qquad
\frac{d}{dx}e^{x^2}=2xe^{x^2}.
\]

:::figure exponential-models
All exponential curves have the same qualitative shape; the base controls the rate. The natural base \(e\) is the one whose tangent at \(0\) has slope \(1\).
:::

## 7.3 General exponential bases

Write \(a^x=e^{x\ln a}\). Then the chain rule gives

\[
\frac{d}{dx}a^x=e^{x\ln a}\ln a=a^x\ln a.
\]

For \(a=2\), the derivative is \(2^x\ln2\). The factor \(\ln a\) converts the base-\(a\) growth rate into the natural rate. If \(\ln a>0\), the function grows; if \(0<a<1\), it decays.

## 7.4 The natural logarithm

The natural logarithm \(\ln x\) is defined for \(x>0\) and is the inverse of \(e^x\):

\[
\ln(e^x)=x,\qquad e^{\ln x}=x\quad(x>0).
\]

Its derivative is

\[
\frac{d}{dx}\ln x=\frac1x,\qquad x>0.
\]

One derivation uses the difference quotient:

\[
\frac{\ln(x+h)-\ln x}{h}
=\frac1h\ln\left(1+\frac hx\right)
=\frac1x\cdot\frac{\ln(1+h/x)}{h/x}.
\]

As \(h\to0\), the inner ratio tends to \(1\), giving \(1/x\). This uses the standard limit \(\ln(1+u)/u\to1\), which follows from the definition of \(e\).

By the chain rule, for \(g(x)>0\),

\[
\frac{d}{dx}\ln g(x)=\frac{g'(x)}{g(x)}.
\]

For example,

\[
\frac{d}{dx}\ln(x^2+1)=\frac{2x}{x^2+1}.
\]

For \(x\ne0\), the derivative of \(\ln|x|\) is also \(1/x\). The absolute value extends the domain across the negative side, where \(\ln x\) itself is not real.

## 7.5 Logarithm laws and differentiation

The logarithm turns products into sums:

\[
\ln(xy)=\ln x+\ln y,\qquad
\ln(x/y)=\ln x-\ln y,\qquad
\ln(x^r)=r\ln x.
\]

These laws hold for positive arguments. They are not identities for sums: \(\ln(x+y)\ne\ln x+\ln y\). A common error is to apply a product law to a sum.

Logarithmic differentiation uses the laws before differentiating. For \(y=x^2e^x\) with \(x>0\),

\[
\ln y=2\ln x+x,
\]

so

\[
\frac{y'}y=\frac2x+1,
\qquad
y'=x^2e^x\left(\frac2x+1\right)=xe^x(x+2).
\]

This technique is especially useful for products, quotients, and variable exponents.

## 7.6 Growth, decay, and half-life

A quantity modelled by

\[
A(t)=A_0e^{kt}
\]

has derivative \(A'(t)=kA_0e^{kt}=kA(t)\). The relative rate \(A'/A=k\) is constant. If \(k>0\), the quantity grows; if \(k<0\), it decays.

For radioactive decay with half-life \(T\),

\[
A(T)=\frac{A_0}{2}=A_0e^{-kT},
\]

so \(e^{-kT}=1/2\) and \(k=\ln2/T\). Then

\[
A(t)=A_0e^{-(\ln2)t/T}.
\]

The model describes the long-run trend; it does not guarantee that a real population or sample follows it exactly.

## 7.7 Tangent approximation near zero

The tangent to \(e^x\) at \(0\) is \(y=1+x\). Thus for small \(h\),

\[
e^h\approx1+h.
\]

For \(h=0.01\), this gives \(1.01\), while \(e^{0.01}\approx1.010050\). The error is about \(0.00005\), small compared with \(h\) but not zero. Taylor's theorem later gives a bound on such errors.

:::figure exp-log-inverse
The graphs of \(e^x\) and \(\ln x\) are reflections across \(y=x\). Their tangent slopes at corresponding points are reciprocals.
:::

### Guided practice

- **7.G1:** Differentiate \(e^{3x}\).
- **7.G2:** Differentiate \(\ln(2x)\) for \(x>0\).

## Chapter summary

\(e^x\) is its own derivative; \(a^x\) contributes a factor \(\ln a\). \(\ln x\) has derivative \(1/x\), and \(\ln g(x)\) has derivative \(g'/g\) where \(g>0\). Logarithm laws simplify products and quotients, but not sums. Exponential growth and decay have constant relative rate, with half-life \(T=\ln2/k\). Tangent approximations are local and require error control for precision claims.

## Independent exercises

### A. Fluency

- **7.01:** Differentiate \(e^x\).
- **7.02:** Differentiate \(e^{5x}\).
- **7.03:** Differentiate \(e^{-x}\).
- **7.04:** Differentiate \(\ln x\) for \(x>0\).
- **7.05:** Differentiate \(\ln(3x)\) for \(x>0\).
- **7.06:** Differentiate \(2^x\).

### B. Understanding

- **7.07:** Differentiate \(xe^x\).
- **7.08:** Differentiate \(e^{x^2}\).
- **7.09:** Differentiate \(\ln(x^2+1)\).

### C. Error analysis

- **7.10:** A learner differentiates \(e^{2x}\) as \(e^{2x}\). Correct the derivative and explain the missing factor.
- **7.11:** A learner writes \(\ln(x+y)=\ln x+\ln y\). Give a counterexample and state the correct product law.

### D. Applications

- **7.12:** A population is \(P(t)=100e^{0.2t}\). Find \(P'(0)\) and interpret it.
- **7.13:** A radioactive sample has half-life \(5\) years. Write its decay constant and find the initial relative decay rate.
- **7.14:** Differentiate \(\ln(x^2e^x)\) for \(x>0\).

### E. Transfer and review

- **7.15:** Find the tangent line to \(y=e^x\) at \(x=0\).
- **7.16:** Differentiate \(e^{1/x}\).
- **7.17:** Differentiate \(\ln(\ln x)\) for \(x>1\).
- **7.18:** Use the tangent approximation \(e^h\approx1+h\) to estimate \(e^{0.01}\), and state the sign of the error.
- **7.19:** Show that \(\dfrac{d}{dx}\ln x=1/x\) using the difference quotient and the standard limit \(\ln(1+u)/u\to1\).

### F. Optional challenge

- **7.20:** Find \(k\) such that \(f(x)=e^{kx}\) satisfies \(f'=7f\).

<!-- SOLUTIONS -->

**7.R1** \(e^{a+b}=e^ae^b\).

**7.R2** \(\boxed{2}\).

**7.R3** \(\boxed{2x}\).

**7.G1** \(\boxed{3e^{3x}}\).

**7.G2** \(\dfrac{1}{2x}\cdot2=\boxed{\dfrac1x}\) for \(x>0\).

**7.01** \(\boxed{e^x}\).

**7.02** \(\boxed{5e^{5x}}\).

**7.03** \(\boxed{-e^{-x}}\).

**7.04** \(\boxed{1/x}\), \(x>0\).

**7.05** \(\dfrac{1}{3x}\cdot3=\boxed{1/x}\), \(x>0\).

**7.06** \(\boxed{2^x\ln2}\).

**7.07** Product rule: \(1\cdot e^x+x e^x=\boxed{e^x(1+x)}\).

**7.08** \(\boxed{2xe^{x^2}}\).

**7.09** \(\boxed{\dfrac{2x}{x^2+1}}\).

**7.10** The inner derivative of \(2x\) is \(2\), so the derivative is \(\boxed{2e^{2x}}\). The learner omitted the chain-rule factor.

**7.11** For example, \(x=y=1\): \(\ln2\approx0.693\), while \(\ln1+\ln1=0\). The product law is \(\boxed{\ln(xy)=\ln x+\ln y}\) for positive \(x,y\), not a sum law.

**7.12** \(P'(t)=20e^{0.2t}\), so \(P'(0)=\boxed{20}\) people per unit time. The population is growing at about 20 per time unit initially.

**7.13** \(k=\ln2/5\approx0.1386\) per year. \(A'(0)=-kA_0\), so the initial relative decay rate is \(\boxed{-\ln2/5\approx-0.1386}\) per year, or about \(13.86\%\) per year.

**7.14** \(\ln(x^2e^x)=2\ln x+x\), so the derivative is \(\boxed{2/x+1}\), \(x>0\).

**7.15** \(f(0)=1\), \(f'(0)=1\). Tangent: \(\boxed{y=x+1}\).

**7.16** \(e^{1/x}\cdot(-1/x^2)=\boxed{-e^{1/x}/x^2}\), \(x\ne0\).

**7.17** \(\dfrac{1}{\ln x}\cdot\dfrac1x=\boxed{\dfrac{1}{x\ln x}}\), \(x>1\).

**7.18** \(e^{0.01}\approx1+0.01=\boxed{1.01}\). Since \(e^h>1+h\) for \(h>0\), the approximation is below the true value; the error is positive (true minus approximate), about \(5.0\times10^{-5}\).

**7.19** For \(h\ne0\),

\[
\frac{\ln(x+h)-\ln x}{h}
=\frac1x\cdot\frac{\ln(1+h/x)}{h/x}.
\]

Let \(u=h/x\). As \(h\to0\), \(u\to0\), and \(\ln(1+u)/u\to1\). Hence the limit is \(1/x\). The identity uses \(x>0\) and \(x+h>0\).

**7.20** \(f'(x)=ke^{kx}=kf(x)\). Setting \(kf=7f\) for all \(x\) (and \(f(x)>0\)) gives \(\boxed{k=7}\).
