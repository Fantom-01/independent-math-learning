# Calculus

**Volume 7 · Mathematics for Independent Learners**

## How to use this book

Calculus studies two linked ideas: instantaneous change and accumulated change. A derivative measures how fast something changes at a moment; an integral adds up many small contributions. The Fundamental Theorem of Calculus shows that these ideas are inverse to one another under suitable conditions.

The book begins with average rates and secant lines, then develops limits and continuity before defining the derivative. That order matters. A derivative is a limit, and many apparent paradoxes disappear when the limit is understood as an approach rather than a substituted value. Integration is introduced through finite sums before the Fundamental Theorem supplies a shortcut.

### Prerequisites

Use arithmetic and algebra from Volumes 1–2, coordinates, graphs, functions, exponentials, logarithms, and trigonometry from Volume 3, and the logic and proof language of Volume 4. In particular, be comfortable with function notation, factoring, rational expressions, the unit circle, and the difference between an example and a general argument.

No prior calculus is assumed. Volume 6 is not a prerequisite. Programming experience is not required; computational examples explain the mathematical model before discussing implementation.

### The route through the book

- **Chapters 1–3:** average change, limits, continuity, and existence theorems for roots and extrema.
- **Chapters 4–6:** the derivative definition, algebraic rules, and the chain rule.
- **Chapters 7–9:** exponential, logarithmic, trigonometric, inverse, and implicit differentiation.
- **Chapters 10–11:** derivative geometry, the Mean Value Theorem, optimization, and related rates.
- **Chapters 12–15:** accumulation, Riemann sums, the Fundamental Theorem, substitution, parts, numerical integration, and improper integrals.
- **Chapter 16:** sequences, series, convergence, and Taylor approximation with remainder bounds.

Applications are woven through the chapters: motion, cost and marginal cost, population growth, geometry, optimization, and numerical estimation. They illustrate the mathematics; they do not replace the assumptions needed to model a real situation.

### How to study

Read a worked example with a pencil. Before each step, ask what operation is being used and which condition justifies it. Then attempt the guided practice before the independent exercises.

For a derivative, check the domain and the units. For an integral, check whether the integrand is continuous and whether the answer should be signed or geometric area. For an optimization problem, check endpoints and whether a local extremum is actually global. For a series or Taylor approximation, distinguish a finite approximation from an equality and state the remainder condition.

Keep two questions in view:

- **Local:** what happens near this point, and at what rate?
- **Global:** what is the total change, the overall best value, or the long-run behaviour?

Neither question replaces the other. A derivative can be correct at a point while the function behaves differently elsewhere. An integral can be finite while the function is unbounded, provided the improper limit exists.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return.

For example, **4.R1** is a readiness check, **4.G1** is guided practice, and **4.12** is Independent Exercise 12 of Chapter 4. Multipart questions retain one label. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

Try a problem before reading its solution. Afterwards, reconstruct the reasoning without copying. A correct answer with unjustified steps is not equivalent to an explanation.

### Conventions

- Functions are real-valued unless stated otherwise. Domains are the natural domains of the formulas, subject to any stated restriction.
- Angles in calculus formulas are in radians unless degrees are explicitly indicated.
- \(f'\), \(dy/dx\), and \(df/dx\) denote the derivative. A prime does not mean a reciprocal.
- \(\int_a^b f(x)\,dx\) is a signed integral. Geometric area uses \(|f|\) or separate positive regions.
- Indefinite integrals include \(+C\). Definite integrals do not.
- Limits are finite unless \(+\infty\) or \(-\infty\) is explicitly used to describe a trend. An infinite limit is not a real limit value.
- Open and closed endpoints matter. Intervals are stated explicitly when existence or differentiability depends on them.
- Exact fractions and radicals remain exact. Decimal approximations are labelled and, where a precision claim is made, accompanied by an error bound.

### Exact mathematics and numerical work

Calculus uses limiting arguments, not just plots. A graph can suggest a tangent, a root, or a convergence value; it cannot by itself prove a statement about all inputs. Numerical tables and finite Riemann sums are evidence and checks, not substitutes for definitions and theorems.

Several existence theorems are stated and used without full proof: the Intermediate Value Theorem, the Extreme Value Theorem, the Mean Value Theorem, the integrability of continuous functions, the inverse-function theorem, convergence tests for series, and Taylor's theorem with Lagrange remainder. Their hypotheses are stated explicitly because applying them without those hypotheses produces false conclusions.

Computational checks in this volume verify selected symbolic results and finite numerical identities. They do not prove the prose or every general claim.

### What this volume does—and does not—promise

The book gives a substantial first course in single-variable calculus. It develops differentiation, integration, elementary techniques, numerical approximation, improper integrals, series, and Taylor approximation at a level that prepares for multivariable calculus, differential equations, probability, and numerical methods.

It does not claim a complete real-analysis treatment of limits, a full proof of every convergence theorem, multivariable calculus, differential equations, measure theory, or numerical analysis. Those are later subjects. The aim is independent reasoning: know what a calculation means, which hypotheses justify it, and how to check whether its answer solves the actual problem.


---

# 1. Functions, Change, and Secant Lines

**Starting point:** Function notation, coordinates, and elementary algebra from Volumes 1–3.

**Destination:** Measure average change, interpret secant slopes with units, and form a difference quotient that prepares the derivative.

## Readiness check

- **1.R1:** Evaluate \(f(x)=2x^2-3\) at \(x=-1\).
- **1.R2:** Find the slope of the line through \((1,3)\) and \((4,9)\).
- **1.R3:** State the domain of \(g(x)=1/(x-2)\).

Review function notation and slope if needed.

## 1.1 A function pairs inputs with outputs

A function assigns exactly one output to each allowed input. The **domain** is the set of allowed inputs; the **range** is the set of outputs actually produced. For \(f(x)=x^2\), the natural domain is all real numbers and the range is \([0,\infty)\).

Two functions with different domains are different functions even when a formula looks similar. The expression \(1/x\) is undefined at \(x=0\), so its natural domain is \(\mathbb R\setminus\{0\}\). A model may also impose a smaller domain: a quantity of production cannot be negative, and a population formula may be used only while its assumptions remain plausible.

A graph displays the pairs \((x,f(x))\). Reading a graph is not the same as proving a formula. A plot shows sampled or drawn points; it can suggest a pattern, but a mathematical claim about every input needs an argument.

## 1.2 Change is measured over an interval

Suppose a quantity \(y=f(x)\) changes from \(x=a\) to \(x=b\). The change in input is

\[
\Delta x=b-a,
\]

and the change in output is

\[
\Delta y=f(b)-f(a).
\]

The **average rate of change** of \(f\) on \([a,b]\) is

\[
\frac{\Delta y}{\Delta x}
=\frac{f(b)-f(a)}{b-a}.
\]

The denominator must be nonzero, so \(a\ne b\). The order matters in the same way that a displacement has a direction: reversing the interval changes the sign of both numerator and denominator, leaving the quotient unchanged. Thus the average rate on \([a,b]\) equals that on \([b,a]\).

Units are part of the meaning. If \(C(q)\) is a cost in dollars and \(q\) is a number of items, then

\[
\frac{\Delta C}{\Delta q}
\]

has units of dollars per item. If \(s(t)\) is a position in metres and \(t\) is time in seconds, the average rate has units of metres per second.

:::figure secant-average-rate
The average rate of change on \([1,3]\) is the slope of the secant line through \((1,1)\) and \((3,9)\). For \(f(x)=x^2\) this slope is \(4\).
:::

## 1.3 The secant line records an average

The line through \((a,f(a))\) and \((b,f(b))\) is called a **secant line**. Its slope is the average rate of change. This is a geometric restatement, not a new definition.

### Worked example: a quadratic on an interval

For \(f(x)=x^2\) on \([1,3]\),

\[
\frac{f(3)-f(1)}{3-1}
=\frac{9-1}{2}=4.
\]

The secant line has slope \(4\). It passes through \((1,1)\), so its equation is

\[
y-1=4(x-1),\qquad y=4x-3.
\]

Check: at \(x=3\), the line gives \(4(3)-3=9=f(3)\). At \(x=1\), it gives \(1=f(1)\).

The fact that the secant touches the parabola at both endpoints does not mean the parabola is linear. Between those endpoints the graph bends below the secant. The slope \(4\) describes the net change over the whole interval, not the steepness at every point.

## 1.4 A difference quotient uses a variable step

To study change near a fixed input \(x\), write the second input as \(x+h\). The **difference quotient** is

\[
\frac{f(x+h)-f(x)}{h},\qquad h\ne 0.
\]

It is the slope of the secant through \(x\) and \(x+h\). The symbol \(h\) may be positive or negative; it may not be zero, because division by zero is undefined.

### Worked example: simplifying before substituting

For \(f(x)=x^2\) and \(x=2\),

\[
\frac{f(2+h)-f(2)}{h}
=\frac{(2+h)^2-4}{h}
=\frac{4+4h+h^2-4}{h}
=\frac{h(4+h)}{h}
=4+h,
\]

provided \(h\ne0\). The cancellation is valid because \(h\) is nonzero. At \(h=0\) the original quotient is undefined, even though the simplified expression \(4+h\) equals \(4\) there.

This distinction will matter for limits. We are interested in what happens as \(h\) approaches zero, not in evaluating the quotient at zero.

## 1.5 Linear functions have constant rate

For \(f(x)=mx+c\),

\[
\frac{f(b)-f(a)}{b-a}
=\frac{(mb+c)-(ma+c)}{b-a}
=\frac{m(b-a)}{b-a}=m.
\]

Every secant has the same slope \(m\), and the graph is a straight line. Conversely, a function whose average rate is the same on every interval has a linear graph. This is a useful baseline: nonlinear functions are exactly those whose average rate can vary with the interval.

For \(f(x)=x^2\), average rates on \([0,1]\), \([1,2]\), and \([2,3]\) are \(1\), \(3\), and \(5\). The rate grows as \(x\) grows. A single average cannot summarize the whole function.

## 1.6 Shrinking intervals suggest an instantaneous rate

If a car travels \(s(t)=5t^2\) metres in \(t\) seconds, its average speed from \(t=1\) to \(t=1+h\) is

\[
\frac{5(1+h)^2-5}{h}
=\frac{5+10h+5h^2-5}{h}
=10+5h.
\]

For \(h=1\), the average speed is \(15\) m/s. For \(h=0.1\), it is \(10.5\) m/s. For \(h=0.01\), it is \(10.05\) m/s. The numbers suggest that as the interval shrinks, the average speed approaches \(10\) m/s. That limiting value will be the **instantaneous rate** or derivative at \(t=1\).

The numerical pattern is evidence, not proof. Infinitely many functions agree at the sampled points and differ between them. Chapter 4 replaces the pattern with a definition and an algebraic limit.

:::figure limit-hole
A graph can suggest a limiting height even when the function is undefined there. The hole at \(x=1\) is a warning: the value at a point and the limiting value near it are separate questions.
:::

## 1.7 Models, units, and reasonable domains

A formula is only part of a model. Ask:

- What do the input and output measure?
- Which inputs are physically or mathematically allowed?
- Is the rate positive, negative, or zero, and what does its sign mean?
- Does a straight line or a curve better match the mechanism?

For example, a cost function may be approximately linear over a small production range but not over all scales. Extrapolating far outside the data is an assumption, not a consequence of the formula.

### Guided practice

- **1.G1:** For \(f(x)=x^2\), simplify \(\dfrac{f(2+h)-f(2)}{h}\) and evaluate it at \(h=0.5\).
- **1.G2:** For \(s(t)=5t^2\), compute the average speed on \([1,3]\) and on \([1,1.1]\).

## Chapter summary

A function's average rate of change on \([a,b]\) is \(\Delta y/\Delta x\), the slope of the secant line. The difference quotient uses a variable step \(h\) and simplifies to an expression valid for \(h\ne0\). Shrinking \(h\) suggests an instantaneous rate, but a limit argument is needed to establish it. Units and domain restrictions are part of every applied interpretation.

## Independent exercises

### A. Fluency

- **1.01:** For \(f(x)=3x-4\), compute \(f(2)\) and \(f(a+1)\).
- **1.02:** State the natural domain of \(f(x)=\sqrt{x-3}\).
- **1.03:** Find the average rate of \(g(x)=x^2+1\) on \([1,4]\).
- **1.04:** Find the average rate of \(h(x)=1/x\) on \([1,2]\).
- **1.05:** Find the average rate of \(f(x)=x^3\) on \([1,2]\).
- **1.06:** For \(s(t)=t^2+t\), find the average rate on \([2,4]\).

### B. Understanding

- **1.07:** A cost function \(C(q)\) is measured in dollars and \(q\) in items. Interpret the units and sign of \(\Delta C/\Delta q\).
- **1.08:** Explain why a secant slope describes an average rather than an instantaneous rate.
- **1.09:** Simplify \(\dfrac{f(3+h)-f(3)}{h}\) for \(f(x)=x^2\), stating the restriction on \(h\).

### C. Error analysis

- **1.10:** A learner computes the average rate of \(f(x)=x^2\) on \([1,4]\) as \((16-1)/4\). Correct the calculation and explain the mistake.
- **1.11:** A learner writes the average rate as \(\dfrac{f(b)-f(a)}{f(b)-f(a)}\). Explain why this is wrong and give the correct formula.

### D. Applications

- **1.12:** A population is modelled by \(P(t)=1000\cdot2^{t/10}\) for \(t\) in years. Find the average rate of change on \([0,20]\).
- **1.13:** A falling object has position \(s(t)=4t^2\) metres at time \(t\) seconds. Find its average velocity on \([2,2.5]\).
- **1.14:** A cost function is \(C(x)=x^2+10x\) dollars for \(x\) items. Find the average cost increase per item from \(x=10\) to \(x=20\).

### E. Transfer and review

- **1.15:** For \(f(x)=x^2\), simplify the difference quotient at \(x=2\), then evaluate it at \(h=0.1,0.01,0.001\). What value do the results approach?
- **1.16:** Find the average rate of \(f(x)=|x|\) on \([-1,2]\).
- **1.17:** A function has average rate \(0\) on \([1,5]\) and \(f(1)=3\). Find \(f(5)\).
- **1.18:** Give an example of a nonconstant function with average rate \(0\) on \([1,5]\). What does this show about average rates?
- **1.19:** A car travels \(100\) km in \(1\) hour, then \(60\) km in \(2\) hours. Find its average speed over the whole trip. Why is this not the arithmetic mean of \(100\) and \(30\) km/h?

### F. Optional challenge

- **1.20:** Show that the average rate of \(f(x)=ax^2+bx+c\) on \([p,q]\) is \(a(p+q)+b\), where \(p\ne q\). Interpret the result as \(q\to p\).



---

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



---

# 3. Continuity and the Intermediate Value Idea

**Starting point:** Limits from Chapter 2 and solving equations from Volume 2.

**Destination:** Test continuity, classify discontinuities, and use the intermediate and extreme value theorems with their hypotheses clearly stated.

## Readiness check

- **3.R1:** Evaluate \(f(x)=x^2\) at \(x=2\).
- **3.R2:** Evaluate \(|x|\) at \(x=0\).
- **3.R3:** Solve \(x^3=8\).

## 3.1 Continuity at a point

A function \(f\) is **continuous at** \(a\) when three conditions hold:

1. \(f(a)\) is defined;
2. \(\lim_{x\to a}f(x)\) exists;
3. \(\lim_{x\to a}f(x)=f(a)\).

The third condition joins the approach to the actual value. A function can have a limit at \(a\) and still be discontinuous there if the value is missing or different. Continuity is a local property: it concerns one input and its neighbours.

A function is continuous on an interval when it is continuous at every interior point and has the appropriate one-sided continuity at included endpoints. Polynomials are continuous everywhere. Rational functions are continuous wherever their denominators are nonzero.

:::figure continuity-types
Three ways continuity can fail: a removable hole, a jump with unequal one-sided limits, and an infinite break. The first can be repaired by defining one value; the other two cannot be repaired by changing a single point.
:::

## 3.2 One-sided continuity and endpoints

At the left endpoint \(a\) of a closed interval, only inputs \(x>a\) are available, so continuity means

\[
\lim_{x\to a^+}f(x)=f(a).
\]

At the right endpoint \(b\), continuity means

\[
\lim_{x\to b^-}f(x)=f(b).
\]

For a piecewise function, test the join from both sides. If the two one-sided limits agree with the defined value, the function is continuous there.

### Worked example: repairing a hole

\[
f(x)=\frac{x^2-1}{x-1}\quad(x\ne1).
\]

For \(x\ne1\), \(f(x)=x+1\), so \(\lim_{x\to1}f(x)=2\). The original function is undefined at \(1\), hence discontinuous there. If we define \(f(1)=2\), the new function is continuous at \(1\). This is a **removable discontinuity**.

By contrast, a jump such as \(f(x)=0\) for \(x<0\) and \(f(x)=1\) for \(x\ge0\) cannot be made continuous by changing only the value at \(0\). The left and right limits are already different.

## 3.3 Combinations of continuous functions

Sums, differences, products, and quotients of continuous functions are continuous wherever the quotient denominator is nonzero. Compositions are continuous when the inner function's output stays in the domain of the outer function and both pieces are continuous.

For example, \(\sqrt{x^2-1}\) is continuous on its domain \((-\infty,-1]\cup[1,\infty)\). It is not defined between \(-1\) and \(1\), so continuity there is not a question. The domain is part of the statement.

A function built from familiar continuous pieces can fail only at a join, a denominator zero, or a point outside a root's domain. Checking those places is usually enough for elementary functions.

## 3.4 The Intermediate Value Theorem

**Intermediate Value Theorem (IVT).** If \(f\) is continuous on the closed interval \([a,b]\), and \(N\) is any number between \(f(a)\) and \(f(b)\), then there is at least one \(c\in[a,b]\) with \(f(c)=N\).

In particular, if \(f(a)\) and \(f(b)\) have opposite signs, then \(f\) has a zero in \((a,b)\). The theorem guarantees existence. It does not say how many zeros there are, and it does not produce the exact location.

:::figure ivt-bisection
A continuous graph that is negative at one endpoint and positive at the other must cross the axis. Bisection traps a crossing inside progressively shorter intervals.
:::

### Worked example: a cubic root

Let \(f(x)=x^3-x-1\). Then \(f(1)=-1<0\) and \(f(2)=5>0\). Since \(f\) is a polynomial, it is continuous on \([1,2]\). The IVT gives a root in \((1,2)\).

Bisection narrows the interval. The midpoint is \(1.5\), and \(f(1.5)=3.375-1.5-1=0.875>0\). The sign change is now on \([1,1.5]\). Next midpoint \(1.25\): \(f(1.25)\approx-0.297<0\), so the root lies in \([1.25,1.5]\). Next midpoint \(1.375\): \(f(1.375)\approx0.225>0\), so the root lies in \([1.25,1.375]\).

Each step halves the interval width. After \(n\) steps the width is \((b-a)/2^n\), so the location is known to that accuracy. This is a genuine numerical method, but its correctness rests on the IVT and on exact sign evaluations, not on a plot.

## 3.5 Uniqueness needs more than the IVT

The IVT guarantees at least one root. To prove there is exactly one, show that the function cannot turn back. For \(f(x)=x^3+x-1\), if \(x_2>x_1\), then

\[
x_2^3>x_1^3
\quad\text{and}\quad
x_2>x_1,
\]

so \(f(x_2)>f(x_1)\). The function is strictly increasing, hence takes any value at most once. Since \(f(0)=-1\) and \(f(1)=1\), the IVT gives one root and monotonicity gives uniqueness.

This argument uses only algebra, not calculus. Later, the derivative will provide a general monotonicity test. The logic is the same: existence from a continuity theorem, uniqueness from a structural property.

## 3.6 The Extreme Value Theorem

**Extreme Value Theorem (EVT).** If \(f\) is continuous on a closed bounded interval \([a,b]\), then \(f\) attains a maximum and a minimum somewhere on \([a,b]\).

Both hypotheses matter. On the open interval \((0,1)\), the continuous function \(f(x)=x\) has no maximum and no minimum. On the unbounded interval \([0,\infty)\), \(f(x)=x\) has no maximum. The function \(1/x\) on \((0,1]\) is continuous but unbounded.

The EVT is an existence theorem. It does not say where the extrema occur; Chapter 10 supplies a method for finding candidates. We label it here because it is used later without a full proof.

## 3.7 Continuity is not differentiability

Continuity permits corners and vertical tangents. The function \(|x|\) is continuous at \(0\), but its graph has a corner; there is no single tangent slope there. Continuity is a weaker condition than having a derivative. Chapter 4 makes this precise.

### Guided practice

- **3.G1:** Is \(f(x)=\dfrac{x^2-1}{x-1}\) continuous at \(x=1\)? If not, can it be repaired?
- **3.G2:** Use the IVT to show that \(x^3-x-1=0\) has a root in \([1,2]\).

## Chapter summary

Continuity at \(a\) requires the value, the limit, and their equality. Piecewise joins and domain boundaries are the usual places to check. The IVT converts a sign change into a root when continuity holds; the EVT guarantees extrema on closed bounded intervals. Both theorems have hypotheses that cannot be omitted. Existence does not imply uniqueness or provide an exact location.

## Independent exercises

### A. Fluency

- **3.01:** Explain why \(f(x)=3x^2-2x+1\) is continuous everywhere.
- **3.02:** State where \(f(x)=1/(x-3)\) is continuous.
- **3.03:** The function \(f(x)=(x^2-4)/(x-2)\) is undefined at \(2\). What value would make it continuous there?
- **3.04:** Find \(a\) so that \(f(x)=x+1\) for \(x<1\) and \(f(x)=ax+3\) for \(x\ge1\) is continuous at \(1\).
- **3.05:** Give an example of a jump discontinuity and state the one-sided limits.
- **3.06:** Give an example of an infinite discontinuity and identify the asymptote.

### B. Understanding

- **3.07:** Why does the IVT require continuity? Give a discontinuous counterexample with values of opposite sign but no zero.
- **3.08:** Does a continuous function with a zero always change sign at that zero? Explain, using \(f(x)=x^2\).
- **3.09:** Explain why the EVT fails for \(f(x)=1/x\) on \((0,1]\).

### C. Error analysis

- **3.10:** A learner concludes that a continuous function with \(f(1)<0<f(2)\) has exactly one root in \((1,2)\). What is wrong?
- **3.11:** A learner sees \(f(-1)<0\) and \(f(1)>0\) and concludes there is a zero, without checking continuity. Give a counterexample.

### D. Applications

- **3.12:** Show that \(x^2=2\) has a solution in \([1,2]\).
- **3.13:** Show that \(\cos x=x\) has a solution in \([0,1]\).
- **3.14:** Starting from \([1,2]\), perform three bisection steps for \(x^3-x-1=0\) and state the final interval.

### E. Transfer and review

- **3.15:** Show that \(x^3+x-1=0\) has exactly one real root.
- **3.16:** Is \(f(x)=x^2\) for \(x\le2\) and \(f(x)=4x-4\) for \(x>2\) continuous at \(2\)? Justify.
- **3.17:** For \(f(x)=x^2\) on \([0,3]\), find \(c\) with \(f(c)=4\) as guaranteed by the IVT.
- **3.18:** A continuous function has \(f(0)=-2\) and \(f(1)=3\). Must it have a zero in \((0,1)\)? Can its location be determined from this information alone?
- **3.19:** Determine the domain and continuity intervals of \(\sqrt{x^2-1}\).

### F. Optional challenge

- **3.20:** Prove that \(f(x)=x^3+2x-1\) has exactly one real root.



---

# 4. The Derivative at a Point

**Starting point:** Limits from Chapter 2, continuity from Chapter 3, and difference quotients from Chapter 1.

**Destination:** Define the derivative as a limit of secant slopes, compute simple derivatives from the definition, and distinguish differentiability from continuity.

## Readiness check

- **4.R1:** Expand \((2+h)^2\).
- **4.R2:** Simplify \(\dfrac{(1+h)^2-1}{h}\) for \(h\ne0\).
- **4.R3:** Find the slope of the line through \((2,5)\) and \((6,13)\).

## 4.1 From average to instantaneous rate

For a function \(f\), the average rate on \([a,a+h]\) is

\[
\frac{f(a+h)-f(a)}{h}.
\]

If this quotient approaches a finite number as \(h\to0\), that number is the **derivative of \(f\) at \(a\)**, written \(f'(a)\):

\[
f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}.
\]

The derivative is the instantaneous rate of change. Geometrically, it is the slope of the tangent line at the point \((a,f(a))\). The tangent is the limiting position of secant lines through that point.

:::figure secant-to-tangent
As the second point approaches the first, the secant slopes approach the tangent slope. Here \(f(x)=x^2\) at \(x=1\) has derivative \(2\).
:::

An equivalent form uses \(x\to a\):

\[
f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}.
\]

Both forms describe the same quotient; the first emphasises a step \(h\), the second a variable point \(x\).

## 4.2 Computing from the definition

### Worked example: a quadratic

For \(f(x)=x^2\) at \(a=3\),

\[
\frac{f(3+h)-f(3)}{h}
=\frac{(9+6h+h^2)-9}{h}
=6+h.
\]

Therefore

\[
f'(3)=\lim_{h\to0}(6+h)=6.
\]

The tangent at \((3,9)\) has slope \(6\), so its equation is

\[
y-9=6(x-3),\qquad y=6x-9.
\]

### Worked example: a reciprocal

For \(f(x)=1/x\) at \(a=2\),

\[
\frac{f(2+h)-f(2)}{h}
=\frac{\frac1{2+h}-\frac12}{h}
=\frac{\frac{2-(2+h)}{2(2+h)}}{h}
=\frac{-h}{2h(2+h)}
=\frac{-1}{2(2+h)}.
\]

The cancellation of \(h\) is valid for \(h\ne0\). Letting \(h\to0\),

\[
f'(2)=\frac{-1}{2\cdot2}=-\frac14.
\]

The function is decreasing near \(2\), so a negative slope is reasonable. The tangent is \(y-\tfrac12=-\tfrac14(x-2)\).

### Worked example: a square root

For \(f(x)=\sqrt{x}\) at \(a=9\), multiply by the conjugate:

\[
\frac{\sqrt{9+h}-3}{h}
=\frac{9+h-9}{h(\sqrt{9+h}+3)}
=\frac{1}{\sqrt{9+h}+3}.
\]

As \(h\to0\), this tends to \(1/6\). Thus \(f'(9)=1/6\).

## 4.3 Notation and units

Common notations for the derivative are

\[
f'(x),\qquad \frac{df}{dx},\qquad \frac{dy}{dx},\qquad Df(x).
\]

The notation \(dy/dx\) suggests a ratio of changes, but it is a single limit, not a fraction of infinitesimals. Leibniz notation is especially convenient for the chain rule and for applications.

If \(s(t)\) is position in metres and \(t\) is time in seconds, then \(s'(t)\) has units of metres per second. If \(C(q)\) is cost in dollars and \(q\) is items, then \(C'(q)\) has units of dollars per item. The units of \(f'(a)\) are the units of \(f\) divided by the units of \(x\).

## 4.4 Differentiability implies continuity

If \(f'(a)\) exists, then \(f\) is continuous at \(a\). To see why, write for \(x\ne a\),

\[
f(x)-f(a)=\frac{f(x)-f(a)}{x-a}(x-a).
\]

Taking \(x\to a\), the quotient tends to \(f'(a)\) and \((x-a)\to0\). The product tends to \(f'(a)\cdot0=0\), so \(f(x)\to f(a)\). Thus continuity is necessary for differentiability.

The converse fails. The function \(f(x)=|x|\) is continuous at \(0\), but

\[
\frac{|0+h|-|0|}{h}=\frac{|h|}{h}
\]

equals \(1\) for \(h>0\) and \(-1\) for \(h<0\). The one-sided limits differ, so the derivative at \(0\) does not exist. The graph has a corner.

:::figure nondifferentiable
A corner has different one-sided slopes. A vertical tangent has slopes that grow without bound. Both functions are continuous at the marked point, but neither has a finite derivative there.
:::

A function can also fail to be differentiable at a vertical tangent, such as \(\sqrt[3]{x}\) at \(0\), or at a discontinuity. Continuity rules out jumps and holes but not corners or vertical tangents.

## 4.5 One-sided derivatives

The left derivative uses \(h\to0^-\), and the right derivative uses \(h\to0^+\). A two-sided derivative exists exactly when both one-sided derivatives exist and are equal. This is useful at piecewise joins and endpoints.

At an endpoint of a domain, only the inward one-sided derivative is available. For \(f(x)=\sqrt{x}\) at \(0\), the right-hand quotient is \(1/\sqrt{h}\), which grows without bound; the derivative at the endpoint is not finite.

## 4.6 Local linearity

Near \(a\), the tangent line is the best linear approximation to the graph:

\[
f(a+h)\approx f(a)+f'(a)h.
\]

The error is small compared with \(h\) when \(f'(a)\) exists. This is the beginning of linear approximation and Taylor theory. It is an approximation, not an equality, unless the function is itself linear.

### Guided practice

- **4.G1:** Use the definition to find \(f'(1)\) for \(f(x)=x^2\).
- **4.G2:** Use the definition to find \(f'(2)\) for \(f(x)=1/x\).

## Chapter summary

The derivative is the limit of a difference quotient. It measures instantaneous change and gives the tangent slope. Differentiability implies continuity, but continuity does not imply differentiability: corners and vertical tangents are counterexamples. Units are output units per input unit. One-sided derivatives handle endpoints and joins.

## Independent exercises

### A. Fluency

- **4.01:** Use the definition to differentiate \(f(x)=3x+2\).
- **4.02:** Find \(f'(4)\) for \(f(x)=x^2\).
- **4.03:** Find \(f'(-1)\) for \(f(x)=x^2\).
- **4.04:** Find \(f'(2)\) for \(f(x)=x^3\).
- **4.05:** Find \(f'(1)\) for \(f(x)=1/x\).
- **4.06:** Find \(f'(9)\) for \(f(x)=\sqrt{x}\).

### B. Understanding

- **4.07:** Explain why differentiability implies continuity, and give a continuous function that is not differentiable at a point.
- **4.08:** What does \(f'(a)\) mean geometrically, and what does its sign tell you?
- **4.09:** A cost function \(C(q)\) is in dollars and \(q\) in items. What are the units of \(C'(q)\), and what does \(C'(50)=12\) mean?

### C. Error analysis

- **4.10:** A learner claims \(f'(2)=f(2)\) because "the derivative at 2 is the value at 2." Correct the confusion.
- **4.11:** A learner says \(|x|\) has derivative \(0\) at \(0\) because the graph is symmetric. Explain why this is wrong.

### D. Applications

- **4.12:** A population is \(P(t)\) people at time \(t\) years. Interpret \(P'(3)=250\), including units.
- **4.13:** A factory's cost is \(C(x)\) dollars for \(x\) units. Interpret \(C'(100)=8\).
- **4.14:** An object has position \(s(t)=t^2\) metres at time \(t\) seconds. Find its velocity at \(t=3\).

### E. Transfer and review

- **4.15:** Use the definition to find \(f'(1)\) for \(f(x)=x^2+3x\).
- **4.16:** Let \(f(x)=x^2\) for \(x\le1\) and \(f(x)=2x-1\) for \(x>1\). Is \(f\) differentiable at \(1\)? Justify with one-sided derivatives.
- **4.17:** Is \(f(x)=|x-2|\) differentiable at \(x=2\)? Explain.
- **4.18:** Use the definition to show that \(f(x)=x^3\) is differentiable at \(0\), and find \(f'(0)\).
- **4.19:** Find the tangent line to \(y=x^2\) at \(x=2\).

### F. Optional challenge

- **4.20:** Use the definition to find the derivative of \(f(x)=\sqrt{x+1}\) at \(x=0\).



---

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



---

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



---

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



---

# 8. Trigonometric Derivatives and Inverse Trigonometric Functions

**Starting point:** Radian measure and the unit circle from Volume 3, plus the chain rule from Chapter 6.

**Destination:** Differentiate sine, cosine, tangent, and inverse trigonometric functions, with radians and domains handled correctly.

## Readiness check

- **8.R1:** Evaluate \(\sin0\) and \(\cos0\).
- **8.R2:** Convert \(60^\circ\) to radians.
- **8.R3:** State the identity \(\sin^2\theta+\cos^2\theta\).

## 8.1 Radians are required for calculus

An angle of \(\theta\) radians subtends an arc of length \(\theta\) on the unit circle. A full turn is \(2\pi\) radians, so \(180^\circ=\pi\) radians and \(1^\circ=\pi/180\) radians.

Radian measure makes arc length and angle numerically comparable. That is why the derivative formulas are clean only in radians. If \(x\) is measured in degrees, then

\[
\frac{d}{dx}\sin x=\frac{\pi}{180}\cos x,
\]

because a one-degree step is only \(\pi/180\) radians. Mixing degree and radian formulas is a genuine error, not a cosmetic one.

:::figure unit-circle
On the unit circle, the point at angle \(\theta\) has coordinates \((\cos\theta,\sin\theta)\). The vertical coordinate is the sine and the horizontal coordinate is the cosine. Arc length is \(\theta\) in radians.
:::

## 8.2 The derivatives of sine and cosine

In radians,

\[
\frac{d}{d\theta}\sin\theta=\cos\theta,
\qquad
\frac{d}{d\theta}\cos\theta=-\sin\theta.
\]

The first formula follows from the addition identity and two standard limits:

\[
\lim_{h\to0}\frac{\sin h}{h}=1,
\qquad
\lim_{h\to0}\frac{\cos h-1}{h}=0.
\]

Then

\[
\frac{\sin(\theta+h)-\sin\theta}{h}
=\sin\theta\frac{\cos h-1}{h}
+\cos\theta\frac{\sin h}{h}
\to\cos\theta.
\]

The second formula follows similarly, or by differentiating \(\cos\theta=\sin(\pi/2-\theta)\) with the chain rule.

:::figure sine-cosine-slopes
The slope of the sine curve at each point equals the cosine value there. Where sine is increasing, cosine is positive; where sine peaks, cosine is zero.
:::

## 8.3 Tangent, secant, and the other functions

Since \(\tan\theta=\sin\theta/\cos\theta\), the quotient rule gives

\[
\frac{d}{d\theta}\tan\theta
=\frac{\cos^2\theta+\sin^2\theta}{\cos^2\theta}
=\sec^2\theta,
\]

where \(\cos\theta\ne0\). In the same way,

\[
\frac{d}{d\theta}\sec\theta=\sec\theta\tan\theta,
\]

and

\[
\frac{d}{d\theta}\cot\theta=-\csc^2\theta,
\qquad
\frac{d}{d\theta}\csc\theta=-\csc\theta\cot\theta.
\]

These formulas inherit domain restrictions wherever the original function or its denominator vanishes.

## 8.4 The chain rule for trigonometric functions

For a differentiable inner function \(u(\theta)\),

\[
\frac{d}{d\theta}\sin u=\cos u\cdot u',
\qquad
\frac{d}{d\theta}\cos u=-\sin u\cdot u'.
\]

For example,

\[
\frac{d}{dx}\sin(3x)=3\cos(3x),
\]

and

\[
\frac{d}{dx}\cos(x^2)=-2x\sin(x^2).
\]

The outer derivative is evaluated at the inner expression; the inner derivative multiplies the result.

## 8.5 Inverse trigonometric functions

The arcsine function \(\arcsin x\) is defined on \([-1,1]\) with range \([-\pi/2,\pi/2]\). It is the inverse of sine on that restricted range. For \(-1<x<1\),

\[
\frac{d}{dx}\arcsin x=\frac{1}{\sqrt{1-x^2}}.
\]

The arctangent function \(\arctan x\) is defined for all real \(x\), with range \((-\pi/2,\pi/2)\), and

\[
\frac{d}{dx}\arctan x=\frac{1}{1+x^2}.
\]

These formulas can be derived by implicit differentiation: if \(y=\arcsin x\), then \(\sin y=x\). Differentiating gives \(\cos y\,y'=1\), so \(y'=1/\cos y=1/\sqrt{1-x^2}\) on the chosen range. Chapter 9 develops this method systematically.

At the endpoints \(x=\pm1\), the arcsine derivative formula has a zero denominator and the one-sided slopes are infinite. The derivative does not exist as a finite two-sided derivative there.

## 8.6 Small-angle approximations

For small \(\theta\) in radians,

\[
\sin\theta\approx\theta,
\qquad
\cos\theta\approx1-\frac{\theta^2}{2}.
\]

The first approximation follows from the tangent at \(0\): \(\sin0=0\) and \(\sin'0=1\). The error is not zero. For example, \(\sin(0.05)\approx0.05\), while the true value is about \(0.049979\). The error is roughly \(2.1\times10^{-5}\), consistent with the cubic term \(\theta^3/6\).

Such approximations are local. Replacing \(\sin\theta\) by \(\theta\) over a wide interval can produce large relative errors.

## 8.7 Periodic models

Trigonometric functions model oscillations, waves, and circular motion. If

\[
x(t)=A\sin(\omega t+\phi),
\]

then

\[
x'(t)=A\omega\cos(\omega t+\phi),
\qquad
x''(t)=-A\omega^2\sin(\omega t+\phi)=-\omega^2x.
\]

The acceleration is proportional to the displacement and opposite in sign: this is simple harmonic motion. The constants \(A,\omega,\phi\) have physical meanings (amplitude, angular frequency, phase), and their units must be consistent.

### Guided practice

- **8.G1:** Differentiate \(\sin(3x)\).
- **8.G2:** Differentiate \(\tan x\).

## Chapter summary

In radians, \((\sin\theta)'=\cos\theta\) and \((\cos\theta)'=-\sin\theta\). Tangent and secant follow from quotients. The chain rule supplies inner factors. Inverse sine and tangent have derivatives \(1/\sqrt{1-x^2}\) and \(1/(1+x^2)\) on their domains. Degree measure introduces a factor \(\pi/180\). Small-angle approximations are local and carry nonzero error.

## Independent exercises

### A. Fluency

- **8.01:** Differentiate \(\sin x\).
- **8.02:** Differentiate \(\cos x\).
- **8.03:** Differentiate \(\sin(2x)\).
- **8.04:** Differentiate \(\cos(x^2)\).
- **8.05:** Differentiate \(\tan(3x)\).
- **8.06:** Differentiate \(x\sin x\).

### B. Understanding

- **8.07:** Differentiate \(\sin x\cos x\) and simplify.
- **8.08:** Differentiate \(\sec x\).
- **8.09:** Differentiate \(\arctan x\).

### C. Error analysis

- **8.10:** A learner says \(\dfrac{d}{dx}\sin x=\cos x\) even when \(x\) is in degrees. Correct the statement and explain the factor.
- **8.11:** A learner differentiates \(\sin^2x\) as \(\cos^2x\). Correct it.

### D. Applications

- **8.12:** A particle oscillates as \(x(t)=3\sin(2t)\). Find its velocity at \(t=0\).
- **8.13:** A pendulum has angle \(\theta(t)=0.1\sin(\sqrt{g/L}\,t)\). Find the amplitude of its angular velocity.
- **8.14:** A Ferris wheel height is \(h(t)=10+8\sin(\pi t/10)\) metres. Find the rate of change of height at \(t=0\).

### E. Transfer and review

- **8.15:** Find the tangent line to \(y=\sin x\) at \(x=0\).
- **8.16:** Derive \(\dfrac{d}{dx}\tan x=\sec^2x\) from the quotient rule.
- **8.17:** Differentiate \(\arcsin(x/2)\) and state its domain.
- **8.18:** Differentiate \(\sin(\sqrt{x})\) for \(x>0\).
- **8.19:** Use \(\sin\theta\approx\theta\) to estimate \(\sin(0.05)\), and bound the error using \(|\theta|^3/6\).

### F. Optional challenge

- **8.20:** Derive \(\dfrac{d}{d\theta}\sin\theta=\cos\theta\) from the addition formula and the standard limits.



---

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



---

# 10. Derivative Geometry, Extrema, and the Mean Value Theorem

**Starting point:** Differentiation rules and tangent lines from Chapters 5–9.

**Destination:** Read increasing/decreasing behaviour and concavity from derivatives, locate local extrema, and use the Mean Value Theorem with its hypotheses.

## Readiness check

- **10.R1:** Solve \(3x^2-3=0\).
- **10.R2:** Evaluate \(f(x)=x^3-3x\) at \(x=1\).
- **10.R3:** Find the average rate of \(x^2\) on \([0,2]\).

## 10.1 Critical points

A **critical point** of \(f\) is an interior point \(c\) where \(f'(c)=0\) or \(f'(c)\) does not exist. These are the only interior candidates for a local extremum of a differentiable function.

**Fermat's theorem (used).** If \(f\) has a local maximum or minimum at an interior point \(c\) and \(f'(c)\) exists, then \(f'(c)=0\).

The converse is false. \(f(x)=x^3\) has \(f'(0)=0\), but \(0\) is neither a local maximum nor a local minimum: the function is increasing through it. A zero derivative is a candidate, not a conclusion.

Endpoints also need separate attention. A global extremum on a closed interval can occur at an endpoint even when the derivative there is nonzero or one-sided.

## 10.2 Signs of the derivative and monotonicity

On an interval where \(f'(x)>0\), the function is increasing. Where \(f'(x)<0\), it is decreasing. This follows from the Mean Value Theorem: for \(x_2>x_1\),

\[
f(x_2)-f(x_1)=f'(c)(x_2-x_1)
\]

for some \(c\in(x_1,x_2)\). If \(f'>0\), the right side is positive, so \(f(x_2)>f(x_1)\).

If \(f'\ge0\) and \(f'\) is zero only at isolated points, the function is still strictly increasing. For \(f(x)=x^3\), \(f'(0)=0\), but \(f'>0\) on both sides, and the function is strictly increasing everywhere.

:::figure extrema-signs
Sign changes of the derivative identify local extrema. A change from positive to negative gives a local maximum; negative to positive gives a local minimum.
:::

## 10.3 The first derivative test

Suppose \(c\) is a critical point and \(f\) is continuous there.

- If \(f'\) changes from positive to negative at \(c\), then \(f(c)\) is a local maximum.
- If \(f'\) changes from negative to positive, then \(f(c)\) is a local minimum.
- If \(f'\) does not change sign, there is no local extremum at \(c\).

### Worked example: a cubic

For \(f(x)=x^3-3x\),

\[
f'(x)=3x^2-3=3(x-1)(x+1).
\]

Critical points are \(x=-1\) and \(x=1\). For \(x<-1\), \(f'>0\); for \(-1<x<1\), \(f'<0\); for \(x>1\), \(f'>0\). Thus \(f(-1)=2\) is a local maximum and \(f(1)=-2\) is a local minimum.

The function is increasing on \((-\infty,-1)\) and \((1,\infty)\), and decreasing on \((-1,1)\). These intervals are open because the derivative is zero at the endpoints; including or excluding the critical points does not change the monotonicity on the surrounding intervals.

## 10.4 Concavity and the second derivative

The second derivative measures how the slope changes.

- If \(f''>0\) on an interval, \(f'\) is increasing and the graph is **concave up**.
- If \(f''<0\), \(f'\) is decreasing and the graph is **concave down**.

An **inflection point** is a point where concavity changes. A zero second derivative is a candidate, not automatically an inflection point. For \(f(x)=x^4\), \(f''(0)=0\), but \(f''>0\) on both sides; concavity does not change.

:::figure concavity
Concave up curves bend upward, and their tangent lines lie below the graph locally. Concave down curves bend downward, with tangents above the graph locally.
:::

## 10.5 The second derivative test

At a critical point \(c\) with \(f'(c)=0\):

- if \(f''(c)>0\), then \(f\) has a local minimum at \(c\);
- if \(f''(c)<0\), then \(f\) has a local maximum at \(c\);
- if \(f''(c)=0\), the test is inconclusive.

For \(f(x)=x^3-3x\), \(f''(x)=6x\). At \(-1\), \(f''(-1)=-6<0\), confirming a local maximum. At \(1\), \(f''(1)=6>0\), confirming a local minimum.

## 10.6 The Mean Value Theorem

**Mean Value Theorem (MVT).** If \(f\) is continuous on \([a,b]\) and differentiable on \((a,b)\), then there is at least one \(c\in(a,b)\) such that

\[
f'(c)=\frac{f(b)-f(a)}{b-a}.
\]

Geometrically, some tangent is parallel to the secant joining the endpoints. The theorem guarantees existence; it does not identify \(c\), and there may be more than one such point.

**Rolle's theorem** is the special case \(f(a)=f(b)\): then some interior point has \(f'(c)=0\). The MVT is proved from Rolle's theorem by subtracting the secant line. We use both without reproducing the full real-analysis proof.

:::figure mvt-secant
The average slope over \([a,b]\) is attained by at least one tangent slope inside the interval, provided the function is continuous on the closed interval and differentiable inside.
:::

### Worked example: finding a mean point

For \(f(x)=x^3\) on \([0,2]\), the average slope is

\[
\frac{8-0}{2-0}=4.
\]

We need \(3c^2=4\), so \(c=2/\sqrt3\approx1.155\), which lies in \((0,2)\). The other algebraic solution \(-2/\sqrt3\) is outside the interval and is discarded.

## 10.7 Consequences of the MVT

If \(f'(x)=0\) for every \(x\) in an interval, then \(f\) is constant there. For any \(a<b\), the MVT gives \(f(b)-f(a)=f'(c)(b-a)=0\), so \(f(b)=f(a)\).

If two functions have the same derivative on an interval, they differ by a constant. This fact is essential for antiderivatives and integration.

The MVT also gives error estimates. If \(|f'|\le M\), then

\[
|f(b)-f(a)|\le M|b-a|.
\]

For example, \(|\sin a-\sin b|\le|a-b|\), since \(|\cos c|\le1\). This is a global bound derived from a local derivative bound.

## 10.8 Local versus global extrema

A local extremum compares \(f(c)\) only with nearby values. A global extremum compares it with every value on the specified domain. A function can have many local maxima and minima but only one global maximum value (possibly attained at several inputs).

On a closed interval, the global extrema occur among critical points and endpoints. Chapter 11 turns this into the closed-interval method. The distinction between local and global is not pedantic: an optimization problem asks for the best overall value under its constraints, not merely a nearby peak.

### Guided practice

- **10.G1:** Find and classify the critical point of \(f(x)=x^2-4x\).
- **10.G2:** Verify the MVT for \(f(x)=x^2\) on \([0,2]\) by finding \(c\).

## Chapter summary

Critical points are where \(f'=0\) or fails to exist. Derivative signs determine increasing and decreasing intervals; sign changes classify local extrema. The second derivative determines concavity, with zero values requiring further checking. The MVT connects average and instantaneous slopes under continuity and differentiability hypotheses. It implies that zero derivative on an interval means constant function.

## Independent exercises

### A. Fluency

- **10.01:** Find the critical points of \(f(x)=x^3-3x\).
- **10.02:** Find where \(f(x)=x^2-4x\) is increasing.
- **10.03:** Find where \(f(x)=x^3\) is decreasing.
- **10.04:** Classify the critical points of \(f(x)=x^3-3x\).
- **10.05:** Determine the concavity of \(f(x)=x^2\) on \(\mathbb R\).
- **10.06:** Find the inflection point of \(f(x)=x^3\).

### B. Understanding

- **10.07:** What does the second derivative test say about \(f(x)=x^4\) at \(x=0\)?
- **10.08:** Verify the MVT for \(f(x)=x^3\) on \([0,2]\) by finding \(c\).
- **10.09:** Verify Rolle's theorem for \(f(x)=x^2-1\) on \([-1,1]\).

### C. Error analysis

- **10.10:** A learner says any point with \(f'(c)=0\) is a global maximum. Give a counterexample and explain.
- **10.11:** A learner says a function is increasing exactly where \(f'>0\). Explain the subtlety using \(f(x)=x^3\).

### D. Applications

- **10.12:** A profit function is \(P(x)=-x^2+10x\). Find the production level that maximizes profit.
- **10.13:** An object has position \(s(t)=t^3-3t^2\). Find its acceleration at \(t=2\).
- **10.14:** A car's average speed over a \(2\)-hour trip is \(60\) km/h. If its position is differentiable, what does the MVT guarantee about its instantaneous speed?

### E. Transfer and review

- **10.15:** Find the global maximum and minimum of \(f(x)=x^3-3x\) on \([-2,2]\).
- **10.16:** Show that \(x^3+3x+1=0\) has exactly one real root.
- **10.17:** Prove that if \(f'(x)=0\) for every \(x\) in an interval, then \(f\) is constant there.
- **10.18:** Suppose \(f'(x)>0\) on \((0,1)\), \(f'(1)=0\), and \(f'(x)<0\) on \((1,2)\). What happens at \(x=1\)?
- **10.19:** Find \(a,b\) so that \(f(x)=x^3+ax^2+bx\) has a local maximum at \(x=-1\) and a local minimum at \(x=3\).

### F. Optional challenge

- **10.20:** Use the MVT to prove \(|\sin a-\sin b|\le|a-b|\) for all real \(a,b\).



---

# 11. Optimization and Related Rates

**Starting point:** Derivative tests and the Mean Value Theorem from Chapter 10.

**Destination:** Solve constrained optimization problems, distinguish local from global extrema, and relate rates that change together in time.

## Readiness check

- **11.R1:** Find the vertex of \(y=-x^2+4x\).
- **11.R2:** Factor \(3x^2-12x\).
- **11.R3:** In a right triangle with legs \(3\) and \(4\), find the hypotenuse.

## 11.1 The optimization workflow

For a quantity \(Q(x)\) on an interval:

1. State the variable and its allowed interval.
2. Write the quantity to optimize as a function of one variable, using the constraint to eliminate others.
3. Find critical points where \(Q'=0\) or fails to exist.
4. Evaluate \(Q\) at critical points and endpoints.
5. Compare values and interpret the answer in context.

Step 5 is not decoration. A mathematical maximum may be physically impossible, or may occur at a boundary that the model does not actually allow.

The **closed-interval method** is justified by the Extreme Value Theorem: a continuous function on a closed bounded interval attains its global maximum and minimum, and those extrema occur at critical points or endpoints.

## 11.2 Local versus global

A local maximum is only the highest point in some neighbourhood. A global maximum is the highest value on the entire specified domain. A function may have several local maxima and a global maximum at an endpoint.

On an open interval, a continuous function need not attain a maximum. For example, \(f(x)=x\) on \((0,1)\) has no maximum. If a practical model uses an open interval, the "best" value may be a limiting value that is never reached.

### Worked example: a quadratic profit

A profit function is \(P(x)=-x^2+10x\) for \(x\ge0\). Then \(P'(x)=-2x+10=0\) gives \(x=5\). Since \(P''=-2<0\), this is a local maximum. It is also global on \([0,\infty)\), because \(P(x)\to-\infty\) as \(x\to\infty\) and \(P(0)=0<P(5)=25\). The maximum profit is \(25\).

### Worked example: a box from a square sheet

A \(12\times12\) square sheet has squares of side \(x\) cut from each corner, and the flaps are folded up. The base is \(12-2x\) by \(12-2x\), so

\[
V(x)=x(12-2x)^2,\qquad 0<x<6.
\]

Expanding, \(V=144x-48x^2+4x^3\), so

\[
V'(x)=144-96x+12x^2=12(x-2)(x-6).
\]

The only critical point in \((0,6)\) is \(x=2\). Since \(V(0)=V(6)=0\) and \(V(2)=128>0\), this is the global maximum on the closed interval \([0,6]\). The physical domain excludes the endpoints because a zero cut or a zero base gives no box, but the maximum is interior.

:::figure optimization-box
The volume rises from zero, reaches a maximum at \(x=2\), and returns to zero at \(x=6\). Checking endpoints and the critical point establishes the global maximum.
:::

## 11.3 Constraints and elimination

Most optimization problems begin with two variables and one constraint. For a rectangle with perimeter \(20\), let the sides be \(x\) and \(y\). The constraint is \(2x+2y=20\), so \(y=10-x\). The area is

\[
A(x)=x(10-x),\qquad 0<x<10.
\]

Then \(A'=10-2x=0\) gives \(x=5\), and \(y=5\). The maximum area is \(25\). The arithmetic mean–geometric mean inequality confirms that the square maximizes area among rectangles with fixed perimeter.

Eliminating a variable is not always the best method. Sometimes implicit differentiation or a ratio is cleaner. The constraint must be used honestly: substituting an expression that is only valid on part of the domain can lose solutions.

## 11.4 Related rates

When several quantities change with time, their rates are linked by an equation. The workflow is:

1. Draw and label the situation.
2. Write an equation relating the quantities.
3. Differentiate both sides with respect to time.
4. Substitute the instantaneous values and solve for the unknown rate.
5. Attach units and check the sign.

### Worked example: a sliding ladder

A \(10\)-metre ladder leans against a wall. Let \(x\) be the distance from the wall to the foot and \(y\) the height on the wall. Then

\[
x^2+y^2=100.
\]

Differentiating with respect to \(t\),

\[
2x\frac{dx}{dt}+2y\frac{dy}{dt}=0,
\]

so

\[
\frac{dy}{dt}=-\frac{x}{y}\frac{dx}{dt}.
\]

If \(x=6\), then \(y=8\). If the foot moves away at \(dx/dt=2\) m/s, then

\[
\frac{dy}{dt}=-\frac{6}{8}(2)=-\frac32\text{ m/s}.
\]

The negative sign means the top is sliding down, as expected.

:::figure related-rates-ladder
The ladder length is fixed, but the coordinates and their rates are not. Differentiating the constraint links the horizontal and vertical rates.
:::

## 11.5 Units and sign checks

In a related-rates problem, every derivative has units. If \(V\) is volume in cubic metres and \(t\) is minutes, \(dV/dt\) is cubic metres per minute. A rate of change of a length has length per time.

A sign is part of the answer. "The height is changing at \(1.5\) m/s" is ambiguous; "decreasing at \(1.5\) m/s" or \(dy/dt=-1.5\) is precise.

Check that the computed rate is plausible. If a ladder's foot moves away slowly, the top should fall slowly at first and faster as the ladder becomes nearly horizontal. The formula reflects this: as \(y\to0\), \(|dy/dt|\) grows.

## 11.6 When the model breaks

Related-rates formulas assume differentiability and fixed relationships. A ladder model breaks when the top loses contact with the wall, when the foot passes a physical obstacle, or when the ladder bends. An optimization model may have a maximum outside the range where its cost or demand assumptions hold.

The mathematics answers the question you wrote down. Interpreting whether that question matches reality is a separate responsibility.

### Guided practice

- **11.G1:** Maximize \(x(10-x)\) on \([0,10]\).
- **11.G2:** For a \(5\)-metre ladder with \(x=3\) and \(dx/dt=1\), find \(dy/dt\).

## Chapter summary

Optimization requires a stated domain, a single-variable objective, critical points, and endpoint checks. Local extrema need not be global, and open intervals may lack extrema. Related rates differentiate a constraint with respect to time, then substitute instantaneous values. Units and signs are part of the solution.

## Independent exercises

### A. Fluency

- **11.01:** Find the minimum of \(f(x)=x^2-6x+5\).
- **11.02:** Find the maximum of \(f(x)=-x^2+8x\).
- **11.03:** Find the global extrema of \(f(x)=x^3-3x\) on \([-2,2]\).
- **11.04:** A rectangle has perimeter \(20\). Maximize its area.
- **11.05:** Two nonnegative numbers sum to \(10\). Maximize their product.
- **11.06:** A \(12\times12\) square sheet makes an open box by cutting squares of side \(x\). Find the \(x\) that maximizes volume.

### B. Understanding

- **11.07:** A farmer has \(100\) m of fence along a river and needs no fence on the river side. Maximize the rectangular area.
- **11.08:** A closed cylinder has fixed volume. Show that surface area is minimized when its height equals its diameter.
- **11.09:** A circle's radius grows at \(2\) cm/s. Find the rate of change of area when \(r=3\) cm.

### C. Error analysis

- **11.10:** A learner finds extrema by solving \(f'=0\) only, ignoring endpoints. Use \(f(x)=x\) on \([0,1]\) to explain the problem.
- **11.11:** A learner finds a local maximum and calls it the global maximum. Use \(f(x)=x^4-2x^2\) on \([-2,2]\) to show why this can fail.

### D. Applications

- **11.12:** Water fills a cone of radius \(2\) m and height \(4\) m at \(2\) m³/min. Find the rate at which the depth rises when the depth is \(2\) m.
- **11.13:** A \(10\)-m ladder slides with its foot \(6\) m from the wall and moving away at \(2\) m/s. Find the rate of change of the top's height.
- **11.14:** A \(2\)-m person walks away from a \(4\)-m lamp at \(1.5\) m/s. Find the rate at which the shadow length grows.

### E. Transfer and review

- **11.15:** Minimize the average cost \(A(x)=x+100/x\) for \(x>0\).
- **11.16:** Find the point on \(y=x+2\) closest to the origin.
- **11.17:** A demand relation is \(q=100-2p\). Maximize revenue \(R=pq\).
- **11.18:** An open box with a square base has volume \(32\). Minimize its surface area.
- **11.19:** A square's side grows at \(0.5\) cm/s. Find the rate of change of area when the side is \(4\) cm.

### F. Optional challenge

- **11.20:** Prove that among all rectangles with a fixed perimeter, the square has the largest area.



---

# 12. Accumulation and Riemann Sums

**Starting point:** Functions, areas, and sigma notation from Volumes 2–3.

**Destination:** Approximate accumulated change by finite sums, distinguish signed area from geometric area, and understand the definite integral as a limit of Riemann sums.

## Readiness check

- **12.R1:** Compute \(1+2+3+4\).
- **12.R2:** Compute \(1^2+2^2+3^2\).
- **12.R3:** For \([0,2]\) divided into \(4\) equal parts, find \(\Delta x\).

## 12.1 Accumulation adds small contributions

If a car travels at a constant speed of \(60\) km/h for \(2\) hours, the distance is \(120\) km: rate times time. If the speed varies, we can imagine dividing time into short intervals, approximating the speed on each interval, multiplying by the interval length, and adding.

This is **accumulation**. The same idea gives total water from a varying flow, total cost from a marginal cost, and area under a curve. The mathematical object is the definite integral.

A graph of \(f(x)\) above the \(x\)-axis has geometric area between the graph and the axis. Below the axis, the "area" in the integral is counted as negative. The integral computes **signed area**, not always ordinary geometric area.

## 12.2 Sigma notation

The sum \(a_1+a_2+\cdots+a_n\) is written

\[
\sum_{i=1}^n a_i.
\]

The index \(i\) is a dummy variable; \(\sum_{i=1}^n i^2\) and \(\sum_{k=1}^n k^2\) mean the same thing. Useful formulas include

\[
\sum_{i=1}^n 1=n,\qquad
\sum_{i=1}^n i=\frac{n(n+1)}2,\qquad
\sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6.
\]

These are algebraic identities, valid for every positive integer \(n\). They let us evaluate Riemann sums exactly before taking a limit.

## 12.3 Partitions and Riemann sums

Divide \([a,b]\) into \(n\) subintervals of equal width

\[
\Delta x=\frac{b-a}{n}.
\]

The grid points are \(x_i=a+i\Delta x\). On each subinterval \([x_{i-1},x_i]\), choose a sample point \(x_i^*\). The **Riemann sum** is

\[
\sum_{i=1}^n f(x_i^*)\Delta x.
\]

Common choices are:

- **left endpoints:** \(x_i^*=x_{i-1}\);
- **right endpoints:** \(x_i^*=x_i\);
- **midpoints:** \(x_i^*=(x_{i-1}+x_i)/2\).

Each choice gives a different approximation in general. For an increasing function, left sums underestimate and right sums overestimate the signed area. For a decreasing function, the inequalities reverse.

:::figure riemann-rectangles
Rectangles approximate the region under a curve. Refining the partition uses narrower rectangles and usually improves the approximation, but a finite sum is still an approximation.
:::

### Worked example: a right sum

For \(f(x)=x^2\) on \([0,1]\) with \(n=4\), \(\Delta x=1/4\) and the right endpoints are \(1/4,1/2,3/4,1\). The right sum is

\[
\frac14\left(\frac1{16}+\frac14+\frac9{16}+1\right)
=\frac14\cdot\frac{30}{16}
=\frac{15}{32}=0.46875.
\]

The exact integral will be \(1/3\approx0.3333\), so this right sum is an overestimate, as expected for an increasing function.

## 12.4 The definite integral as a limit

If the Riemann sums approach a number \(I\) as the partition is refined, independently of the sample choices, then \(f\) is **integrable** on \([a,b]\), and

\[
\int_a^b f(x)\,dx=I.
\]

The notation \(\int\) is an elongated S for sum; \(dx\) indicates the variable of integration and the limiting width. The definite integral is a number, not a function.

**Integrability theorem (used).** If \(f\) is continuous on \([a,b]\), then \(f\) is integrable there. More general conditions exist, but continuity is enough for this book's elementary functions.

The definition requires a limit over refinements, not just one large \(n\). Computing a few sums for increasing \(n\) is evidence, not a proof of the limit. For polynomials, sigma formulas can prove the limit exactly.

### Worked example: a limit of right sums

For \(f(x)=x\) on \([0,1]\), the right sum with \(n\) equal parts is

\[
\sum_{i=1}^n \frac{i}{n}\cdot\frac1n
=\frac1{n^2}\sum_{i=1}^n i
=\frac1{n^2}\cdot\frac{n(n+1)}2
=\frac{n+1}{2n}.
\]

As \(n\to\infty\), this tends to \(1/2\). Therefore

\[
\int_0^1 x\,dx=\frac12.
\]

The cancellation is exact for every \(n\); the limit is then a limit of a simple rational expression.

## 12.5 Properties and units

For integrable functions and constants \(c\),

\[
\int_a^b c f=c\int_a^b f,\qquad
\int_a^b(f+g)=\int_a^b f+\int_a^b g,
\]

and

\[
\int_a^b f=\int_a^c f+\int_c^b f.
\]

Also,

\[
\int_a^a f=0,\qquad
\int_a^b f=-\int_b^a f.
\]

If \(f\ge0\), the integral is nonnegative. If \(f\le g\), then \(\int f\le\int g\). These properties follow from the corresponding facts about finite sums and limits.

Units multiply: if \(f(t)\) is a rate in litres per minute and \(t\) is in minutes, the integral is in litres. If \(f(x)\) is a height in metres and \(x\) is a length in metres, the integral has units of square metres.

## 12.6 Signed area versus geometric area

For \(f(x)=x\) on \([-1,1]\), the region below the axis on \([-1,0]\) has geometric area \(1/2\), and the region above on \([0,1]\) has area \(1/2\). The signed integral is

\[
\int_{-1}^1 x\,dx=0.
\]

The geometric area between the graph and the axis is \(1\), obtained by integrating \(|x|\) or by adding the two positive areas. A zero integral does not mean "no region"; it means the positive and negative contributions cancel.

For a rate, a negative contribution can mean motion in the opposite direction or outflow rather than inflow. The sign carries meaning and should not be discarded without interpreting the model.

## 12.7 Tables and numerical estimates

In applications, a function may be known only at sampled times. A table can supply a Riemann sum. For example, if velocity is measured every second, a left or right sum estimates distance. The estimate's accuracy depends on how rapidly the velocity changes and on the sampling interval.

A table cannot establish the exact integral. It gives a finite approximation with an unknown error unless additional information (such as a derivative bound) is available. Chapter 15 quantifies some of these errors.

### Guided practice

- **12.G1:** Compute the right Riemann sum for \(f(x)=x\) on \([0,2]\) with \(n=2\).
- **12.G2:** Compute the right Riemann sum for \(f(x)=x^2\) on \([0,1]\) with \(n=2\).

## Chapter summary

A Riemann sum approximates accumulated change by adding \(f(x_i^*)\Delta x\). The definite integral is the limit over refined partitions. Continuous functions are integrable. Integrals are linear, additive over intervals, and signed. Units are the product of output and input units. Finite sums and tables are approximations, not proofs of exact values.

## Independent exercises

### A. Fluency

- **12.01:** Compute \(\sum_{i=1}^5 i\).
- **12.02:** Compute \(\sum_{i=1}^4(2i+1)\).
- **12.03:** Compute the right Riemann sum for \(f(x)=x\) on \([0,1]\) with \(n=4\).
- **12.04:** Compute the left Riemann sum for \(f(x)=x\) on \([0,1]\) with \(n=4\).
- **12.05:** Compute the right Riemann sum for \(f(x)=x^2\) on \([0,2]\) with \(n=2\).
- **12.06:** Compute the midpoint Riemann sum for \(f(x)=x\) on \([0,2]\) with \(n=2\).

### B. Understanding

- **12.07:** Compute the signed area \(\int_{-1}^1 x\,dx\).
- **12.08:** Compute the geometric area between \(y=x\) and the \(x\)-axis on \([-1,1]\).
- **12.09:** A rate \(v(t)\) is in m/s and \(t\) in seconds. What are the units of \(\int_a^b v(t)\,dt\)?

### C. Error analysis

- **12.10:** A learner says a Riemann sum with \(n=1000\) equals the integral. Explain why this is not exact in general.
- **12.11:** A learner computes a negative integral and says the area is negative, so "there is no area." Correct the interpretation.

### D. Applications

- **12.12:** A velocity is \(v(t)=2t\) m/s. Find the displacement on \([0,3]\), and compare it with the right sum using \(n=3\).
- **12.13:** A velocity is \(v(t)=t-1\) m/s. Find the displacement and the total distance travelled on \([0,2]\).
- **12.14:** Water flows at \(r(t)=3+t\) L/min. Estimate the total volume on \([0,4]\) with a right sum using \(n=4\), and compare with the exact value.

### E. Transfer and review

- **12.15:** For an increasing function, does a left sum overestimate or underestimate the integral? Explain.
- **12.16:** Show that the right sum for \(f(x)=x\) on \([0,1]\) with \(n\) parts equals \((n+1)/(2n)\), and find its limit.
- **12.17:** Use \(\sum i^2=n(n+1)(2n+1)/6\) to find the limit of the right sum for \(x^2\) on \([0,1]\).
- **12.18:** A velocity table gives \(v(0)=0\), \(v(1)=2\), \(v(2)=5\), \(v(3)=9\), \(v(4)=14\). Estimate distance on \([0,4]\) with the midpoint rule using \(n=2\).
- **12.19:** Why does checking many finite Riemann sums not prove that a function is integrable?

### F. Optional challenge

- **12.20:** Show that the right Riemann sum for a constant \(f(x)=c\) on \([a,b]\) equals \(c(b-a)\) for every \(n\).



---

# 13. The Fundamental Theorem of Calculus

**Starting point:** Riemann sums from Chapter 12 and derivative rules from Chapters 5–9.

**Destination:** Evaluate definite integrals using antiderivatives, differentiate accumulation functions, and interpret the theorem as a link between change and total change.

## Readiness check

- **13.R1:** Find a function whose derivative is \(x^2\).
- **13.R2:** Differentiate \(x^3/3\).
- **13.R3:** Evaluate \(2^3/3\).

## 13.1 Antiderivatives

A function \(F\) is an **antiderivative** of \(f\) on an interval if

\[
F'(x)=f(x)
\]

for every \(x\) in the interval. Antiderivatives are not unique: if \(F\) is one, then \(F+C\) is another for any constant \(C\). Conversely, two antiderivatives on an interval differ by a constant, because their difference has derivative zero.

For example, \(x^3/3\), \(x^3/3+5\), and \(x^3/3-2\) are all antiderivatives of \(x^2\). We write the indefinite integral

\[
\int x^2\,dx=\frac{x^3}{3}+C.
\]

The \(+C\) records the family of antiderivatives. Omitting it in an indefinite integral loses information; in a definite integral, the constant cancels.

## 13.2 The Fundamental Theorem, evaluation part

**Fundamental Theorem of Calculus (FTC), part 2.** If \(f\) is continuous on \([a,b]\) and \(F\) is any antiderivative of \(f\) on \([a,b]\), then

\[
\int_a^b f(x)\,dx=F(b)-F(a).
\]

The notation \(\left.F(x)\right|_a^b\) means \(F(b)-F(a)\).

This theorem is remarkable: a limit of sums over an interval is computed from values of an antiderivative at the endpoints. The proof combines the mean value theorem with the accumulation function, and we outline it below rather than reproducing a full real-analysis argument.

### Worked example: a polynomial

\[
\int_0^2 x^2\,dx
=\left[\frac{x^3}{3}\right]_0^2
=\frac83-0=\frac83.
\]

Check with a Riemann sum: on \([0,2]\), \(\Delta x=2/n\) and the right endpoints are \(2i/n\). The right sum is

\[
\sum_{i=1}^n\left(\frac{2i}{n}\right)^2\frac2n
=\frac{8}{n^3}\sum_{i=1}^n i^2
=\frac{8(n+1)(2n+1)}{6n^2}
\to\frac{16}{6}=\frac83.
\]

The sigma computation and the antiderivative agree. A mistaken factor of \(2\) in the width or endpoint would show up as a different limit.

## 13.3 The Fundamental Theorem, accumulation part

Define the accumulation function

\[
A(x)=\int_a^x f(t)\,dt.
\]

If \(f\) is continuous, then

\[
A'(x)=f(x).
\]

The rate at which accumulated area grows is the current height of the function. Increasing the upper limit by a small amount \(h\) adds approximately a rectangle of height \(f(x)\) and width \(h\). Dividing by \(h\) and taking the limit gives \(f(x)\).

:::figure accumulation-area
The accumulation function \(A(x)\) measures signed area from \(a\) to \(x\). Its derivative is the height \(f(x)\) of the curve at the moving endpoint.
:::

### Worked example: differentiating an accumulation function

\[
\frac{d}{dx}\int_0^x \sqrt{1+t^2}\,dt=\sqrt{1+x^2}.
\]

If the upper limit is a function \(u(x)\), the chain rule gives

\[
\frac{d}{dx}\int_a^{u(x)}f(t)\,dt=f(u(x))u'(x).
\]

For example,

\[
\frac{d}{dx}\int_0^{x^2}\sin t\,dt=\sin(x^2)\cdot2x.
\]

If the variable is in the lower limit, reverse the limits:

\[
\frac{d}{dx}\int_x^1 f(t)\,dt=-f(x).
\]

## 13.4 Net change

The FTC says that the integral of a rate of change is the net change:

\[
\int_a^b F'(t)\,dt=F(b)-F(a).
\]

If \(F\) is position and \(F'\) is velocity, the integral of velocity is displacement, not necessarily total distance. If velocity changes sign, displacement counts forward and backward motion with opposite signs. Total distance integrates \(|v(t)|\).

For a flow rate \(r(t)\), the integral is the net volume added. If \(r\) can be negative, the model must specify whether negative flow means outflow or reverse motion.

:::figure ftc-net-change
Positive and negative contributions are counted with signs in the integral. The total signed accumulation equals the net change in an antiderivative.
:::

## 13.5 Average value

The average value of a continuous function on \([a,b]\) is

\[
\frac{1}{b-a}\int_a^b f(x)\,dx.
\]

For \(f(x)=x^2\) on \([0,3]\),

\[
\frac13\int_0^3 x^2\,dx
=\frac13\cdot\frac{27}{3}=3.
\]

The average value is a height: a constant function at that height would have the same integral over the interval. It is not necessarily a value actually attained, although the Mean Value Theorem for integrals guarantees attainment for continuous functions.

## 13.6 Conditions and pitfalls

The evaluation theorem requires continuity on the closed interval and an antiderivative valid there. Applying it across a singularity can produce nonsense. For example,

\[
\int_0^1\frac1x\,dx
\]

is not an ordinary integral: \(1/x\) is unbounded near \(0\). Writing \(\ln1-\ln0\) is invalid because \(\ln0\) is not defined. This is an improper integral, treated in Chapter 15.

The variable of integration is a dummy variable:

\[
\int_a^b f(x)\,dx=\int_a^b f(t)\,dt.
\]

Changing the letter does not change the number. Do not confuse the dummy variable with the upper limit \(x\) in an accumulation function.

## 13.7 Why the theorem matters

Before the FTC, computing an integral required summing and taking a limit. The theorem replaces that with antidifferentiation, provided we can find an antiderivative. Differentiation and integration become inverse processes in a precise sense:

\[
\frac{d}{dx}\int_a^x f(t)\,dt=f(x),
\qquad
\int_a^b F'(x)\,dx=F(b)-F(a).
\]

The first says: accumulate, then differentiate, and recover the integrand. The second says: differentiate, then integrate, and recover the net change. Constants and lower limits account for the differences.

### Guided practice

- **13.G1:** Evaluate \(\int_1^3 2x\,dx\).
- **13.G2:** Differentiate \(\int_0^x(t^2+1)\,dt\).

## Chapter summary

An antiderivative reverses differentiation, up to a constant. The FTC evaluates definite integrals as endpoint differences of an antiderivative, and differentiates accumulation functions to recover the integrand. Integrals of rates give net change; total distance or total outflow may require absolute values or separate handling. The theorem requires continuity and valid antiderivatives on the interval.

## Independent exercises

### A. Fluency

- **13.01:** Evaluate \(\int_0^1 x\,dx\).
- **13.02:** Evaluate \(\int_0^2 x^2\,dx\).
- **13.03:** Evaluate \(\int_1^2 \frac1x\,dx\).
- **13.04:** Evaluate \(\int_0^\pi \sin x\,dx\).
- **13.05:** Evaluate \(\int_0^1 e^x\,dx\).
- **13.06:** Evaluate \(\int_1^4 \sqrt{x}\,dx\).

### B. Understanding

- **13.07:** Evaluate \(\int_0^2(3x^2-2x)\,dx\).
- **13.08:** Differentiate \(\int_1^x \frac1t\,dt\).
- **13.09:** Differentiate \(\int_0^{x^2}\sin t\,dt\).

### C. Error analysis

- **13.10:** A learner writes \(\int fg=\int f\int g\). Disprove this with \(f(x)=g(x)=x\) on \([0,1]\).
- **13.11:** A learner evaluates \(\int_0^1 1/x\,dx=\ln1-\ln0\). Explain why the FTC does not apply.

### D. Applications

- **13.12:** A velocity is \(v(t)=3t^2\) m/s. Find the displacement on \([0,2]\).
- **13.13:** Find the average value of \(x^2\) on \([0,3]\).
- **13.14:** Find the signed integral and the geometric area for \(f(x)=x^3\) on \([-1,1]\).

### E. Transfer and review

- **13.15:** A flow rate is \(r(t)=2+t\) L/min. Find the total volume on \([0,3]\).
- **13.16:** Differentiate \(\int_x^1\sqrt{1+t^2}\,dt\).
- **13.17:** Evaluate \(\int_{-2}^2(x^3+1)\,dx\).
- **13.18:** A marginal cost is \(C'(x)=2x+3\) dollars per unit and fixed cost is \(100\). Find \(C(4)\).
- **13.19:** Explain why the FTC fails for the sign function on \([-1,1]\), whose derivative is zero except at \(0\).

### F. Optional challenge

- **13.20:** Outline a proof that \(\dfrac{d}{dx}\int_a^x f(t)\,dt=f(x)\) for continuous \(f\).



---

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



---

# 15. Numerical Integration, Error, and Improper Integrals

**Starting point:** Riemann sums and the Fundamental Theorem from Chapters 12–14.

**Destination:** Approximate integrals with controlled error claims, recognize when an integral is improper, and decide convergence using limits and comparison.

## Readiness check

- **15.R1:** State the area of a trapezoid with parallel sides \(b_1,b_2\) and height \(h\).
- **15.R2:** Evaluate \(\int_1^\infty x^{-2}\,dx\).
- **15.R3:** Evaluate \(\ln1\).

## 15.1 Why numerical integration

Some functions have no elementary antiderivative: \(e^{-x^2}\) is the standard example. In other problems, the integrand is known only from measurements or a computer model. Numerical integration approximates the definite integral from function values.

All numerical methods return approximations. A decimal answer without an error estimate is incomplete when a precision claim is being made. The goal is not "the exact answer to many digits" but "an answer with a justified bound on the error."

## 15.2 Trapezoid, midpoint, and Simpson rules

Divide \([a,b]\) into \(n\) equal subintervals of width \(h=(b-a)/n\), with nodes \(x_i=a+ih\).

The **trapezoid rule** approximates each panel by a trapezoid:

\[
T_n=\frac h2\left[f(x_0)+2f(x_1)+\cdots+2f(x_{n-1})+f(x_n)\right].
\]

The **midpoint rule** uses the midpoint \(m_i=(x_{i-1}+x_i)/2\):

\[
M_n=h\sum_{i=1}^n f(m_i).
\]

**Simpson's rule** fits a parabola through three consecutive nodes and requires even \(n\):

\[
S_n=\frac h3\left[f(x_0)+4f(x_1)+2f(x_2)+4f(x_3)+\cdots+4f(x_{n-1})+f(x_n)\right].
\]

The pattern of coefficients is \(1,4,2,4,2,\ldots,4,1\).

:::figure trapezoid-simpson
The trapezoid rule joins sample points by straight segments. Simpson's rule uses parabolic panels, which can be much more accurate for smooth functions.
:::

### Worked example: trapezoid rule

For \(f(x)=x^2\) on \([0,2]\) with \(n=2\), \(h=1\) and nodes \(0,1,2\):

\[
T_2=\frac12[0+2(1)+4]=3.
\]

The exact integral is \(8/3\approx2.667\), so \(T_2\) overestimates by \(1/3\). With \(n=4\), the trapezoid value is \(2.75\), closer to \(8/3\). Refinement improves the approximation here, but the error is not zero at any finite \(n\).

### Worked example: Simpson's rule

For the same integral with \(n=2\),

\[
S_2=\frac13[0+4(1)+4]=\frac83,
\]

which is exact. Simpson's rule is exact for polynomials of degree at most three. That special exactness does not extend to all functions.

## 15.3 Error bounds

If \(|f''(x)|\le K\) on \([a,b]\), then

\[
|E_T|\le\frac{K(b-a)^3}{12n^2},
\qquad
|E_M|\le\frac{K(b-a)^3}{24n^2}.
\]

If \(|f^{(4)}(x)|\le K_4\), then for even \(n\),

\[
|E_S|\le\frac{K_4(b-a)^5}{180n^4}.
\]

These are worst-case bounds. The actual error may be much smaller. The bound is only as good as the constant \(K\), which must be justified on the whole interval.

### Worked example: choosing \(n\)

Suppose \(f(x)=1/x\) on \([1,2]\). Then \(f''(x)=2/x^3\), so \(|f''|\le2\) on \([1,2]\). To guarantee trapezoid error below \(0.001\),

\[
\frac{2(1)^3}{12n^2}<0.001
\quad\Longrightarrow\quad
n^2>\frac{2}{0.012}\approx166.7.
\]

Thus \(n\ge13\) suffices. This is a guarantee, not a prediction of the exact error.

## 15.4 Improper integrals

An integral is **improper** if the interval is unbounded or the integrand is unbounded at an endpoint or interior point.

For an infinite interval,

\[
\int_a^\infty f(x)\,dx=\lim_{R\to\infty}\int_a^R f(x)\,dx,
\]

provided the limit exists as a finite number. Similarly,

\[
\int_{-\infty}^b f(x)\,dx=\lim_{R\to-\infty}\int_R^b f(x)\,dx.
\]

For a vertical asymptote at \(a\),

\[
\int_a^b f(x)\,dx=\lim_{c\to a^+}\int_c^b f(x)\,dx,
\]

provided the limit exists. If the limit is finite, the integral **converges**; otherwise it **diverges**. The limit is part of the definition, not an optional computational trick.

### Worked example: a convergent tail

For \(p>1\),

\[
\int_1^\infty x^{-p}\,dx
=\lim_{R\to\infty}\left[\frac{x^{1-p}}{1-p}\right]_1^R
=\frac{1}{p-1}.
\]

For \(p=2\), the value is \(1\). The region has infinite width but finite area.

:::figure improper-tail
The tail of \(1/x^2\) becomes thin fast enough for the total area to be finite. The limit of the truncated integrals is the value of the improper integral.
:::

### Worked example: a divergent tail

For \(p=1\),

\[
\int_1^\infty\frac1x\,dx
=\lim_{R\to\infty}\ln R=\infty.
\]

The integral diverges. The terms \(1/x\) tend to zero, but not fast enough for the accumulated area to stay finite. This distinction is central to series as well.

## 15.5 Convergence tests for improper integrals

The **p-test** states:

\[
\int_1^\infty\frac1{x^p}\,dx
\text{ converges if and only if }p>1.
\]

For the singularity at \(0\),

\[
\int_0^1\frac1{x^p}\,dx
\text{ converges if and only if }p<1.
\]

**Comparison test.** If \(0\le f(x)\le g(x)\) for large \(x\) and \(\int g\) converges, then \(\int f\) converges. If \(0\le g(x)\le f(x)\) and \(\int g\) diverges, then \(\int f\) diverges.

For example, since \(0\le 1/(x^2+1)\le1/x^2\) for \(x\ge1\), and \(\int_1^\infty x^{-2}dx\) converges, the integral of \(1/(x^2+1)\) converges. The comparison gives convergence, not the exact value.

A positive integrand does not by itself imply convergence: \(1/x\) is positive on \([1,\infty)\), yet its integral diverges. Positivity is useful for comparison, not a substitute for a limit.

## 15.6 Numerical handling of improper integrals

To approximate \(\int_1^\infty f(x)\,dx\), truncate at \(R\) and bound the tail:

\[
\int_1^\infty f=\int_1^R f+\int_R^\infty f.
\]

If \(0\le f(x)\le C/x^p\) with \(p>1\), the tail is at most \(C/[(p-1)R^{p-1}]\). Choose \(R\) to make the tail small, then approximate the finite integral numerically. This separates the truncation error from the quadrature error; both must be controlled for a rigorous decimal claim.

At a vertical asymptote, a substitution may remove the singularity. For example, \(u=\sqrt x\) turns \(\int_0^1 x^{-1/2}dx\) into a proper integral. Otherwise, integrate from \(c>0\) and take a limit.

## 15.7 What numerical checks can and cannot show

A convergence plot or a table of values can suggest that a limit exists. It cannot prove convergence for all truncations. The p-test and comparison test are proved from limits of antiderivatives. Numerical evidence is valuable for detecting errors and estimating constants; it is not a substitute for the definition.

### Guided practice

- **15.G1:** Apply the trapezoid rule with \(n=2\) to \(f(x)=x^2\) on \([0,2]\).
- **15.G2:** Evaluate \(\int_0^1 x^{-1/2}dx\).

## Chapter summary

Trapezoid, midpoint, and Simpson rules approximate integrals from samples. Error bounds require derivative bounds on the whole interval and give worst-case guarantees, not exact errors. Improper integrals are defined by limits over unbounded intervals or singularities. The p-test and comparison test decide convergence; a finite value requires the limit to exist. Numerical truncation and quadrature errors must be controlled separately.

## Independent exercises

### A. Fluency

- **15.01:** Use the midpoint rule with \(n=2\) for \(f(x)=x\) on \([0,2]\).
- **15.02:** Use the trapezoid rule with \(n=2\) for \(f(x)=x\) on \([0,2]\).
- **15.03:** Use the trapezoid rule with \(n=4\) for \(f(x)=x^2\) on \([0,2]\).
- **15.04:** Use Simpson's rule with \(n=2\) for \(f(x)=x^2\) on \([0,2]\).
- **15.05:** Use Simpson's rule with \(n=2\) for \(f(x)=1/x\) on \([1,3]\).
- **15.06:** Use the midpoint rule with \(n=2\) for \(f(x)=1/x\) on \([1,3]\).

### B. Understanding

- **15.07:** For \(f(x)=x^2\) on \([0,2]\) and \(n=4\), use the trapezoid error bound to bound the error.
- **15.08:** Simpson's rule is exact for cubics. Does this imply it is exact for every smooth function? Explain.
- **15.09:** Evaluate \(\int_1^\infty x^{-2}dx\) and interpret the result geometrically.

### C. Error analysis

- **15.10:** A learner checks a numerical integral at several sample sizes, sees the values stabilize, and claims the integral is exact. Explain the problem.
- **15.11:** A learner says \(\int_1^\infty 1/x\,dx\) converges because the integrand is positive and decreasing. Correct the reasoning.

### D. Applications

- **15.12:** Evaluate \(\int_0^\infty e^{-x}dx\).
- **15.13:** Evaluate \(\int_1^\infty x^{-3/2}dx\).
- **15.14:** Determine whether \(\int_2^\infty \dfrac{1}{x\ln x}\,dx\) converges or diverges.

### E. Transfer and review

- **15.15:** Show that \(\int_1^\infty 1/x\,dx\) diverges.
- **15.16:** Show that \(\int_0^1 1/x\,dx\) diverges.
- **15.17:** Evaluate \(\int_0^1 x^{-1/2}dx\).
- **15.18:** Use comparison to show \(\int_1^\infty \dfrac{1}{x^2+1}\,dx\) converges, and give a bound on its value.
- **15.19:** Estimate \(\int_0^1 e^{-x^2}dx\) with the trapezoid rule and \(n=4\), and bound the error using \(|f''|\le2\).

### F. Optional challenge

- **15.20:** Find an \(n\) that guarantees trapezoid error below \(0.001\) for \(\int_1^2 \frac1x\,dx\).



---

# 16. Sequences, Series, and Taylor Approximation

**Starting point:** Limits, derivatives, and integrals from the preceding chapters.

**Destination:** Decide convergence of sequences and series, use standard series, and approximate functions with Taylor polynomials together with explicit remainder conditions.

## Readiness check

- **16.R1:** Evaluate the geometric sum \(\frac12+\frac14+\frac18+\cdots\).
- **16.R2:** Differentiate \(\sin x\).
- **16.R3:** Compute \(5!\).

## 16.1 Sequences and their limits

A **sequence** is an ordered list \(a_1,a_2,a_3,\ldots\). It converges to \(L\) if \(a_n\) can be made arbitrarily close to \(L\) by taking \(n\) sufficiently large. Formally, for every \(\varepsilon>0\) there is an integer \(N\) such that \(n>N\) implies \(|a_n-L|<\varepsilon\).

For example,

\[
\lim_{n\to\infty}\frac{n+1}{n}=1,
\qquad
\lim_{n\to\infty}\frac1n=0.
\]

A sequence can fail to converge by growing without bound, by oscillating, or by approaching different limits along different subsequences. Boundedness alone does not imply convergence: \((-1)^n\) is bounded but does not converge.

## 16.2 Series and partial sums

A **series** is a sum of infinitely many terms:

\[
\sum_{n=1}^\infty a_n.
\]

Its **partial sums** are

\[
S_N=\sum_{n=1}^N a_n.
\]

The series converges if the sequence \(S_N\) converges. Its value is the limit of the partial sums, not the result of adding infinitely many numbers in a single step.

A **geometric series** has the form

\[
\sum_{n=0}^\infty ar^n.
\]

For \(|r|<1\),

\[
\sum_{n=0}^\infty ar^n=\frac{a}{1-r}.
\]

For \(|r|\ge1\), the series diverges (except for the degenerate case \(a=0\)). The formula comes from

\[
S_N=a\frac{1-r^{N+1}}{1-r},
\]

and \(r^{N+1}\to0\) exactly when \(|r|<1\).

:::figure series-partial-sums
Partial sums of a geometric series can approach a finite limit even though infinitely many positive terms are added. The limit is the horizontal line suggested by the dots.
:::

## 16.3 The divergence test and positive series

If \(\sum a_n\) converges, then \(a_n\to0\). Equivalently, if \(a_n\) does not tend to \(0\), the series diverges. This is the **divergence test**.

The converse is false. The harmonic series

\[
\sum_{n=1}^\infty\frac1n
\]

has terms tending to \(0\), but it diverges. Its partial sums grow like \(\ln N\). Thus "terms go to zero" is necessary but not sufficient.

For series with nonnegative terms, several tests apply:

- **p-series:** \(\sum 1/n^p\) converges if and only if \(p>1\).
- **Comparison:** if \(0\le a_n\le b_n\) and \(\sum b_n\) converges, then \(\sum a_n\) converges; if \(\sum a_n\) diverges and \(a_n\le b_n\), then \(\sum b_n\) diverges.
- **Ratio test:** if \(\lim |a_{n+1}/a_n|=L<1\), the series converges absolutely; if \(L>1\), it diverges; if \(L=1\), the test is inconclusive.

The ratio test is particularly useful for factorials and exponentials. For \(a_n=n/2^n\),

\[
\frac{a_{n+1}}{a_n}
=\frac{n+1}{2^{n+1}}\cdot\frac{2^n}{n}
=\frac{n+1}{2n}\to\frac12<1,
\]

so the series converges.

## 16.4 Alternating series

An **alternating series** has terms whose signs alternate. If \(b_n\ge0\), \(b_{n+1}\le b_n\), and \(b_n\to0\), then

\[
\sum_{n=1}^\infty(-1)^{n-1}b_n
\]

converges. Moreover, the error after \(N\) terms is at most \(b_{N+1}\), the first omitted term.

The alternating harmonic series

\[
\sum_{n=1}^\infty\frac{(-1)^{n-1}}n
\]

converges, but the harmonic series of absolute values diverges. It is **conditionally convergent**: the series converges, but not absolutely.

Absolute convergence, \(\sum|a_n|<\infty\), implies convergence. The converse is false, as the alternating harmonic series shows. Absolute convergence is more robust because reordering absolutely convergent series does not change the sum; conditionally convergent series can change sum under reordering.

## 16.5 Taylor polynomials

If \(f\) has derivatives up to order \(n\) at \(a\), its **Taylor polynomial of degree \(n\)** is

\[
T_n(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k.
\]

It matches \(f\) and its first \(n\) derivatives at \(a\). For \(f(x)=e^x\) at \(a=0\),

\[
T_n(x)=1+x+\frac{x^2}{2!}+\cdots+\frac{x^n}{n!}.
\]

For \(\sin x\) at \(0\),

\[
T_1(x)=x,\qquad
T_3(x)=x-\frac{x^3}{3!},\qquad
T_5(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}.
\]

Because sine is odd, only odd powers appear. Because cosine is even, only even powers appear:

\[
\cos x\approx1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots.
\]

:::figure taylor-approximations
Higher-degree Taylor polynomials follow the function over a wider interval. Near the base point the lower-degree approximations may be excellent; far away they can diverge sharply from the function.
:::

## 16.6 Taylor's theorem and remainder

A Taylor polynomial is generally an approximation, not an equality. **Taylor's theorem with Lagrange remainder** states that if \(f\) has \(n+1\) derivatives on an interval containing \(a\) and \(x\), then

\[
f(x)=T_n(x)+R_n(x),
\]

where, for some \(c\) between \(a\) and \(x\),

\[
R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.
\]

This is an existence statement: \(c\) depends on \(x\) and is not usually known explicitly. To bound the error, bound \(|f^{(n+1)}(c)|\) on the interval.

### Worked example: bounding an exponential approximation

Approximate \(e^{0.2}\) by \(T_3(0.2)\). Here

\[
T_3(0.2)=1+0.2+\frac{0.04}{2}+\frac{0.008}{6}
=1.221333\ldots
\]

The remainder is

\[
R_3(0.2)=\frac{e^c}{4!}(0.2)^4
\]

for some \(c\in(0,0.2)\). Since \(e^c<e^{0.2}<1.23\),

\[
|R_3|\le\frac{1.23(0.0016)}{24}\approx8.2\times10^{-5}.
\]

The approximation is therefore accurate to about four decimal places, with a justified bound. The exact value is about \(1.221403\).

:::figure taylor-remainder
The remainder is the vertical gap between the function and the polynomial. A derivative bound converts that unknown gap into a numerical error bound.
:::

## 16.7 Standard series and intervals

The geometric series gives, for \(|x|<1\),

\[
\frac1{1-x}=1+x+x^2+\cdots.
\]

Integrating or differentiating standard series can produce new ones, but only inside the interval where the operations are justified. For example,

\[
\ln(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}-\cdots
\]

for \(-1<x\le1\), while the geometric series itself has interval \((-1,1)\).

The exponential, sine, and cosine series converge for every real \(x\). The logarithm series converges at \(x=1\) conditionally but diverges at \(x=-1\). Endpoint behaviour must be checked separately from the radius of convergence.

A function can be infinitely differentiable and still not equal its Taylor series everywhere. Equality requires the remainder to tend to zero. This is why Taylor's theorem, not the mere existence of derivatives, is the relevant tool for approximation claims.

## 16.8 Practical approximation

To use a Taylor polynomial responsibly:

1. Choose the base point and degree.
2. State the interval on which the approximation is used.
3. Bound the relevant derivative on that interval.
4. Convert the remainder formula into a numerical error bound.
5. Compare with any independent numerical check.

A plot of several Taylor polynomials can build intuition, but it does not prove an error bound. The remainder formula does.

### Guided practice

- **16.G1:** Evaluate the geometric series \(3+1+\frac13+\cdots\).
- **16.G2:** Write the degree-2 Taylor polynomial for \(e^x\) at \(0\) and use it to estimate \(e^{0.1}\).

## Chapter summary

Sequences converge when their terms approach a limit. Series converge when their partial sums do. Geometric and p-series are benchmarks; comparison and ratio tests handle many positive series. The divergence test is necessary but not sufficient. Alternating series can converge conditionally. Taylor polynomials approximate functions locally, and Taylor's theorem with remainder supplies error bounds under derivative conditions. Equality with an infinite series requires the remainder to vanish in the limit.

## Independent exercises

### A. Fluency

- **16.01:** Find \(\lim_{n\to\infty}(n+1)/n\).
- **16.02:** Find \(\lim_{n\to\infty}1/n\).
- **16.03:** Evaluate \(\sum_{n=1}^\infty 1/2^n\).
- **16.04:** Evaluate \(\sum_{n=0}^\infty 3(0.1)^n\).
- **16.05:** Does \(\sum 1/n^2\) converge?
- **16.06:** Does the harmonic series converge?

### B. Understanding

- **16.07:** Use the ratio test on \(\sum n/2^n\).
- **16.08:** Does \(\sum(-1)^{n-1}/n\) converge absolutely, conditionally, or diverge?
- **16.09:** Does \(\sum 2^n\) converge?

### C. Error analysis

- **16.10:** A learner says a series converges whenever its terms tend to \(0\). Give a counterexample and explain.
- **16.11:** A learner says a Taylor polynomial equals the function for all \(x\). Explain why this is generally false.

### D. Applications

- **16.12:** Write \(T_3\) for \(e^x\) at \(0\), estimate \(e^{0.2}\), and bound the error.
- **16.13:** Write \(T_3\) for \(\sin x\) at \(0\), estimate \(\sin(0.2)\), and bound the error.
- **16.14:** Write \(T_4\) for \(\cos x\) at \(0\).

### E. Transfer and review

- **16.15:** Find the interval of convergence of \(\sum x^n\).
- **16.16:** Write the degree-3 Taylor polynomial for \(\ln(1+x)\) at \(0\).
- **16.17:** Evaluate \(\sum_{n=1}^\infty \frac{1}{n(n+1)}\).
- **16.18:** Use the ratio test on \(\sum 2^n/n!\).
- **16.19:** Explain why \(|\sin x-T_3(x)|\le |x|^5/120\) for \(|x|\le1\), where \(T_3(x)=x-x^3/6\).

### F. Optional challenge

- **16.20:** Show that \(\sum(-1)^n/n^2\) converges absolutely.



---

# Quick Reference · Glossary and Symbols

## Limits and continuity

\[
\lim_{x\to a}f(x)=L
\quad\Longleftrightarrow\quad
\forall\varepsilon>0\ \exists\delta>0:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon.
\]

A two-sided limit exists exactly when both one-sided limits exist and agree. A function is continuous at \(a\) when \(f(a)\) is defined, the limit exists, and the two are equal. Polynomials and rational functions (where defined) are continuous.

**IVT:** continuous on \([a,b]\), with \(N\) between \(f(a)\) and \(f(b)\), implies some \(c\) has \(f(c)=N\).
**EVT:** continuous on a closed bounded interval implies a maximum and minimum are attained.

## Differentiation rules

\[
(f+g)'=f'+g',\qquad (cf)'=cf',
\]

\[
(fg)'=f'g+fg',\qquad
\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}\quad(g\ne0).
\]

\[
\frac{d}{dx}f(g(x))=f'(g(x))g'(x).
\]

The tangent at \(a\) is \(y-f(a)=f'(a)(x-a)\). The normal slope is \(-1/f'(a)\) when nonzero.

## Standard derivatives

\[
\frac{d}{dx}x^n=nx^{n-1},\qquad
\frac{d}{dx}e^x=e^x,\qquad
\frac{d}{dx}\ln x=\frac1x\ (x>0),
\]

\[
\frac{d}{dx}a^x=a^x\ln a,\qquad
\frac{d}{dx}\sin x=\cos x,\qquad
\frac{d}{dx}\cos x=-\sin x,
\]

\[
\frac{d}{dx}\tan x=\sec^2x,\qquad
\frac{d}{dx}\arcsin x=\frac1{\sqrt{1-x^2}},
\qquad
\frac{d}{dx}\arctan x=\frac1{1+x^2}.
\]

All trigonometric derivatives above assume radians. For degrees, multiply by \(\pi/180\).

## Applications of derivatives

Critical points: \(f'=0\) or \(f'\) undefined. On an interval, \(f'>0\) means increasing, \(f'<0\) means decreasing. \(f''>0\) means concave up, \(f''<0\) concave down. The second derivative test is inconclusive when \(f''=0\).

**MVT:** if \(f\) is continuous on \([a,b]\) and differentiable on \((a,b)\), then some \(c\in(a,b)\) has

\[
f'(c)=\frac{f(b)-f(a)}{b-a}.
\]

For optimization: state the domain, eliminate constraints, check critical points and endpoints, and distinguish local from global extrema. For related rates, differentiate the constraint with respect to time and attach units.

## Integration

\[
\int_a^b f(x)\,dx=\lim_{\text{refinements}}\sum_{i=1}^n f(x_i^*)\Delta x.
\]

For continuous \(f\) with antiderivative \(F\),

\[
\int_a^b f(x)\,dx=F(b)-F(a).
\]

\[
\frac{d}{dx}\int_a^x f(t)\,dt=f(x),\qquad
\int_a^b F'(t)\,dt=F(b)-F(a).
\]

Substitution:

\[
\int f(g(x))g'(x)\,dx=\int f(u)\,du,\qquad
\int_a^b f(g(x))g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du.
\]

Parts:

\[
\int u\,dv=uv-\int v\,du.
\]

Average value on \([a,b]\):

\[
\frac1{b-a}\int_a^b f(x)\,dx.
\]

Signed integral versus geometric area: geometric area uses \(|f|\) or adds positive regions separately.

## Numerical integration

With \(h=(b-a)/n\):

\[
T_n=\frac h2\left[f_0+2f_1+\cdots+2f_{n-1}+f_n\right],
\]

\[
M_n=h\sum_{i=1}^n f(m_i),
\]

\[
S_n=\frac h3\left[f_0+4f_1+2f_2+\cdots+4f_{n-1}+f_n\right]
\quad(n\text{ even}).
\]

If \(|f''|\le K\):

\[
|E_T|\le\frac{K(b-a)^3}{12n^2},\qquad
|E_M|\le\frac{K(b-a)^3}{24n^2}.
\]

If \(|f^{(4)}|\le K_4\):

\[
|E_S|\le\frac{K_4(b-a)^5}{180n^4}.
\]

## Improper integrals and series

\[
\int_a^\infty f=\lim_{R\to\infty}\int_a^R f,\qquad
\int_a^b f=\lim_{c\to a^+}\int_c^b f
\]

for a singularity at \(a\), provided the limit is finite.

\[
\int_1^\infty\frac{dx}{x^p}\text{ converges}\iff p>1,\qquad
\int_0^1\frac{dx}{x^p}\text{ converges}\iff p<1.
\]

Geometric series:

\[
\sum_{n=0}^\infty ar^n=\frac a{1-r}\quad(|r|<1).
\]

p-series:

\[
\sum\frac1{n^p}\text{ converges}\iff p>1.
\]

Ratio test: \(L=\lim|a_{n+1}/a_n|\). If \(L<1\), absolute convergence; if \(L>1\), divergence; if \(L=1\), inconclusive. Terms tending to zero is necessary, not sufficient.

## Series and Taylor forms

\[
e^x=\sum_{n=0}^\infty\frac{x^n}{n!},\qquad
\sin x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{(2n+1)!},
\]

\[
\cos x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n}}{(2n)!},\qquad
\frac1{1-x}=\sum_{n=0}^\infty x^n\ (|x|<1).
\]

Taylor polynomial:

\[
T_n(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k.
\]

Lagrange remainder:

\[
R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}
\]

for some \(c\) between \(a\) and \(x\). A Taylor polynomial is an approximation unless the remainder tends to zero or is exactly zero.

## Glossary

- **Average rate of change:** \((f(b)-f(a))/(b-a)\).
- **Derivative:** limit of a difference quotient; instantaneous rate and tangent slope.
- **Differentiable:** the derivative exists as a finite limit.
- **Critical point:** interior point where \(f'=0\) or \(f'\) does not exist.
- **Local extremum:** extremum relative to a neighbourhood.
- **Global extremum:** extremum relative to the whole stated domain.
- **Antiderivative:** a function whose derivative is the integrand.
- **Riemann sum:** finite sum \(f(x_i^*)\Delta x\) approximating an integral.
- **Improper integral:** integral defined by a limit because of an unbounded interval or integrand.
- **Convergence:** a sequence or series has a finite limit; an improper integral has a finite limiting value.
- **Conditional convergence:** a series converges but its absolute-value series diverges.
- **Taylor polynomial:** finite polynomial matching derivatives at a base point.
- **Remainder:** the difference between a function and its Taylor polynomial.

## Proof-status labels used

- **Proved or derived:** an argument is supplied in the chapter.
- **Used without full proof:** a standard theorem is stated with hypotheses and applied; its full proof belongs to real analysis.
- **Numerical check:** a finite computation supports or tests a claim but does not prove a general statement.
- **Model assumption:** a formula describes a situation under conditions that may fail outside the intended range.


---

# Worked Solutions


---

## Chapter 1



**1.R1** \(2(-1)^2-3=2-3=\boxed{-1}\).

**1.R2** \((9-3)/(4-1)=6/3=\boxed{2}\).

**1.R3** The denominator cannot be zero, so \(\boxed{x\ne2}\), or \(\mathbb R\setminus\{2\}\).

**1.G1** \((2+h)^2-4=(4+4h+h^2)-4=h(4+h)\), so the quotient is \(4+h\) for \(h\ne0\). At \(h=0.5\) it is \(\boxed{4.5}\). This is the secant slope from \(x=2\) to \(x=2.5\).

**1.G2** On \([1,3]\): \((45-5)/2=\boxed{20}\) m/s. On \([1,1.1]\): \((5(1.21)-5)/0.1=1.05/0.1=\boxed{10.5}\) m/s. The shorter interval gives a rate closer to the instantaneous value at \(t=1\).

**1.01** \(f(2)=6-4=\boxed{2}\). \(f(a+1)=3(a+1)-4=\boxed{3a-1}\).

**1.02** The radicand must be nonnegative: \(\boxed{x\ge3}\).

**1.03** \(\dfrac{(16+1)-(1+1)}{4-1}=\dfrac{15}{3}=\boxed{5}\).

**1.04** \(\dfrac{1/2-1}{2-1}=\boxed{-\tfrac12}\). The function decreases on this interval.

**1.05** \(\dfrac{8-1}{2-1}=\boxed{7}\).

**1.06** \(s(4)=20\), \(s(2)=6\), so \(\dfrac{20-6}{2}=\boxed{7}\).

**1.07** The quotient is in dollars per item. If it is positive, cost rises on average as more items are produced; if negative, cost falls on average over that interval. It is an average over the interval, not necessarily the cost of the next item.

**1.08** A secant uses two distinct inputs and measures net change divided by interval length. An instantaneous rate would concern one input and requires a limiting process as the second input approaches the first.

**1.09** \(\dfrac{(3+h)^2-9}{h}=\dfrac{9+6h+h^2-9}{h}=6+h\) for \(\boxed{h\ne0}\).

**1.10** The denominator must be the input change \(4-1=3\), not \(4\). The correct value is \(15/3=\boxed{5}\). The learner divided by the upper endpoint instead of by the interval width.

**1.11** The denominator would be zero whenever \(f(b)\ne f(a)\), and the expression carries no information about the input interval. The correct average rate is \(\boxed{\dfrac{f(b)-f(a)}{b-a}}\).

**1.12** \(P(0)=1000\) and \(P(20)=1000\cdot2^2=4000\). The average rate is \((4000-1000)/20=\boxed{150}\) people per year.

**1.13** \(s(2.5)=4(6.25)=25\) and \(s(2)=16\). The average velocity is \((25-16)/0.5=9/0.5=\boxed{18\text{ m/s}}\).

**1.14** \(C(20)=400+200=600\) and \(C(10)=100+100=200\). The average increase is \((600-200)/10=\boxed{40}\) dollars per item.

**1.15** The quotient simplifies to \(4+h\). Values: \(4.1\), \(4.01\), \(4.001\). They approach \(\boxed{4}\), the slope of the tangent at \(x=2\) (developed formally in Chapter 4).

**1.16** \(f(2)=2\), \(f(-1)=1\), and the input change is \(3\). The average rate is \(\boxed{1/3}\). The corner at \(0\) does not prevent an average over the whole interval.

**1.17** \(\dfrac{f(5)-3}{5-1}=0\), so \(f(5)-3=0\) and \(\boxed{f(5)=3}\).

**1.18** For example, \(f(x)=(x-1)(x-5)\) has \(f(1)=f(5)=0\), so its average rate is \(0\), but it is not constant: \(f(3)=-4\). An average rate of zero means equal endpoint values, not that the function is constant throughout.

**1.19** Total distance \(160\) km, total time \(3\) h, so the average speed is \(160/3\approx\boxed{53.3}\) km/h. The arithmetic mean of the two speeds would be \((100+30)/2=65\), but the car spent different amounts of time at each speed. An average rate weights by the denominator (time), not by the number of rates.

**1.20** Expand:

\[
f(q)-f(p)=a(q^2-p^2)+b(q-p)=a(q-p)(q+p)+b(q-p).
\]

Dividing by \(q-p\ne0\) gives \(\boxed{a(p+q)+b}\). As \(q\to p\), this approaches \(2ap+b\), the slope of the tangent at \(p\). The algebra is exact for every \(q\ne p\); the limiting statement is a preview, not yet a proved derivative rule.


---

## Chapter 2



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


---

## Chapter 3



**3.R1** \(f(2)=2^2=\boxed{4}\).

**3.R2** \(|0|=\boxed{0}\).

**3.R3** The real cube root is \(\boxed{2}\), since \(2^3=8\).

**3.G1** The limit is \(2\), but \(f(1)\) is undefined. It is \(\boxed{\text{not continuous}}\) at \(1\). Defining \(f(1)=2\) removes the hole and makes it continuous; this is a removable discontinuity.

**3.G2** \(f(1)=1-1-1=-1<0\) and \(f(2)=8-2-1=5>0\). The polynomial is continuous on \([1,2]\), so the IVT gives a root in \((1,2)\).

**3.01** It is a polynomial, and polynomials are built from constants and the identity by addition and multiplication, operations that preserve continuity. Equivalently, direct substitution gives the function value at every real input.

**3.02** The denominator is nonzero except at \(3\). The function is continuous on \(\boxed{\mathbb R\setminus\{3\}}\), with a vertical asymptote at \(x=3\).

**3.03** Factor: \(f(x)=x+2\) for \(x\ne2\), so the limit is \(4\). Defining \(\boxed{f(2)=4}\) makes the function continuous at \(2\).

**3.04** Left limit: \(1+1=2\). Right value: \(a(1)+3=a+3\). Set \(a+3=2\), so \(\boxed{a=-1}\). Then both sides equal \(2\), matching the defined value.

**3.05** For example, \(f(x)=0\) for \(x<0\) and \(f(x)=1\) for \(x\ge0\). At \(0\), the left limit is \(0\) and the right limit is \(1\); the two-sided limit does not exist.

**3.06** \(f(x)=1/x\) at \(x=0\): as \(x\to0^+\), \(f\to+\infty\), and as \(x\to0^-\), \(f\to-\infty\). The vertical asymptote is \(\boxed{x=0}\).

**3.07** Without continuity, the graph can jump over the target. Let \(f(x)=-1\) for \(x<0\) and \(f(x)=1\) for \(x\ge0\). Then \(f(-1)<0<f(1)\), but \(f\) never equals \(0\). The IVT's continuity hypothesis rules out such a jump.

**3.08** No. \(f(x)=x^2\) has a zero at \(0\), but \(f(x)\ge0\) on both sides; it touches the axis without changing sign. A sign change is sufficient for a zero when continuity holds, but not necessary.

**3.09** On \((0,1]\), \(1/x\) is continuous but unbounded: as \(x\to0^+\), it grows without limit, so it has no maximum. The interval is not closed, so the EVT does not apply.

**3.10** The IVT guarantees at least one root, not exactly one. The function could cross several times. Uniqueness needs an additional argument, such as strict monotonicity.

**3.11** Let \(f(x)=1/x\). Then \(f(-1)=-1<0\) and \(f(1)=1>0\), but \(f(x)\ne0\) for every nonzero \(x\). The function is not continuous on \([-1,1]\) because it is undefined at \(0\), so the IVT does not apply.

**3.12** Let \(f(x)=x^2-2\). Then \(f(1)=-1<0\) and \(f(2)=2>0\). The polynomial is continuous on \([1,2]\), so the IVT gives \(c\in(1,2)\) with \(f(c)=0\), i.e. \(c^2=2\).

**3.13** Let \(g(x)=\cos x-x\). Then \(g(0)=1>0\) and \(g(1)=\cos1-1<0\) because \(0<\cos1<1\). The function is continuous on \([0,1]\), so there is \(c\in(0,1)\) with \(\cos c=c\).

**3.14** \(f(1)=-1\), \(f(2)=5\). Midpoint \(1.5\): \(f(1.5)=0.875>0\), so root in \([1,1.5]\). Midpoint \(1.25\): \(f(1.25)\approx-0.297<0\), so root in \([1.25,1.5]\). Midpoint \(1.375\): \(f(1.375)\approx0.225>0\), so the root lies in \(\boxed{[1.25,1.375]}\).

**3.15** \(f(0)=-1\) and \(f(1)=1\), so the IVT gives at least one root. If \(x_2>x_1\), then \(x_2^3>x_1^3\) and \(x_2>x_1\), hence \(f(x_2)>f(x_1)\). The function is strictly increasing, so it cannot take the value \(0\) twice. Therefore there is exactly one real root.

**3.16** Left limit at \(2\): \(2^2=4\). Right limit: \(4(2)-4=4\). The value is \(f(2)=4\). All three agree, so the function is \(\boxed{\text{continuous at }2}\).

**3.17** Solve \(c^2=4\) with \(c\in[0,3]\). The solutions are \(\pm2\), and only \(\boxed{c=2}\) lies in the interval.

**3.18** Yes, the IVT guarantees at least one zero because the function is continuous and the endpoint signs differ. Its exact location cannot be determined from the two values alone; many continuous functions share those endpoints and have zeros in different places.

**3.19** Need \(x^2-1\ge0\), so \(x\le-1\) or \(x\ge1\). The domain is \(\boxed{(-\infty,-1]\cup[1,\infty)}\). On each interval it is a composition of continuous functions, so it is continuous there.

**3.20** \(f(0)=-1<0\) and \(f(1)=2>0\), so the IVT gives at least one root. For uniqueness, if \(x_2>x_1\), then \(x_2^3>x_1^3\) and \(2x_2>2x_1\), so \(f(x_2)>f(x_1)\). Thus \(f\) is strictly increasing and can have at most one root. Combining existence and uniqueness gives exactly one real root.


---

## Chapter 4



**4.R1** \((2+h)^2=4+4h+h^2\).

**4.R2** \(\dfrac{1+2h+h^2-1}{h}=\dfrac{h(2+h)}{h}=2+h\) for \(h\ne0\).

**4.R3** \((13-5)/(6-2)=8/4=\boxed{2}\).

**4.G1** \(\dfrac{(1+h)^2-1}{h}=\dfrac{2h+h^2}{h}=2+h\to\boxed{2}\).

**4.G2** \(\dfrac{1/(2+h)-1/2}{h}=\dfrac{-h}{2h(2+h)}=\dfrac{-1}{2(2+h)}\to\boxed{-\tfrac14}\).

**4.01** \(\dfrac{3(x+h)+2-(3x+2)}{h}=\dfrac{3h}{h}=3\), so \(f'(x)=\boxed{3}\).

**4.02** \(\dfrac{(4+h)^2-16}{h}=8+h\to\boxed{8}\).

**4.03** \(\dfrac{(-1+h)^2-1}{h}=-2+h\to\boxed{-2}\).

**4.04** \(\dfrac{(2+h)^3-8}{h}=12+6h+h^2\to\boxed{12}\).

**4.05** \(\dfrac{1/(1+h)-1}{h}=\dfrac{-1}{1+h}\to\boxed{-1}\).

**4.06** Conjugate: \(\dfrac{\sqrt{9+h}-3}{h}=\dfrac{1}{\sqrt{9+h}+3}\to\boxed{1/6}\).

**4.07** If the derivative exists, \(f(x)-f(a)=\frac{f(x)-f(a)}{x-a}(x-a)\to f'(a)\cdot0=0\), so \(f(x)\to f(a)\). The absolute value \(f(x)=|x|\) is continuous at \(0\) but has one-sided slopes \(-1\) and \(1\), so it is not differentiable there.

**4.08** \(f'(a)\) is the slope of the tangent to \(y=f(x)\) at \(x=a\). A positive sign means the function is increasing locally; a negative sign means decreasing locally; zero suggests a horizontal tangent, though the function may still be increasing, decreasing, or neither nearby.

**4.09** Units are dollars per item. \(C'(50)=12\) means that near \(50\) items, the cost is increasing at about \(12\) dollars per additional item. It is a marginal rate, not the total cost of the 51st item exactly.

**4.10** \(f(2)\) is an output value; \(f'(2)\) is a limit of slopes. For example, \(f(x)=x^2\) has \(f(2)=4\) but \(f'(2)=4\) only coincidentally; \(f(x)=x^2+1\) has \(f(2)=5\) and \(f'(2)=4\). The derivative depends on change near \(2\), not on the height at \(2\).

**4.11** Symmetry does not force a tangent. At \(0\), the right quotient is \(1\) and the left quotient is \(-1\); they disagree, so the derivative does not exist. The graph has a corner, not a horizontal tangent.

**4.12** \(P'(3)=250\) means the population is increasing at about \(250\) people per year at \(t=3\). The units are people per year.

**4.13** Near \(100\) units, cost is increasing at about \(8\) dollars per additional unit. This is a marginal cost, an instantaneous rate, not necessarily the exact cost jump from \(100\) to \(101\).

**4.14** \(s'(t)=2t\) (computed from the definition or the power rule later), so \(s'(3)=6\). The velocity is \(\boxed{6\text{ m/s}}\).

**4.15** \(\dfrac{(1+h)^2+3(1+h)-4}{h}=\dfrac{1+2h+h^2+3+3h-4}{h}=\dfrac{5h+h^2}{h}=5+h\to\boxed{5}\).

**4.16** Left derivative at \(1\): \(\frac{(1+h)^2-1}{h}=2+h\to2\) as \(h\to0^-\). Right derivative: \(\frac{(2(1+h)-1)-1}{h}=\frac{2h}{h}=2\). Both equal \(2\), and the function is continuous at \(1\), so \(f'(1)=\boxed{2}\).

**4.17** For \(h>0\), \(\frac{|2+h-2|-0}{h}=1\); for \(h<0\), it is \(-1\). The one-sided derivatives differ, so the derivative at \(2\) \(\boxed{\text{does not exist}}\). The graph has a corner at \((2,0)\).

**4.18** \(\dfrac{(0+h)^3-0}{h}=\dfrac{h^3}{h}=h^2\to0\). Thus \(f'(0)=\boxed{0}\). The tangent is horizontal, even though the function is increasing through \(0\).

**4.19** \(f'(2)=4\) and \(f(2)=4\). The tangent is \(y-4=4(x-2)\), or \(\boxed{y=4x-4}\).

**4.20** \(\dfrac{\sqrt{1+h}-1}{h}=\dfrac{1+h-1}{h(\sqrt{1+h}+1)}=\dfrac{1}{\sqrt{1+h}+1}\to\boxed{\tfrac12}\).


---

## Chapter 5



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


---

## Chapter 6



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


---

## Chapter 7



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


---

## Chapter 8



**8.R1** \(\sin0=0\), \(\cos0=1\).

**8.R2** \(60^\circ=60\pi/180=\boxed{\pi/3}\) radians.

**8.R3** \(\sin^2\theta+\cos^2\theta=1\) for every \(\theta\).

**8.G1** \(\boxed{3\cos(3x)}\).

**8.G2** \(\boxed{\sec^2x}\), where \(\cos x\ne0\).

**8.01** \(\boxed{\cos x}\).

**8.02** \(\boxed{-\sin x}\).

**8.03** \(\boxed{2\cos(2x)}\).

**8.04** \(-\sin(x^2)\cdot2x=\boxed{-2x\sin(x^2)}\).

**8.05** \(\sec^2(3x)\cdot3=\boxed{3\sec^2(3x)}\), where \(\cos(3x)\ne0\).

**8.06** Product rule: \(\boxed{\sin x+x\cos x}\).

**8.07** Product rule: \(\cos x\cos x+\sin x(-\sin x)=\cos^2x-\sin^2x=\boxed{\cos(2x)}\).

**8.08** \(\sec x=(\cos x)^{-1}\), so the derivative is \(-(\cos x)^{-2}(-\sin x)=\boxed{\sec x\tan x}\).

**8.09** \(\boxed{\dfrac{1}{1+x^2}}\) for all real \(x\).

**8.10** If \(x\) is in degrees, the derivative is \(\boxed{\frac{\pi}{180}\cos x}\). A degree is \(\pi/180\) radians, so the chain rule introduces that factor. The formula \(\cos x\) applies only in radians.

**8.11** Use the chain rule with outer square: \(2\sin x\cdot\cos x=\boxed{\sin(2x)}\). The learner differentiated the outer square but omitted the inner derivative.

**8.12** \(v=x'(t)=6\cos(2t)\), so \(v(0)=\boxed{6}\) units per time.

**8.13** \(\theta'(t)=0.1\sqrt{g/L}\cos(\sqrt{g/L}\,t)\). The amplitude is \(\boxed{0.1\sqrt{g/L}}\) radians per time.

**8.14** \(h'(t)=8(\pi/10)\cos(\pi t/10)\), so \(h'(0)=\boxed{4\pi/5\approx2.51}\) metres per unit time.

**8.15** \(f(0)=0\), \(f'(0)=1\). Tangent: \(\boxed{y=x}\).

**8.16** \(\tan x=\sin x/\cos x\). Then

\[
(\tan x)'=\frac{\cos x\cos x-\sin x(-\sin x)}{\cos^2x}
=\frac{\cos^2x+\sin^2x}{\cos^2x}
=\boxed{\sec^2x}.
\]

**8.17** Let \(u=x/2\). Then \(y'=\dfrac{1/2}{\sqrt{1-(x/2)^2}}=\boxed{\dfrac{1}{\sqrt{4-x^2}}}\). The domain is \(-2<x<2\); at the endpoints the denominator vanishes.

**8.18** \(\cos(\sqrt x)\cdot\dfrac{1}{2\sqrt x}=\boxed{\dfrac{\cos\sqrt x}{2\sqrt x}}\), \(x>0\).

**8.19** \(\sin(0.05)\approx\boxed{0.05}\). Since \(|\sin\theta-\theta|\le|\theta|^3/6\), the error is at most \((0.05)^3/6\approx2.08\times10^{-5}\). The actual error is about \(2.08\times10^{-5}\), so the estimate is within the bound.

**8.20** Using \(\sin(\theta+h)=\sin\theta\cos h+\cos\theta\sin h\),

\[
\frac{\sin(\theta+h)-\sin\theta}{h}
=\sin\theta\frac{\cos h-1}{h}
+\cos\theta\frac{\sin h}{h}.
\]

As \(h\to0\), the first quotient tends to \(0\) and the second to \(1\). Therefore the limit is \(\cos\theta\). The standard limits are geometric facts about the unit circle in radians; they are not consequences of the derivative formula being proved.


---

## Chapter 9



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


---

## Chapter 10



**10.R1** \(3(x^2-1)=0\), so \(\boxed{x=\pm1}\).

**10.R2** \(1-3=\boxed{-2}\).

**10.R3** \((4-0)/(2-0)=\boxed{2}\).

**10.G1** \(f'(x)=2x-4=0\) gives \(x=2\). \(f''(2)=2>0\), so \(f(2)=-4\) is a local (and global) minimum.

**10.G2** Average slope \((4-0)/2=2\). Need \(2c=2\), so \(\boxed{c=1}\), which lies in \((0,2)\).

**10.01** \(f'(x)=3x^2-3=3(x-1)(x+1)\), so \(\boxed{x=-1,1}\).

**10.02** \(f'(x)=2x-4>0\) when \(\boxed{x>2}\), i.e. on \((2,\infty)\).

**10.03** \(f'(x)=3x^2\ge0\), and \(f'\) is zero only at \(0\). The function is increasing everywhere; it is \(\boxed{\text{nowhere decreasing}}\).

**10.04** \(f'\) changes from positive to negative at \(-1\), so \(f(-1)=2\) is a local maximum. It changes from negative to positive at \(1\), so \(f(1)=-2\) is a local minimum.

**10.05** \(f''(x)=2>0\) everywhere, so the graph is \(\boxed{\text{concave up on all of }\mathbb R}\).

**10.06** \(f''(x)=6x\), which changes sign at \(0\). The inflection point is \(\boxed{(0,0)}\).

**10.07** \(f'(x)=4x^3\), so \(f'(0)=0\). \(f''(x)=12x^2\), so \(f''(0)=0\). The test is \(\boxed{\text{inconclusive}}\). In fact \(x^4\ge0=f(0)\), so \(0\) is a global minimum, but that conclusion needs a separate argument.

**10.08** Average slope \(8/2=4\). Solve \(3c^2=4\): \(c=\pm2/\sqrt3\). Only \(\boxed{c=2/\sqrt3}\) lies in \((0,2)\).

**10.09** \(f(-1)=0=f(1)\), so Rolle's theorem applies. \(f'(x)=2x=0\) gives \(\boxed{c=0}\), which lies in \((-1,1)\).

**10.10** \(f(x)=x^3\) has \(f'(0)=0\), but \(0\) is neither a local nor a global maximum: \(f(2)=8>0=f(0)\) and \(f(-2)=-8<0\). A zero derivative identifies a candidate, not a maximum.

**10.11** \(f(x)=x^3\) has \(f'(0)=0\), yet it is strictly increasing everywhere. The correct statement is that \(f'>0\) on an interval implies increasing; \(f'\ge0\) with zeros only at isolated points also implies strictly increasing. The converse "increasing implies \(f'>0\) everywhere" is false because the derivative may vanish at isolated points.

**10.12** \(P'(x)=-2x+10=0\) gives \(x=5\). \(P''=-2<0\), so \(x=5\) is a maximum. Maximum profit \(P(5)=-25+50=\boxed{25}\).

**10.13** \(v(t)=3t^2-6t\), \(a(t)=6t-6\). At \(t=2\), \(a=\boxed{6}\) units per time squared.

**10.14** The MVT applied to position \(s(t)\) on the trip interval gives some instant \(c\) with \(s'(c)\) equal to the average velocity. Thus the car's instantaneous velocity equals \(60\) km/h at least once, assuming differentiability. Since that velocity is positive, its speed is also \(60\) km/h at that instant.

**10.15** \(f'(x)=3(x^2-1)\), critical points \(\pm1\). Values: \(f(-2)=-2\), \(f(-1)=2\), \(f(1)=-2\), \(f(2)=2\). Global maximum \(\boxed{2}\), attained at \(x=-1\) and \(x=2\); global minimum \(\boxed{-2}\), attained at \(x=-2\) and \(x=1\).

**10.16** \(f(-1)=-3<0\) and \(f(0)=1>0\), so the IVT gives a root. If \(x_2>x_1\), then \(x_2^3>x_1^3\) and \(3x_2>3x_1\), so \(f(x_2)>f(x_1)\). The function is strictly increasing, so the root is unique.

**10.17** For any \(a<b\) in the interval, the MVT gives \(f(b)-f(a)=f'(c)(b-a)=0\). Hence \(f(b)=f(a)\) for all pairs, so \(f\) is constant.

**10.18** The derivative changes from positive to negative at \(1\), so \(f\) has a \(\boxed{\text{local maximum}}\) at \(x=1\) (assuming continuity there). The value cannot be determined without knowing \(f\).

**10.19** \(f'(x)=3x^2+2ax+b\). The critical points are \(-1\) and \(3\), so

\[
3x^2+2ax+b=3(x+1)(x-3)=3x^2-6x-9.
\]

Matching coefficients gives \(2a=-6\), so \(a=-3\), and \(b=-9\). Then \(f''(-1)=-12<0\) and \(f''(3)=12>0\), confirming the required types. \(\boxed{a=-3,\ b=-9}\).

**10.20** If \(a=b\), both sides are zero. Otherwise apply the MVT to \(\sin x\) on the interval between \(a\) and \(b\): there is \(c\) with

\[
\sin a-\sin b=\cos c\,(a-b).
\]

Taking absolute values, \(|\sin a-\sin b|=|\cos c||a-b|\le|a-b|\), since \(|\cos c|\le1\).


---

## Chapter 11



**11.R1** Complete the square or use \(-b/(2a)\): \(x=2\).

**11.R2** \(3x(x-4)\).

**11.R3** \(\sqrt{9+16}=\boxed{5}\).

**11.G1** \(A'=10-2x=0\) gives \(x=5\). \(A(5)=25\), and endpoints give \(0\). Maximum \(\boxed{25}\).

**11.G2** \(x^2+y^2=25\), with \(x=3\) gives \(y=4\). Differentiating, \(2x x'+2y y'=0\), so \(y'=-x x'/y=-(3)(1)/4=\boxed{-3/4}\).

**11.01** \(f'=2x-6=0\) gives \(x=3\). \(f(3)=9-18+5=\boxed{-4}\), a minimum because \(f''=2>0\).

**11.02** \(f'=-2x+8=0\) gives \(x=4\). \(f(4)=-16+32=\boxed{16}\).

**11.03** Critical points \(\pm1\). Values: \(f(-2)=-2\), \(f(-1)=2\), \(f(1)=-2\), \(f(2)=2\). Global maximum \(\boxed{2}\) at \(x=-1,2\); global minimum \(\boxed{-2}\) at \(x=-2,1\).

**11.04** \(2x+2y=20\), so \(y=10-x\) and \(A=x(10-x)\). \(A'=10-2x=0\), \(x=5\), \(y=5\). Maximum area \(\boxed{25}\).

**11.05** \(y=10-x\), product \(P=x(10-x)\). \(P'=10-2x=0\), \(x=5\), maximum product \(\boxed{25}\).

**11.06** \(V=x(12-2x)^2\). \(V'=12(x-2)(x-6)\). In \((0,6)\), \(x=2\). \(V(2)=2(8)^2=\boxed{128}\). The endpoints give zero volume, so this is the maximum.

**11.07** Let \(x\) be the side perpendicular to the river and \(y\) the parallel side. Fence used: \(2x+y=100\), so \(y=100-2x\). Area \(A=x(100-2x)=100x-2x^2\). \(A'=100-4x=0\), \(x=25\), \(y=50\). Maximum area \(\boxed{1250\text{ m}^2}\).

**11.08** Volume \(V=\pi r^2h\) fixed, so \(h=V/(\pi r^2)\). Surface \(S=2\pi r^2+2\pi rh=2\pi r^2+2V/r\). Then \(S'=4\pi r-2V/r^2=0\), so \(2\pi r^3=V\). Substituting \(V=\pi r^2h\) gives \(2\pi r^3=\pi r^2h\), hence \(h=2r\). Since \(S''=4\pi+4V/r^3>0\), this is a minimum. The height equals the diameter \(2r\).

**11.09** \(A=\pi r^2\), so \(dA/dt=2\pi r\,dr/dt=2\pi(3)(2)=\boxed{12\pi\text{ cm}^2/\text{s}}\).

**11.10** \(f(x)=x\) has \(f'=1\ne0\), so there are no critical points. Its maximum on \([0,1]\) is at the endpoint \(x=1\), and its minimum at \(x=0\). Ignoring endpoints would miss both.

**11.11** \(f'(x)=4x^3-4x=4x(x-1)(x+1)\). Critical points \(0,\pm1\). \(f(0)=0\) is a local maximum, but \(f(\pm2)=16-8=8>0\), so the global maximum is \(8\) at the endpoints. A local maximum need not be global.

**11.12** By similar triangles, the water surface radius is \(r=h/2\). Water volume \(V=\tfrac13\pi r^2h=\tfrac13\pi(h^2/4)h=\pi h^3/12\). Then \(dV/dt=(\pi h^2/4)\,dh/dt\). With \(dV/dt=2\) and \(h=2\):

\[
2=\frac{\pi(4)}4\frac{dh}{dt}=\pi\frac{dh}{dt},
\]

so \(\boxed{dh/dt=2/\pi\text{ m/min}}\).

**11.13** \(x^2+y^2=100\). At \(x=6\), \(y=8\). Differentiating, \(2x x'+2y y'=0\), so with \(x'=2\):

\[
y'=-\frac{x}{y}x'=-\frac68(2)=\boxed{-\frac32\text{ m/s}}.
\]

The top is descending at \(1.5\) m/s.

**11.14** Let \(x\) be the person's distance from the lamp and \(s\) the shadow length. Similar triangles:

\[
\frac{2}{4}=\frac{s}{x+s}.
\]

Thus \(2(x+s)=4s\), so \(s=x\). Therefore \(ds/dt=dx/dt=\boxed{1.5\text{ m/s}}\).

**11.15** \(A'(x)=1-100/x^2=0\), so \(x^2=100\) and \(x=10\) (positive). \(A(10)=10+10=\boxed{20}\). \(A''=200/x^3>0\), so this is a minimum.

**11.16** Minimize \(D^2=x^2+(x+2)^2=2x^2+4x+4\). Derivative \(4x+4=0\), so \(x=-1\), \(y=1\). The point is \(\boxed{(-1,1)}\), and the distance is \(\sqrt{2}\).

**11.17** \(R(p)=p(100-2p)=100p-2p^2\). \(R'=100-4p=0\), so \(p=25\). Then \(q=50\) and \(R=1250\). Maximum revenue \(\boxed{1250}\).

**11.18** Let the base side be \(x\) and height \(h\). Volume \(x^2h=32\), so \(h=32/x^2\). Surface \(S=x^2+4xh=x^2+128/x\). \(S'=2x-128/x^2=0\), so \(x^3=64\), \(x=4\), \(h=2\). Minimum surface \(\boxed{4^2+4(4)(2)=48}\).

**11.19** \(A=s^2\), so \(dA/dt=2s\,ds/dt=2(4)(0.5)=\boxed{4\text{ cm}^2/\text{s}}\).

**11.20** Let the perimeter be \(P\), and let one side be \(x\). The other side is \(P/2-x\), with \(0<x<P/2\). Area

\[
A(x)=x(P/2-x)=Px/2-x^2.
\]

Then \(A'(x)=P/2-2x=0\), so \(x=P/4\). The other side is also \(P/4\), so the rectangle is a square. Since \(A''=-2<0\), this critical point is a maximum, and the endpoints give zero area. Thus the square maximizes area among rectangles of fixed perimeter.


---

## Chapter 12



**12.R1** \(10\).

**12.R2** \(1+4+9=\boxed{14}\).

**12.R3** \((2-0)/4=\boxed{0.5}\).

**12.G1** \(\Delta x=1\). Right endpoints \(1,2\). Sum \(1(1)+1(2)=\boxed{3}\). The exact integral is \(2\).

**12.G2** \(\Delta x=0.5\), right endpoints \(0.5,1\). Sum \(0.5(0.25+1)=\boxed{0.625}\).

**12.01** \(5(6)/2=\boxed{15}\).

**12.02** \(2(1+2+3+4)+4=20+4=\boxed{24}\).

**12.03** \(\Delta x=1/4\), right endpoints \(1/4,1/2,3/4,1\). Sum \((1/4)(0.25+0.5+0.75+1)=(1/4)(2.5)=\boxed{0.625}\).

**12.04** Left endpoints \(0,1/4,1/2,3/4\). Sum \((1/4)(0+0.25+0.5+0.75)=\boxed{0.375}\).

**12.05** \(\Delta x=1\), right endpoints \(1,2\). Sum \(1(1)+1(4)=\boxed{5}\).

**12.06** Midpoints \(0.5,1.5\). Sum \(1(0.5)+1(1.5)=\boxed{2}\).

**12.07** The positive and negative triangles have equal magnitudes, so \(\boxed{0}\).

**12.08** The region consists of two triangles of area \(1/2\), so the geometric area is \(\boxed{1}\).

**12.09** \((\text{m/s})(\text{s})=\boxed{\text{metres}}\).

**12.10** A Riemann sum is a finite approximation. The integral is the limit as the partition is refined; for most functions, any finite \(n\) leaves a nonzero error. The error may be small, but it is not automatically zero.

**12.11** A negative integral means the signed contribution is negative, typically because the graph lies below the axis. Geometric area is nonnegative; it is obtained by integrating the absolute value or by adding positive regions. Negative signed area does not mean "no area."

**12.12** \(\int_0^3 2t\,dt=9\) m. Right sum with \(n=3\): \(\Delta t=1\), endpoints \(1,2,3\), values \(2,4,6\), sum \(1(2+4+6)=\boxed{12}\), an overestimate because \(2t\) is increasing.

**12.13** \(\int_0^2(t-1)\,dt=[t^2/2-t]_0^2=2-2=0\). Displacement is \(0\). Distance is \(\int_0^2|t-1|\,dt\): two triangles of area \(1/2\), total \(\boxed{1\text{ m}}\).

**12.14** Right endpoints \(1,2,3,4\), values \(4,5,6,7\), sum \(1(4+5+6+7)=22\) L. Exact \(\int_0^4(3+t)\,dt=12+8=20\) L. The right sum overestimates by \(2\) L.

**12.15** For an increasing function, the left endpoint value is the smallest on each subinterval, so the left rectangle lies below the curve. The left sum \(\boxed{\text{underestimates}}\) the integral. The right sum overestimates.

**12.16** \(\Delta x=1/n\), right endpoints \(i/n\). Sum:

\[
\sum_{i=1}^n\frac{i}{n}\cdot\frac1n
=\frac1{n^2}\frac{n(n+1)}2=\frac{n+1}{2n}.
\]

The limit is \(\boxed{1/2}\).

**12.17** Right sum:

\[
\sum_{i=1}^n\left(\frac{i}{n}\right)^2\frac1n
=\frac1{n^3}\frac{n(n+1)(2n+1)}6
=\frac{(n+1)(2n+1)}{6n^2}.
\]

As \(n\to\infty\), this tends to \(2/6=\boxed{1/3}\).

**12.18** On \([0,4]\) with \(n=2\), \(\Delta t=2\), midpoints \(1\) and \(3\). Estimate \(2v(1)+2v(3)=2(2)+2(9)=\boxed{22}\).

**12.19** Finitely many sums test finitely many partitions and sample choices. Integrability requires a limit that works for all sufficiently fine partitions, independent of sample points. Many numerical checks can suggest a value but cannot establish the universal statement. A theorem, such as continuity implying integrability, supplies the proof.

**12.20** For any \(n\), every rectangle has height \(c\) and width \(\Delta x=(b-a)/n\). The sum is

\[
\sum_{i=1}^n c\Delta x=n c\frac{b-a}{n}=c(b-a).
\]

This is independent of \(n\) and of the sample points.


---

## Chapter 13



**13.R1** \(x^3/3\) (plus any constant).

**13.R2** \(\boxed{x^2}\).

**13.R3** \(\boxed{8/3}\).

**13.G1** \(\left[x^2\right]_1^3=9-1=\boxed{8}\).

**13.G2** By the FTC accumulation part, the derivative is \(\boxed{x^2+1}\).

**13.01** \(\left[x^2/2\right]_0^1=\boxed{1/2}\).

**13.02** \(\left[x^3/3\right]_0^2=\boxed{8/3}\).

**13.03** \(\left[\ln x\right]_1^2=\boxed{\ln2}\).

**13.04** \(\left[-\cos x\right]_0^\pi=-(-1)-(-1)=2\). \(\boxed{2}\).

**13.05** \(\left[e^x\right]_0^1=\boxed{e-1}\).

**13.06** \(\left[\tfrac23x^{3/2}\right]_1^4=\tfrac23(8-1)=\boxed{14/3}\).

**13.07** \(\left[x^3-x^2\right]_0^2=8-4=\boxed{4}\).

**13.08** \(\boxed{1/x}\), \(x>0\).

**13.09** Chain rule with upper limit \(x^2\): \(\boxed{2x\sin(x^2)}\).

**13.10** The left side is \(\int_0^1 x^2\,dx=1/3\). The right side is \(\left(\int_0^1 x\,dx\right)^2=(1/2)^2=1/4\). Since \(1/3\ne1/4\), the claimed product rule is false.

**13.11** \(1/x\) is unbounded as \(x\to0^+\), so it is not continuous on \([0,1]\) and has no finite antiderivative at \(0\). The FTC's hypotheses fail. The improper integral diverges; it is not equal to a real number.

**13.12** \(\int_0^2 3t^2\,dt=[t^3]_0^2=\boxed{8\text{ m}}\).

**13.13** \(\frac13\int_0^3 x^2\,dx=\frac13\cdot\frac{27}{3}=\boxed{3}\).

**13.14** Signed integral: \(\int_{-1}^1 x^3\,dx=0\) by odd symmetry. Geometric area: \(2\int_0^1 x^3\,dx=2(1/4)=\boxed{1/2}\).

**13.15** \(\int_0^3(2+t)\,dt=6+\frac92=\boxed{10.5\text{ L}}\).

**13.16** Reverse limits: \(\frac{d}{dx}\left[-\int_1^x\sqrt{1+t^2}\,dt\right]=\boxed{-\sqrt{1+x^2}}\).

**13.17** \(\int_{-2}^2 x^3\,dx=0\) by odd symmetry, and \(\int_{-2}^2 1\,dx=4\). Total \(\boxed{4}\).

**13.18** \(C(4)=100+\int_0^4(2x+3)\,dx=100+[x^2+3x]_0^4=100+16+12=\boxed{128}\).

**13.19** The sign function jumps at \(0\), so it is not continuous there and has no derivative at \(0\). Its derivative is \(0\) elsewhere, and the integral of that derivative over \([-1,1]\) is \(0\), while the net change \(\operatorname{sgn}(1)-\operatorname{sgn}(-1)=2\). The FTC requires continuity (or a suitable generalization); the missing jump contribution breaks the endpoint identity.

**13.20** For \(h\ne0\),

\[
\frac{A(x+h)-A(x)}{h}
=\frac1h\int_x^{x+h}f(t)\,dt.
\]

For continuous \(f\), the values of \(f\) on the small interval stay close to \(f(x)\). The mean value theorem for integrals (or an epsilon argument) gives some \(c_h\) between \(x\) and \(x+h\) with the quotient equal to \(f(c_h)\). As \(h\to0\), \(c_h\to x\), and continuity gives \(f(c_h)\to f(x)\). Hence \(A'(x)=f(x)\). This outline uses the mean value theorem for integrals and continuity; a full proof tracks the epsilon estimates carefully.


---

## Chapter 14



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


---

## Chapter 15



**15.R1** \(A=\frac{b_1+b_2}{2}h\).

**15.R2** \(\left[-x^{-1}\right]_1^\infty=0-(-1)=\boxed{1}\).

**15.R3** \(\boxed{0}\).

**15.G1** \(h=1\), nodes \(0,1,2\): \(T_2=\frac12[0+2(1)+4]=\boxed{3}\).

**15.G2** \(\int_0^1 x^{-1/2}dx=\left[2\sqrt x\right]_0^1=\boxed{2}\).

**15.01** Midpoints \(0.5,1.5\), width \(1\): \(1(0.5)+1(1.5)=\boxed{2}\).

**15.02** \(T_2=\frac12[0+2(1)+2]=\boxed{2}\).

**15.03** \(h=0.5\). \(T_4=\frac{0.5}{2}[0+2(0.25)+2(1)+2(2.25)+4]=0.25(11)=\boxed{2.75}\).

**15.04** \(S_2=\frac13[0+4(1)+4]=\boxed{8/3}\).

**15.05** \(h=1\): \(S_2=\frac13[1+4(1/2)+1/3]=\frac13(1+2+1/3)=\boxed{10/9}\).

**15.06** Midpoints \(1.5,2.5\): \(M_2=1(2/3+2/5)=10/15+6/15=\boxed{16/15}\).

**15.07** \(|f''|=2\), so \(|E_T|\le2(2)^3/(12\cdot16)=16/192=\boxed{1/12\approx0.0833}\). The actual error is \(8/3-2.75=1/12\), so the bound is attained here.

**15.08** No. Simpson's exactness for cubics is a special algebraic property of degree-three polynomials. For a general smooth function, the fourth-derivative error term is usually nonzero, and the rule is only an approximation.

**15.09** \(\int_1^\infty x^{-2}dx=1\). The region under \(1/x^2\) for \(x\ge1\) has infinite horizontal extent but finite area \(1\).

**15.10** Stable numerical values across sample sizes are evidence of convergence, not proof of exactness. The true integral may differ from the stable value by a small amount, and the samples may miss features between nodes. An error bound or exact antiderivative is needed for an exactness claim.

**15.11** Positivity and decrease do not imply convergence. \(\int_1^R 1/x\,dx=\ln R\to\infty\). The p-test requires \(p>1\); here \(p=1\), so the integral diverges.

**15.12** \(\left[-e^{-x}\right]_0^\infty=0-(-1)=\boxed{1}\).

**15.13** \(\left[-2x^{-1/2}\right]_1^\infty=0-(-2)=\boxed{2}\).

**15.14** \(\int_2^R \frac{dx}{x\ln x}=\ln(\ln R)-\ln(\ln2)\to\infty\). The integral \(\boxed{\text{diverges}}\), even though \(1/(x\ln x)\to0\).

**15.15** \(\int_1^R 1/x\,dx=\ln R\to\infty\), so the improper integral diverges.

**15.16** \(\int_c^1 1/x\,dx=-\ln c\to\infty\) as \(c\to0^+\), so it diverges.

**15.17** \(\left[2\sqrt x\right]_0^1=\boxed{2}\). The singularity is integrable.

**15.18** For \(x\ge1\), \(0<1/(x^2+1)<1/x^2\). Since \(\int_1^\infty x^{-2}dx=1\), the comparison test gives convergence, and the value is positive and less than \(1\). (In fact it equals \(\pi/4\).)

**15.19** Nodes \(0,0.25,0.5,0.75,1\), values approximately \(1,0.9394,0.7788,0.5698,0.3679\). Then

\[
T_4=0.125[1+2(0.9394+0.7788+0.5698)+0.3679]\approx\boxed{0.7430}.
\]

With \(|f''|\le2\), the error is at most \(2/(12\cdot16)=1/96\approx0.0104\). The exact value is about \(0.7468\), within the bound.

**15.20** For \(f(x)=1/x\) on \([1,2]\), \(|f''|\le2\). Require

\[
\frac{2}{12n^2}<0.001.
\]

Then \(n^2>166.7\), so \(\boxed{n\ge13}\) suffices.


---

## Chapter 16



**16.R1** \(a=1/2\), \(r=1/2\), sum \((1/2)/(1-1/2)=\boxed{1}\).

**16.R2** \(\boxed{\cos x}\).

**16.R3** \(5!=5\cdot4\cdot3\cdot2\cdot1=\boxed{120}\).

**16.G1** \(a=3\), \(r=1/3\), sum \(3/(1-1/3)=3/(2/3)=\boxed{9/2}\).

**16.G2** \(T_2(x)=1+x+x^2/2\). At \(0.1\): \(1+0.1+0.005=\boxed{1.105}\).

**16.01** \((n+1)/n=1+1/n\to\boxed{1}\).

**16.02** \(\boxed{0}\).

**16.03** \(a=1/2\), \(r=1/2\): \((1/2)/(1/2)=\boxed{1}\).

**16.04** \(3/(1-0.1)=3/0.9=\boxed{10/3}\).

**16.05** p-series with \(p=2>1\), so it \(\boxed{\text{converges}}\).

**16.06** The harmonic series \(\boxed{\text{diverges}}\), even though \(1/n\to0\).

**16.07** Ratio: \((n+1)/2^{n+1}\cdot2^n/n=(n+1)/(2n)\to1/2<1\). The series \(\boxed{\text{converges}}\).

**16.08** The alternating harmonic series converges by the alternating series test. The absolute series is harmonic and diverges. Therefore it converges \(\boxed{\text{conditionally}}\).

**16.09** The terms \(2^n\to\infty\), so they do not tend to \(0\). The series \(\boxed{\text{diverges}}\) by the divergence test.

**16.10** The harmonic series \(\sum1/n\) has terms tending to \(0\) but diverges. Terms tending to zero is necessary, not sufficient; partial sums may still grow without bound.

**16.11** A finite Taylor polynomial agrees with the function at the base point and in derivatives up to its degree, but it generally differs elsewhere. Equality holds only if the remainder tends to zero (or the function is itself a polynomial of that degree). For example, \(T_1(x)=x\) for \(\sin x\) differs from \(\sin x\) for \(x\ne0\).

**16.12** \(T_3(x)=1+x+x^2/2+x^3/6\). At \(0.2\):

\[
T_3(0.2)=1+0.2+0.02+\frac{0.008}{6}\approx\boxed{1.22133}.
\]

Remainder \(|R_3|\le e^{0.2}(0.2)^4/24<1.23(0.0016)/24\approx\boxed{8.2\times10^{-5}}\).

**16.13** \(T_3(x)=x-x^3/6\). At \(0.2\):

\[
T_3(0.2)=0.2-\frac{0.008}{6}\approx\boxed{0.198667}.
\]

Using the degree-4 form (the \(x^4\) coefficient is zero) and the fifth derivative \(\cos c\),

\[
|R|\le\frac{(0.2)^5}{120}\approx\boxed{2.67\times10^{-6}}.
\]

**16.14** \(T_4(x)=\boxed{1-\frac{x^2}{2}+\frac{x^4}{24}}\).

**16.15** Geometric with \(r=x\): converges for \(|x|<1\), diverges for \(|x|\ge1\). Interval \(\boxed{(-1,1)}\).

**16.16** \(\ln(1+x)\approx\boxed{x-\frac{x^2}{2}+\frac{x^3}{3}}\).

**16.17** \(\frac1{n(n+1)}=\frac1n-\frac1{n+1}\), so the partial sum telescopes to \(1-\frac1{N+1}\to\boxed{1}\).

**16.18** Ratio:

\[
\frac{2^{n+1}}{(n+1)!}\cdot\frac{n!}{2^n}=\frac{2}{n+1}\to0<1.
\]

The series \(\boxed{\text{converges}}\).

**16.19** Since sine is odd, \(T_3=T_4\) (the \(x^4\) coefficient is zero). Apply Taylor's theorem with Lagrange remainder at degree \(4\): the remainder is \(\cos(c)x^5/5!\) for some \(c\) between \(0\) and \(x\). Since \(|\cos c|\le1\), the error is at most \(\boxed{|x|^5/120}\). This bound is valid for all real \(x\), in particular \(|x|\le1\).

**16.20** Absolute values give \(\sum 1/n^2\), a p-series with \(p=2>1\), which converges. Therefore the original alternating series converges absolutely.
