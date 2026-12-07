# 2. Limits: Approaching Without Arriving

**Starting point:** Function notation, factoring, and rational expressions from Chapters 1 and Volume 2.

**Destination:** Estimate and evaluate limits, distinguish one-sided from two-sided limits, and understand the precise meaning well enough to use it correctly.

## Readiness check

- **2.R1:** Evaluate \(f(x)=3x+1\) at \(x=2\).
- **2.R2:** Factor \(x^2-9\).
- **2.R3:** Simplify \(\dfrac{x^2-4}{x-2}\) for \(x\ne2\).

Review factoring and conjugate multiplication if needed.

## 2.1 The value at a point is not the approach

A limit describes what outputs approach as inputs approach a chosen value. Write

\[
\lim_{x\to a} f(x)=L
\]

when the values \(f(x)\) can be made arbitrarily close to \(L\) by taking \(x\) sufficiently close to \(a\), but not equal to \(a\).

The function need not be defined at \(a\). Even when it is, its value there does not control the limit. For

\[
f(x)=\frac{x^2-1}{x-1},
\]

the formula is undefined at \(x=1\), but for \(x\ne1\),

\[
\frac{x^2-1}{x-1}=\frac{(x-1)(x+1)}{x-1}=x+1.
\]

As \(x\) approaches \(1\), the outputs approach \(2\). Thus the limit is \(2\), while \(f(1)\) does not exist. The graph has a hole at \((1,2)\).

A table can suggest a limit. Values at \(x=0.9,0.99,1.01,1.1\) approach \(2\). But a table samples finitely many inputs, and another function could agree at those samples and behave differently between them. Algebra or a valid theorem must supply the conclusion.

## 2.2 One-sided limits and two-sided existence

The **left-hand limit** uses inputs \(x<a\); the **right-hand limit** uses inputs \(x>a\). We write

\[
\lim_{x\to a^-}f(x),\qquad \lim_{x\to a^+}f(x).
\]

The two-sided limit exists exactly when both one-sided limits exist and are equal:

\[
\lim_{x\to a}f(x)=L
\quad\Longleftrightarrow\quad
\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L.
\]

:::figure one-sided-limit
At \(x=2\) the left-hand outputs approach \(1\), while the right-hand outputs approach \(3\). Because the one-sided limits disagree, the two-sided limit does not exist.
:::

A function with a jump therefore has no two-sided limit at the jump, even if both one-sided limits exist. At an endpoint of a domain, only the relevant one-sided limit is available.

## 2.3 Infinite limits are not finite limits

If \(1/x^2\) grows without bound as \(x\to0\), we write

\[
\lim_{x\to0}\frac1{x^2}=+\infty.
\]

This notation describes a trend, not a real number. Infinity is not a value in the domain, and the limit does not exist as a finite limit. Saying "the limit is infinity" is shorthand for unbounded growth.

For \(1/x\), the left-hand values tend to \(-\infty\) and the right-hand values to \(+\infty\). Since the one-sided trends disagree, we do not write \(+\infty\); we say the two-sided limit does not exist. The line \(x=0\) is a vertical asymptote in both examples.

## 2.4 Limit laws and direct substitution

If the limits of \(f\) and \(g\) exist at \(a\), then

\[
\lim (f\pm g)=\lim f\pm\lim g,\qquad
\lim (fg)=(\lim f)(\lim g),
\]

and

\[
\lim \frac{f}{g}=\frac{\lim f}{\lim g}
\]

provided \(\lim g\ne0\). Constants factor out, and a constant function has limit equal to its constant.

Polynomials and rational functions are built from these operations. If a rational function is defined at \(a\), direct substitution gives its limit. For example,

\[
\lim_{x\to2}(3x^2-x+1)=12-2+1=11.
\]

If substitution gives \(0/0\), the expression is **indeterminate**: it does not determine a value by itself. Algebra may reveal a common factor, or a different method may be needed. If substitution gives a nonzero number divided by zero, the limit is infinite or fails to exist; it is not an ordinary finite limit.

## 2.5 Algebraic rewriting

### Worked example: a removable factor

\[
\lim_{x\to3}\frac{x^2-9}{x-3}
=\lim_{x\to3}\frac{(x-3)(x+3)}{x-3}
=\lim_{x\to3}(x+3)=6.
\]

The cancellation is legitimate because the limit uses \(x\ne3\). We never divide by zero at the limit point itself.

### Worked example: a conjugate

\[
\lim_{x\to0}\frac{\sqrt{1+x}-1}{x}.
\]

Multiply numerator and denominator by the conjugate \(\sqrt{1+x}+1\):

\[
\frac{(\sqrt{1+x}-1)(\sqrt{1+x}+1)}
{x(\sqrt{1+x}+1)}
=\frac{1+x-1}{x(\sqrt{1+x}+1)}
=\frac{1}{\sqrt{1+x}+1}.
\]

For \(x\ne0\), this is equal to the original expression. Now substitution is safe:

\[
\lim_{x\to0}\frac{1}{\sqrt{1+x}+1}=\frac12.
\]

The original expression is undefined at \(0\), but the limit is \(1/2\).

A **complex fraction** can be simplified by multiplying numerator and denominator by a common denominator. Always state any restriction introduced or removed by the rewriting.

## 2.6 The squeeze principle

If \(g(x)\le f(x)\le h(x)\) near \(a\), and

\[
\lim_{x\to a}g(x)=\lim_{x\to a}h(x)=L,
\]

then \(\lim_{x\to a}f(x)=L\). This is useful when a function oscillates but is trapped.

Since \(-1\le\sin(1/x)\le1\) for \(x\ne0\),

\[
-|x|\le x\sin(1/x)\le |x|.
\]

Both bounds approach \(0\), so the limit is \(0\). The function has no limit of the form "just substitute"; the oscillation is controlled by the factor \(x\).

## 2.7 The precise meaning

The informal phrase "arbitrarily close" has a formal definition. We say \(\lim_{x\to a}f(x)=L\) if, for every \(\varepsilon>0\), there is a \(\delta>0\) such that

\[
0<|x-a|<\delta
\quad\Longrightarrow\quad
|f(x)-L|<\varepsilon.
\]

The order of quantifiers matters: \(\varepsilon\) is chosen first, and \(\delta\) may depend on it. The condition \(0<|x-a|\) excludes the point \(a\) itself. This definition is what makes limit claims independent of tables and pictures.

### Worked example: verifying a linear limit

Claim: \(\lim_{x\to2}(3x+1)=7\). Given \(\varepsilon>0\), choose \(\delta=\varepsilon/3\). If \(0<|x-2|<\delta\), then

\[
|(3x+1)-7|=|3x-6|=3|x-2|<3\delta=\varepsilon.
\]

This proves the limit. For a requested tolerance \(\varepsilon=0.3\), \(\delta=0.1\) works.

The epsilon-delta definition is used here to justify simple linear limits and to explain why a limit is a statement about all tolerances, not a numerical guess. A full course in analysis develops the technique for more general functions.

## 2.8 Limits at infinity

Limits as \(x\to\pm\infty\) describe long-run behaviour. Divide by the highest power in a rational expression:

\[
\lim_{x\to\infty}\frac{3x^2+2}{x^2-1}
=\lim_{x\to\infty}\frac{3+2/x^2}{1-1/x^2}=3.
\]

The result describes a horizontal asymptote \(y=3\). It does not say the function equals \(3\), only that it approaches \(3\) for large inputs. Long-run limits are central to improper integrals and series later.

### Guided practice

- **2.G1:** Evaluate \(\lim_{x\to3}\dfrac{x^2-9}{x-3}\).
- **2.G2:** Evaluate \(\lim_{x\to0}\dfrac{\sqrt{1+x}-1}{x}\).

## Chapter summary

A limit describes approach, not necessarily the value at the point. Two-sided limits require matching one-sided limits. Infinite limits describe unbounded trends. Limit laws justify direct substitution when defined; algebra, conjugates, and squeezing handle indeterminate forms. The epsilon-delta definition makes the informal idea precise. Tables and graphs suggest, but do not prove, limits.

## Independent exercises

### A. Fluency

- **2.01:** Evaluate \(\lim_{x\to2}(3x+1)\).
- **2.02:** Evaluate \(\lim_{x\to1}(x^2+2x)\).
- **2.03:** Evaluate \(\lim_{x\to2}\dfrac{x^2-4}{x-2}\).
- **2.04:** Evaluate \(\lim_{x\to-1}\dfrac{x^2-1}{x+1}\).
- **2.05:** Evaluate \(\lim_{x\to0}\dfrac{2x^2+x}{x}\).
- **2.06:** Evaluate \(\lim_{x\to4}\dfrac{\sqrt{x}-2}{x-4}\).

### B. Understanding

- **2.07:** Evaluate \(\lim_{x\to0}\dfrac{|x|}{x}\), considering both sides.
- **2.08:** Let \(f(x)=x+1\) for \(x<1\) and \(f(x)=3\) for \(x\ge1\). Does \(\lim_{x\to1}f(x)\) exist? Explain.
- **2.09:** Evaluate \(\lim_{x\to0}x\sin(1/x)\) and explain the role of squeezing.

### C. Error analysis

- **2.10:** A learner sees \(0/0\) and concludes the limit does not exist. Explain why this is not a valid conclusion, using \(\lim_{x\to2}(x^2-4)/(x-2)\).
- **2.11:** A learner claims \(\lim_{x\to0}1/x=0\) because "the numerator is 1 and the denominator is small." Correct the reasoning.

### D. Applications

- **2.12:** A drug concentration is \(C(t)=\dfrac{5t}{t+1}\) mg/L after \(t\) hours. Find \(\lim_{t\to\infty}C(t)\) and interpret it.
- **2.13:** The average cost of producing \(q\) items is \(A(q)=\dfrac{1000+5q}{q}\) dollars per item. Find \(\lim_{q\to\infty}A(q)\).
- **2.14:** For \(f(x)=x^2\), the secant slope from \(2\) to \(2+h\) is \(4+h\). Find the limit as \(h\to0\) and interpret it geometrically.

### E. Transfer and review

- **2.15:** Evaluate \(\lim_{h\to0}\dfrac{(2+h)^2-4}{h}\).
- **2.16:** Evaluate \(\lim_{x\to1}\dfrac{x^2+x-2}{x-1}\).
- **2.17:** A table of values suggests \(\lim_{x\to0}(\sqrt{1+x}-1)/x=0.5\). Does the table prove the limit? Explain what would be needed.
- **2.18:** For \(f(x)=3x+1\), use the epsilon-delta definition to verify \(\lim_{x\to2}f(x)=7\). For \(\varepsilon=0.3\), give a suitable \(\delta\).
- **2.19:** Find \(a\) so that \(\lim_{x\to2}f(x)\) exists, where \(f(x)=x+a\) for \(x<2\) and \(f(x)=3x-1\) for \(x>2\).

### F. Optional challenge

- **2.20:** Prove from the epsilon-delta definition that \(\lim_{x\to2}(2x+1)=5\).

<!-- SOLUTIONS -->

**2.R1** \(3(2)+1=\boxed{7}\).

**2.R2** \(\boxed{(x-3)(x+3)}\).

**2.R3** Factor: \(\dfrac{(x-2)(x+2)}{x-2}=\boxed{x+2}\), valid for \(x\ne2\).

**2.G1** Factor and cancel for \(x\ne3\): \(\dfrac{(x-3)(x+3)}{x-3}=x+3\). The limit is \(\boxed{6}\). The hole at \(x=3\) does not affect the approach.

**2.G2** Multiply by the conjugate:

\[
\frac{\sqrt{1+x}-1}{x}\cdot\frac{\sqrt{1+x}+1}{\sqrt{1+x}+1}
=\frac{x}{x(\sqrt{1+x}+1)}=\frac1{\sqrt{1+x}+1}.
\]

As \(x\to0\), this tends to \(1/(1+1)=\boxed{1/2}\).

**2.01** Direct substitution: \(3(2)+1=\boxed{7}\).

**2.02** \(1+2=\boxed{3}\).

**2.03** Factor: \((x-2)(x+2)/(x-2)=x+2\to\boxed{4}\).

**2.04** \((x-1)(x+1)/(x+1)=x-1\to\boxed{-2}\).

**2.05** Factor \(x(2x+1)/x=2x+1\to\boxed{1}\), for \(x\ne0\).

**2.06** Multiply by \(\sqrt{x}+2\):

\[
\frac{\sqrt{x}-2}{x-4}
=\frac{x-4}{(x-4)(\sqrt{x}+2)}
=\frac1{\sqrt{x}+2}\to\boxed{\frac14}.
\]

**2.07** For \(x<0\), \(|x|/x=-1\). For \(x>0\), \(|x|/x=1\). The one-sided limits differ, so the two-sided limit \(\boxed{\text{does not exist}}\).

**2.08** Left limit: \(x+1\to2\). Right limit: the constant value is \(3\). Since \(2\ne3\), the limit \(\boxed{\text{does not exist}}\). The function value \(f(1)=3\) does not repair the mismatch.

**2.09** Since \(-1\le\sin(1/x)\le1\), multiplying by \(|x|\ge0\) gives \(-|x|\le x\sin(1/x)\le|x|\). Both bounds tend to \(0\), so the limit is \(\boxed{0}\). The oscillation is squeezed to zero by the factor \(x\).

**2.10** \(0/0\) is an indeterminate form, not a value. Here factoring gives \((x-2)(x+2)/(x-2)=x+2\) for \(x\ne2\), so the limit is \(\boxed{4}\). The expression is undefined at \(2\), but the approach is defined.

**2.11** As \(x\to0^+\), \(1/x\to+\infty\); as \(x\to0^-\), \(1/x\to-\infty\). The values do not approach \(0\); they grow without bound in magnitude. The two-sided limit \(\boxed{\text{does not exist}}\).

**2.12** Divide numerator and denominator by \(t\):

\[
C(t)=\frac{5}{1+1/t}\to\boxed{5}\text{ mg/L}.
\]

The concentration approaches a long-run level of \(5\) mg/L; it does not become exactly \(5\) at any finite time in this model.

**2.13** \(A(q)=1000/q+5\to\boxed{5}\) dollars per item. The fixed cost is spread over more items, so the average cost approaches the variable cost per item.

**2.14** \(4+h\to\boxed{4}\). Geometrically, the secant slopes approach the tangent slope at \(x=2\) on \(y=x^2\).

**2.15** Expand: \((4+4h+h^2-4)/h=4+h\to\boxed{4}\).

**2.16** Factor: \((x-1)(x+2)/(x-1)=x+2\to\boxed{3}\).

**2.17** \(\boxed{\text{No}}\). A finite table samples finitely many inputs and cannot rule out different behaviour between them. An algebraic simplification or an epsilon-delta proof is needed. The table is useful evidence and a check on the algebra.

**2.18** Given \(\varepsilon>0\), take \(\delta=\varepsilon/3\). If \(0<|x-2|<\delta\), then \(|3x+1-7|=3|x-2|<3\delta=\varepsilon\). For \(\varepsilon=0.3\), \(\boxed{\delta=0.1}\) works (any smaller positive value also works).

**2.19** Left limit: \(2+a\). Right limit: \(3(2)-1=5\). For the two-sided limit to exist, \(2+a=5\), so \(\boxed{a=3}\).

**2.20** Let \(\varepsilon>0\). Choose \(\delta=\varepsilon/2\). If \(0<|x-2|<\delta\), then

\[
|(2x+1)-5|=|2x-4|=2|x-2|<2\delta=\varepsilon.
\]

Therefore, by the epsilon-delta definition, the limit is \(5\). The proof uses only the definition and the choice of \(\delta\); it does not rely on a graph or a table.
