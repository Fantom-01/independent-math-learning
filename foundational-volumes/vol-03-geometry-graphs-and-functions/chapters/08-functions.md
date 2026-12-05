# 8. Functions, Domains, and Inverses

**Starting point:** Substitution, equations, coordinates, and line graphs.

**Destination:** Treat a function as an input-output rule with a domain, distinguish range from codomain, and handle composition and inverses without losing restrictions.

## Readiness check

- **8.R1:** Evaluate \(2x^2-1\) at \(x=-3\).
- **8.R2:** State the excluded input of \(1/(x-4)\).
- **8.R3:** Solve \(y=3x-2\) for \(x\).

Review Volume 2 if needed.

## 8.1 One output for every allowed input

A **function** assigns exactly one output to each input in its **domain**. Different inputs may share an output.

For \(f(x)=x^2\) on the real numbers, both 2 and \(-2\) produce 4. This is still a function: each particular input has only one output.

\(f(3)\) means “the value of function \(f\) at input 3,” not \(f\times3\).

The **codomain** is a specified target set containing the outputs. The **range** is the set of outputs actually attained.

For \(f:\mathbb R\to\mathbb R,\ f(x)=x^2\), the symbol \(\mathbb R\) denotes the real numbers. The domain and codomain are both real numbers, but the range is only \(y\ge0\).

:::figure function-mapping
A function assigns one output to each input. Two inputs may share an output; one input may not have two outputs.
:::

A rule without its domain may hide important distinctions. The same square rule on all real numbers and on nonnegative numbers has different inverse behaviour.

## 8.2 Find the domain before calculating

For real-valued formulas:

- Denominators must be nonzero.
- Square-root arguments must be nonnegative.
- Logarithm arguments must be positive, with a valid log base.
- A physical context may add positive-length or integer-count restrictions.

### Worked example: \(f(x)=\sqrt{x-2}\)

Require \(x-2\ge0\), so the natural real domain is \(x\ge2\). Outputs are nonnegative, and every nonnegative output can occur, so the range is \(y\ge0\).

### Worked example: \(g(x)=1/(x+3)\)

Domain: \(x\ne-3\). The output cannot be zero, because a fraction with numerator 1 cannot equal zero. Every nonzero real output is possible, so the range is \(y\ne0\).

“Natural domain” means all real inputs for which the stated formula is defined. A question can deliberately choose a smaller domain.

### Guided practice

- **8.G1:** Find the natural real domain of \(h(x)=\sqrt{x+1}/(x-2)\). Do not assume its range has the same restriction as its domain.

## 8.3 Graphs and the vertical-line test

The graph of \(f\) contains all points \((x,f(x))\) for allowed inputs.

A vertical line at one x-value must meet a function graph at most once. Two intersections would give two outputs for one input. It may meet zero times when that x-value is outside the domain.

The relation \(x^2+y^2=1\) describes a circle, not a single function \(y=f(x)\): at \(x=0\), both \(y=1\) and \(y=-1\) occur.

The upper semicircle \(y=\sqrt{1-x^2}\), for \(-1\le x\le1\), is a function. Choosing one branch changes the relation being represented.

:::figure vertical-test
A full circle fails the vertical-line test. Its upper semicircle assigns just one y-value to each input in its domain.
:::

## 8.4 Compose functions in the stated order

\[
(f\circ g)(x)=f(g(x))
\]

means apply \(g\) first, then \(f\). The symbol \(\circ\) denotes composition, not multiplication.

### Worked example: \(f(x)=2x+1,\ g(x)=x^2\)

\[
f(g(x))=2x^2+1,\qquad g(f(x))=(2x+1)^2.
\]

These are not generally equal. At \(x=1\), they give 3 and 9.

For composition, an input must be allowed by the inner function, and its intermediate output must be allowed by the outer one.

### Worked example: roots and composition

Let \(f(x)=\sqrt x\), domain \(x\ge0\), and \(g(x)=x-3\), domain all real.

- \(f(g(x))=\sqrt{x-3}\), domain \(x\ge3\).
- \(g(f(x))=\sqrt x-3\), domain \(x\ge0\).

Simplifying the formula does not remove the requirement that every stage exists.

### Guided practice

- **8.G2:** For \(f(x)=3x-2,\ g(x)=x+4\), find both \(f(g(x))\) and \(g(f(x))\).

## 8.5 Inverses undo a one-to-one function

A function is **one-to-one** when different inputs always give different outputs. Then each output in its range identifies a unique original input, allowing an inverse function.

### Worked example: \(f(x)=3x-2\)

Write \(y=3x-2\) and solve for \(x\): \(x=(y+2)/3\). The inverse rule is:

\[
f^{-1}(x)=\frac{x+2}{3}.
\]

The notation means inverse function, not reciprocal. Check:

\[
f^{-1}(f(x))=\frac{3x-2+2}{3}=x.
\]

The inverse has the original range as its domain and the original domain as its range.

For \(f(x)=x^2\) on all real numbers, outputs do not identify a unique input. Restricting to \(x\ge0\) makes the inverse \(f^{-1}(x)=\sqrt x\), with domain \(x\ge0\).

On the original all-real domain, \(\sqrt{x^2}=\lvert x\rvert\), not \(x\). This is exactly why the unrestricted square function cannot be undone by one square-root branch.

Graphically, an inverse swaps coordinates: \((a,b)\) becomes \((b,a)\). The two graphs reflect in the line \(y=x\).

## 8.6 Piecewise rules

A function can use different formulas on different parts of its domain:

\[
f(x)=
\begin{cases}
-x,&x<0,\\
x,&x\ge0.
\end{cases}
\]

This is the absolute-value function. It still assigns one output to every real input. Conditions at the boundaries prevent ambiguity or missing values.

A delivery tariff could charge ₦500 for \(0<m\le1\) kg and ₦800 for \(1<m\le2\) kg. At exactly 1 kg, the first fee applies. At 0 kg, no fee is defined by that particular tariff.

**Programming connection:** A piecewise rule resembles a conditional branch, but the mathematical specification should make clear which inputs are accepted and which single output each receives.

## Chapter summary

A function needs an input rule and domain. Range is what is attained, not automatically the codomain. Compose inside first, preserve intermediate domains, and require one-to-one behaviour before claiming an inverse function.

## Independent exercises

### A. Fluency

- **8.01:** For \(f(x)=3x^2-2\), find \(f(-2)\).
- **8.02:** Find the natural real domain of \(1/(x-5)\).
- **8.03:** Find the natural real domain of \(\sqrt{4-x}\).
- **8.04:** For \(f(x)=2x+3,\ g(x)=x-1\), find \(f(g(x))\).
- **8.05:** Find the inverse of \(f(x)=5x+1\) on all real numbers.
- **8.06:** State the range of \(f(x)=x^2+2\) on all real numbers.

### B. Understanding

- **8.07:** Can two inputs share an output in a function? Can one input have two outputs?
- **8.08:** Distinguish codomain and range for \(f:\mathbb R\to\mathbb R,\ f(x)=x^2\).
- **8.09:** Why does the full circle \(x^2+y^2=4\) fail to define a single y-function of x?

### C. Error analysis

- **8.10:** A learner writes \(f^{-1}(x)=1/f(x)\) for \(f(x)=2x+1\). Correct it.
- **8.11:** A learner says \(\sqrt{x^2}\) undoes squaring for every real \(x\). Give a counterexample and a suitable restriction.

### D. Applications

- **8.12:** A cost function is \(C(n)=300+200n\) for nonnegative integer item counts. Find \(C(4)\) and state the domain.
- **8.13:** A tariff charges ₦400 for \(0<m\le1\) kg and ₦700 for \(1<m\le3\) kg. Find the fees at 1 kg and 1.5 kg.
- **8.14:** A rectangle has fixed perimeter 20 m and width \(x\) m. Write its area as a function of \(x\) and give the nondegenerate physical domain.

### E. Transfer and review

- **8.15:** For \(f(x)=x^2,\ g(x)=x+2\), find both compositions.
- **8.16:** Find the domain of \(\sqrt{x-1}/(x-3)\).
- **8.17:** Find the inverse of \(f(x)=x^2\) when its domain is \(x\le0\).
- **8.18:** Let \(f(x)=1/x\), domain \(x\ne0\). Find \(f(f(x))\) and preserve its domain.
- **8.19:** Evaluate the piecewise absolute-value rule at \(-4,0,3\).

### F. Optional challenge

- **8.20:** On domain \(x\ge2\), \(f(x)=(x-2)^2+1\). Find its range and inverse, including the inverse's domain.

<!-- SOLUTIONS -->

**8.R1** \(2(9)-1=\boxed{17}\).

**8.R2** \(\boxed{x=4}\).

**8.R3** \(\boxed{x=(y+2)/3}\).

**8.G1** Need \(x\ge-1\) and \(x\ne2\). Both conditions must hold.

**8.G2** \(f(g(x))=3(x+4)-2=\boxed{3x+10}\); \(g(f(x))=3x-2+4=\boxed{3x+2}\).

**8.01** \(3(4)-2=\boxed{10}\).

**8.02** \(\boxed{x\ne5}\).

**8.03** \(4-x\ge0\), so \(\boxed{x\le4}\).

**8.04** \(2(x-1)+3=\boxed{2x+1}\).

**8.05** \(\boxed{f^{-1}(x)=(x-1)/5}\).

**8.06** \(\boxed{y\ge2}\), with minimum 2 at \(x=0\).

**8.07** Different inputs **may** share one output. One input **may not** have two outputs in a function.

**8.08** Codomain: all real numbers. Range: only nonnegative reals, because squares cannot be negative and every nonnegative real is a square.

**8.09** At \(x=0\), both \(y=2\) and \(y=-2\) satisfy it, giving two outputs.

**8.10** Solve \(y=2x+1\) for the original input: \(\boxed{f^{-1}(x)=(x-1)/2}\), not \(1/(2x+1)\).

**8.11** At \(x=-3\), \(\sqrt{x^2}=3\ne-3\). Restrict the original square function to \(\boxed{x\ge0}\) for the nonnegative square root to undo it.

**8.12** \(\boxed{C(4)=\text{₦}1,100}\). Domain \(n=0,1,2,\ldots\).

**8.13** At 1 kg: \(\boxed{\text{₦}400}\). At 1.5 kg: \(\boxed{\text{₦}700}\).

**8.14** Length \(10-x\). Area \(\boxed{A(x)=x(10-x)}\), with \(\boxed{0<x<10}\).

**8.15** \(f(g(x))=\boxed{(x+2)^2}\); \(g(f(x))=\boxed{x^2+2}\).

**8.16** \(\boxed{x\ge1,\ x\ne3}\).

**8.17** The negative branch: \(\boxed{f^{-1}(x)=-\sqrt x}\), domain \(\boxed{x\ge0}\).

**8.18** \(1/(1/x)=\boxed x\), but \(\boxed{x\ne0}\) remains.

**8.19** Outputs \(\boxed{4,0,3}\), respectively.

**8.20** The range is \(\boxed{y\ge1}\). From \(y-1=(x-2)^2\), the domain selects \(x-2\ge0\), so \(\boxed{f^{-1}(x)=2+\sqrt{x-1}}\), domain \(\boxed{x\ge1}\).
