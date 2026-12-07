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

<!-- SOLUTIONS -->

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
