# 14. Substitution and Integration by Parts

**Starting point:** The Fundamental Theorem, chain rule, and product rule.

**Destination:** Reverse the chain rule with substitution, reverse the product rule with integration by parts, and verify antiderivatives by differentiation.

## Readiness check

- **14.R1:** Differentiate \((x^2+1)^3\).
- **14.R2:** Differentiate \(\ln x\).
- **14.R3:** Differentiate \(x\sin x\).

## 14.1 Substitution reverses the chain rule

The chain rule says

\[
\frac{d}{dx}F(g(x))=F'(g(x))g'(x).
\]

Integrating both sides gives

\[
\int F'(g(x))g'(x)\,dx=F(g(x))+C.
\]

If we let \(u=g(x)\), then \(du=g'(x)\,dx\), and the integral becomes

\[
\int F'(u)\,du=F(u)+C.
\]

This is **substitution**. It works when the integrand contains an inner function and (a multiple of) its derivative.

### Worked example: a power

\[
\int 2x(x^2+1)^3\,dx.
\]

Let \(u=x^2+1\), so \(du=2x\,dx\). Then

\[
\int u^3\,du=\frac{u^4}{4}+C
=\frac{(x^2+1)^4}{4}+C.
\]

Check by differentiating: \(\frac14\cdot4(x^2+1)^3\cdot2x=2x(x^2+1)^3\), which matches the integrand.

### Worked example: an exponential

\[
\int x e^{x^2}\,dx.
\]

Let \(u=x^2\), so \(du=2x\,dx\), or \(x\,dx=\tfrac12du\). Then

\[
\frac12\int e^u\,du=\frac12e^u+C
=\frac12e^{x^2}+C.
\]

The factor \(1/2\) is not optional. A common error is to write \(e^{x^2}+C\), which differentiates to \(2xe^{x^2}\), twice too large.

:::figure substitution-chain
Substitution changes the variable and the differential together. The inner derivative must be present, up to a constant factor, for the reversal to work directly.
:::

## 14.2 Definite integrals and changed limits

For a definite integral, change the limits with the variable:

\[
\int_a^b f(g(x))g'(x)\,dx
=\int_{g(a)}^{g(b)}f(u)\,du.
\]

Do not mix \(x\)-limits with a \(u\)-integrand.

### Worked example: changed limits

\[
\int_0^1 x(x^2+1)^3\,dx.
\]

Let \(u=x^2+1\), \(du=2x\,dx\). When \(x=0\), \(u=1\); when \(x=1\), \(u=2\). Then

\[
\frac12\int_1^2 u^3\,du
=\frac12\left[\frac{u^4}{4}\right]_1^2
=\frac18(16-1)=\frac{15}{8}.
\]

Alternatively, find the antiderivative \((x^2+1)^4/8\) and evaluate from \(0\) to \(1\); both methods agree.

## 14.3 When substitution is not direct

If the inner derivative is off by a constant factor, adjust constants. For \(\int x\sqrt{x^2+1}\,dx\), \(du=2x\,dx\), so

\[
\int x\sqrt{x^2+1}\,dx
=\frac12\int u^{1/2}\,du
=\frac12\cdot\frac23u^{3/2}+C
=\frac13(x^2+1)^{3/2}+C.
\]

If the inner derivative is missing a variable factor that cannot be supplied by a constant, substitution alone may fail. For example, \(\int e^{x^2}\,dx\) has no elementary antiderivative in terms of the standard functions. That is a statement about the class of elementary antiderivatives, not a claim that the function is unimportant; numerical methods and series handle it.

## 14.4 Integration by parts

The product rule is

\[
(uv)'=u'v+uv'.
\]

Integrating and rearranging gives

\[
\int u\,dv=uv-\int v\,du.
\]

This is **integration by parts**. It trades one integral for another, ideally simpler. A common choice strategy is LIATE: prefer logarithmic, inverse trigonometric, algebraic, trigonometric, exponential for \(u\), because those functions simplify when differentiated.

### Worked example: a polynomial times cosine

\[
\int x\cos x\,dx.
\]

Choose \(u=x\), \(dv=\cos x\,dx\). Then \(du=dx\), \(v=\sin x\), and

\[
\int x\cos x\,dx=x\sin x-\int\sin x\,dx
=x\sin x+\cos x+C.
\]

Check: derivative is \(\sin x+x\cos x-\sin x=x\cos x\).

### Worked example: a logarithm

\[
\int\ln x\,dx.
\]

Choose \(u=\ln x\), \(dv=dx\). Then \(du=dx/x\), \(v=x\), and

\[
\int\ln x\,dx=x\ln x-\int x\cdot\frac1x\,dx
=x\ln x-x+C.
\]

The integrand has no obvious substitution; parts turns the logarithm into a simpler expression.

:::figure parts-area
Integration by parts reverses the product rule. The boundary term \(uv\) accounts for the change at the ends, while the remaining integral accounts for the interior contribution.
:::

## 14.5 Repeated parts and cyclic integrals

Some integrals require parts more than once. For \(\int x^2e^x\,dx\), choose \(u=x^2\), \(dv=e^x dx\). Then

\[
\int x^2e^x\,dx=x^2e^x-2\int xe^x\,dx.
\]

Apply parts again to \(\int xe^x dx\):

\[
\int xe^x\,dx=xe^x-e^x.
\]

Thus

\[
\int x^2e^x\,dx=x^2e^x-2xe^x+2e^x+C
=e^x(x^2-2x+2)+C.
\]

For cyclic integrals such as \(\int e^x\sin x\,dx\), applying parts twice returns the original integral; solve the resulting equation algebraically. The constant is added at the end.

## 14.6 Choosing a method and checking

Before integrating, ask:

- Is there an inner function whose derivative is present?
- Is the integrand a product where one factor simplifies when differentiated?
- Can algebra, a trigonometric identity, or a split into simpler terms help?
- Is the integral elementary at all?

Differentiate the proposed antiderivative. This check catches missing constants, sign errors, and incorrect coefficients. For definite integrals, also check that the integrand is continuous on the interval; otherwise the FTC may not apply.

## 14.7 Domains and absolute values

\[
\int \frac1x\,dx=\ln|x|+C
\]

for \(x\ne0\). The absolute value is needed because \(\ln x\) is defined only for \(x>0\), while \(1/x\) is defined on both sides. On an interval that does not cross zero, the sign is constant; the absolute value handles both cases.

For \(\int 1/(x+2)\,dx=\ln|x+2|+C\), the singularity is at \(x=-2\). The antiderivative is valid on intervals excluding \(-2\).

### Guided practice

- **14.G1:** Evaluate \(\int 2xe^{x^2}\,dx\).
- **14.G2:** Evaluate \(\int x\cos x\,dx\).

## Chapter summary

Substitution reverses the chain rule and requires the inner derivative, up to a constant. For definite integrals, change the limits. Integration by parts reverses the product rule and is useful for products, logarithms, and inverse trigonometric functions. Repeated parts may be needed. Always check an antiderivative by differentiating and respect domains and singularities.

## Independent exercises

### A. Fluency

- **14.01:** Evaluate \(\int(2x+1)^3\,dx\).
- **14.02:** Evaluate \(\int x\sqrt{x^2+1}\,dx\).
- **14.03:** Evaluate \(\int e^{3x}\,dx\).
- **14.04:** Evaluate \(\int \frac{1}{x+2}\,dx\).
- **14.05:** Evaluate \(\int_0^1 x(x^2+1)^3\,dx\).
- **14.06:** Evaluate \(\int_1^e \frac1x\,dx\).

### B. Understanding

- **14.07:** Evaluate \(\int xe^{x^2}\,dx\).
- **14.08:** Evaluate \(\int\ln x\,dx\) using parts.
- **14.09:** Evaluate \(\int xe^x\,dx\).

### C. Error analysis

- **14.10:** A learner writes \(\int e^{2x}\,dx=e^{2x}+C\). Correct the answer and explain the missing factor.
- **14.11:** A learner writes \(\int 1/x\,dx=\ln x+C\) for all \(x\ne0\). Correct the domain issue.

### D. Applications

- **14.12:** A velocity is \(v(t)=\cos(3t)\) m/s. Find the displacement on \([0,\pi/6]\).
- **14.13:** Evaluate \(\int \frac{x}{x^2+1}\,dx\).
- **14.14:** Find the area under \(y=xe^{x^2}\) from \(x=0\) to \(x=1\).

### E. Transfer and review

- **14.15:** Evaluate \(\int x\sin x\,dx\).
- **14.16:** Evaluate \(\int x^2\ln x\,dx\) for \(x>0\).
- **14.17:** Evaluate \(\int x\sqrt{x+1}\,dx\).
- **14.18:** Evaluate \(\int\arctan x\,dx\).
- **14.19:** Evaluate \(\int \frac{e^{\sqrt x}}{\sqrt x}\,dx\).

### F. Optional challenge

- **14.20:** Derive \(\int\ln x\,dx=x\ln x-x+C\) by parts and verify the result by differentiation.

<!-- SOLUTIONS -->

**14.R1** \(6x(x^2+1)^2\).

**14.R2** \(1/x\) for \(x>0\).

**14.R3** \(\sin x+x\cos x\).

**14.G1** Let \(u=x^2\), \(du=2x\,dx\): \(\int e^u du=e^u+C=\boxed{e^{x^2}+C}\).

**14.G2** Parts with \(u=x\), \(dv=\cos x\,dx\): \(x\sin x-\int\sin x\,dx=\boxed{x\sin x+\cos x+C}\).

**14.01** Let \(u=2x+1\), \(du=2dx\): \(\frac12\int u^3du=\frac18u^4+C=\boxed{\frac{(2x+1)^4}{8}+C}\).

**14.02** \(u=x^2+1\), \(du=2x dx\): \(\frac12\int u^{1/2}du=\frac13u^{3/2}+C=\boxed{\frac{(x^2+1)^{3/2}}3+C}\).

**14.03** \(\boxed{\frac{e^{3x}}3+C}\).

**14.04** \(\boxed{\ln|x+2|+C}\), valid on intervals not containing \(-2\).

**14.05** With \(u=x^2+1\), limits \(1\) to \(2\):

\[
\frac12\int_1^2u^3du=\frac12\cdot\frac{16-1}{4}=\boxed{\frac{15}{8}}.
\]

**14.06** \(\left[\ln x\right]_1^e=1-0=\boxed{1}\).

**14.07** \(u=x^2\), \(du=2x dx\): \(\frac12e^{x^2}+C\). \(\boxed{\frac12e^{x^2}+C}\).

**14.08** Parts with \(u=\ln x\), \(dv=dx\): \(x\ln x-\int1\,dx=\boxed{x\ln x-x+C}\).

**14.09** Parts with \(u=x\), \(dv=e^x dx\): \(xe^x-\int e^x dx=\boxed{xe^x-e^x+C}\).

**14.10** The inner derivative of \(2x\) is \(2\), so the antiderivative is \(\boxed{e^{2x}/2+C}\). Differentiating \(e^{2x}\) gives \(2e^{2x}\), twice the integrand.

**14.11** The correct antiderivative is \(\boxed{\ln|x|+C}\). For \(x<0\), \(\ln x\) is not real, but \(1/x\) is defined; the absolute value covers both signs on intervals not containing zero.

**14.12** \(\int_0^{\pi/6}\cos(3t)\,dt=\left[\frac13\sin(3t)\right]_0^{\pi/6}=\frac13\sin(\pi/2)=\boxed{\frac13\text{ m}}\).

**14.13** \(u=x^2+1\), \(du=2x dx\): \(\frac12\ln(x^2+1)+C\). Since \(x^2+1>0\), no absolute value is needed. \(\boxed{\frac12\ln(x^2+1)+C}\).

**14.14** \(u=x^2\), \(du=2x dx\): \(\frac12\int_0^1 e^u du=\frac12(e-1)=\boxed{\frac{e-1}{2}}\).

**14.15** Parts with \(u=x\), \(dv=\sin x\,dx\): \(-x\cos x+\int\cos x\,dx=\boxed{-x\cos x+\sin x+C}\).

**14.16** Parts with \(u=\ln x\), \(dv=x^2dx\): \(v=x^3/3\), so

\[
\int x^2\ln x\,dx=\frac{x^3}{3}\ln x-\frac13\int x^2dx
=\boxed{\frac{x^3}{3}\ln x-\frac{x^3}{9}+C}.
\]

**14.17** Let \(u=x+1\), so \(x=u-1\), \(dx=du\):

\[
\int(u-1)u^{1/2}du=\frac25u^{5/2}-\frac23u^{3/2}+C
=\boxed{\frac25(x+1)^{5/2}-\frac23(x+1)^{3/2}+C}.
\]

**14.18** Parts with \(u=\arctan x\), \(dv=dx\): \(v=x\), \(du=dx/(1+x^2)\), so

\[
\int\arctan x\,dx=x\arctan x-\int\frac{x}{1+x^2}dx
=\boxed{x\arctan x-\frac12\ln(1+x^2)+C}.
\]

**14.19** Let \(u=\sqrt x\), \(du=dx/(2\sqrt x)\): \(2\int e^u du=2e^u+C=\boxed{2e^{\sqrt x}+C}\).

**14.20** Take \(u=\ln x\), \(dv=dx\), so \(du=dx/x\) and \(v=x\). Then

\[
\int\ln x\,dx=x\ln x-\int x\cdot\frac1x\,dx=x\ln x-x+C.
\]

Differentiating: \(1\cdot\ln x+x\cdot(1/x)-1=\ln x\), which matches the integrand. The domain is \(x>0\).
