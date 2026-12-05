# 9. Simultaneous Linear Equations

**Starting point:** One-variable linear equations, distribution, and substitution (Chapters 1–3).

**Destination:** Solve two linear conditions together, interpret their common solution, and recognise inconsistent or dependent systems.

## Readiness check

- **9.R1:** Solve \(3x+2=14\).
- **9.R2:** Expand \(2(5-y)\).
- **9.R3:** Evaluate \(2x+y\) at \(x=3,\ y=-1\).

Review Chapters 1–3 as needed.

## 9.1 One equation may leave many possibilities

If two ticket types cost ₦500 and ₦800, knowing that 10 tickets were sold does not tell you how many of each. Let their counts be \(x\) and \(y\). Then:

\[
x+y=10.
\]

Possible nonnegative integer pairs include \((0,10),(1,9),(2,8)\), and so on. An **ordered pair** \((x,y)\) records the first quantity first; \((2,8)\) is not interchangeable with \((8,2)\) when the ticket types differ.

Suppose the revenue was ₦6,200. A second condition is:

\[
500x+800y=6200.
\]

A **simultaneous solution** must satisfy both original equations at once. Solving one condition while ignoring the other is not enough.

## 9.2 Substitution replaces an equal quantity

### Worked example: \(x+y=10\), \(500x+800y=6200\)

From the first equation, \(x=10-y\). Replace \(x\) in the second:

\[
500(10-y)+800y=6200.
\]

Expand and collect:

\[
5000+300y=6200,\qquad y=4.
\]

Then \(x=10-4=6\).

Check both conditions: \(6+4=10\), and \(500(6)+800(4)=3000+3200=6200\).

Answer: **6 tickets of the first type and 4 of the second**.

Substitution works because the first equation says the two replaced quantities are equal. It is especially convenient when a variable is already isolated or has coefficient 1.

### Guided practice

- **9.G1:** Solve \(y=2x+1\) and \(x+y=10\). Check both equations.

## 9.3 Elimination combines equations to remove a variable

### Worked example: \(2x+y=11\), \(x-y=1\)

Add the complete left sides and complete right sides:

\[
(2x+y)+(x-y)=11+1.
\]

The \(y\)-terms cancel, leaving \(3x=12\), so \(x=4\). Substitute into \(x-y=1\): \(4-y=1\), giving \(y=3\).

Check: \(2(4)+3=11\), and \(4-3=1\).

The sum equation alone has many solutions, so it cannot replace the whole system by itself. Retain one original equation to recover and check the second variable.

### Worked example: make coefficients match

Solve:

\[
2x+3y=13,\qquad3x-2y=0.
\]

Multiply the first equation by 2 and the second by 3:

\[
4x+6y=26,\qquad9x-6y=0.
\]

Add: \(13x=26\), so \(x=2\). Substitute into \(3x-2y=0\): \(6-2y=0\), so \(y=3\).

Multiplying an equation means multiplying **every term on both sides**, including its constant.

### Guided practice

- **9.G2:** Solve \(3x+2y=16\) and \(x-2y=0\) by elimination.

## 9.4 Zero, one, or infinitely many common solutions

Consider:

\[
x+y=4,\qquad2x+2y=10.
\]

Doubling the first would give \(2x+2y=8\), not 10. Subtracting produces \(0=2\), so there is **no simultaneous solution**.

Now compare:

\[
x+y=4,\qquad2x+2y=8.
\]

The second simply repeats the first in scaled form. Elimination gives \(0=0\). Every pair satisfying \(x+y=4\) satisfies both. There are infinitely many real pairs.

The domain still matters. If \(x,y\) must be nonnegative integers, there are only five such pairs: \((0,4),(1,3),(2,2),(3,1),(4,0)\).

Do not say that any two equations in two unknowns necessarily have one solution. Independence and consistency matter.

## 9.5 A geometric preview

On a coordinate plane, the horizontal axis records \(x\) and the vertical axis \(y\). The point \((3,2)\) is reached by moving 3 units right and 2 up from the origin \((0,0)\).

A linear equation in two variables, with at least one nonzero variable coefficient, describes a straight line of solution points. A simultaneous solution is a point shared by the lines.

:::figure crossing-lines
The lines meet at (3, 2). That point satisfies both x + y = 5 and x − y = 1.
:::

Distinct nonparallel lines meet once; distinct parallel lines never meet; coincident lines share every point. These pictures match the algebraic possibilities above.

:::figure parallel-coincident
Distinct parallel lines have no common point. When two equations describe the same line, every point of that line is shared.
:::

Graphs can illustrate a result, but reading a small diagram gives limited precision. Algebra gives an exact pair. Volume 3 develops graphing systematically.

## 9.6 Translate two independent pieces of information

### Worked example: counts and totals

A class buys 12 notebooks, some at ₦300 and some at ₦500. The total is ₦4,800. Let \(x\) be the cheaper count and \(y\) the dearer count.

\[
x+y=12,\qquad300x+500y=4800.
\]

Multiply the first by 300 and subtract:

\[
200y=1200,\qquad y=6,\quad x=6.
\]

The result must be a pair of nonnegative integers. A negative or fractional notebook count would signal incompatible data or a model that needs reconsideration.

## Chapter summary

A simultaneous solution satisfies every condition. Substitute equal expressions or eliminate a variable by combining complete equations. Retain enough information to recover both unknowns, and interpret contradiction, dependence, and domain restrictions correctly.

## Independent exercises

### A. Fluency

- **9.01:** Solve \(x+y=9,\ x-y=3\).
- **9.02:** Solve \(y=3x-2,\ x+y=10\).
- **9.03:** Solve \(2x+y=8,\ x-y=1\).
- **9.04:** Solve \(3x+2y=12,\ x+2y=8\).
- **9.05:** Solve \(2x+3y=7,\ 3x-2y=4\).
- **9.06:** Solve \(x+y=1,\ x-y=4\).

### B. Understanding

- **9.07:** Why must a proposed pair be checked in both original equations?
- **9.08:** Explain why adding two equations alone does not usually determine a unique pair.
- **9.09:** What does a contradiction after valid elimination tell you about the original system?

### C. Error analysis

- **9.10:** A learner doubles \(2x+3y=7\) and writes \(4x+6y=7\). Correct the operation.
- **9.11:** A learner finds \(x=4\) and stops when solving \(2x+y=11,\ x-y=1\). Complete the answer and checks.

### D. Applications

- **9.12:** Ten tickets cost a total ₦6,800. Some cost ₦500 and others ₦800. Find the count of each.
- **9.13:** Two numbers have sum 25 and difference 7, with the first larger. Find them.
- **9.14:** A rectangle has perimeter 30 cm and its length exceeds its width by 3 cm. Find both dimensions.

### E. Transfer and review

- **9.15:** Solve \(x+y=3,\ 2x+2y=8\).
- **9.16:** Describe all real solutions of \(x-y=2,\ 3x-3y=6\).
- **9.17:** Solve \(x/2+y=5,\ x-y=1\).
- **9.18:** Solve \(0.2x+0.1y=1.1,\ x-y=1\).
- **9.19:** List all nonnegative integer solutions of \(x+y=3,\ 2x+2y=6\).

### F. Optional challenge

- **9.20:** Solve \(2(x+y)=14\) and \(3x-y=9\). Explain why the first equation can be simplified before choosing an elimination method.

<!-- SOLUTIONS -->

**9.R1** \(3x=12\), so \(\boxed{x=4}\).

**9.R2** \(\boxed{10-2y}\).

**9.R3** \(2(3)+(-1)=\boxed5\).

**9.G1** Substitute: \(x+2x+1=10\), so \(x=3,\ y=7\). Check: \(7=2(3)+1\) and \(3+7=10\).

**9.G2** Add: \(4x=16\), so \(x=4\). Then \(4-2y=0\), giving \(y=2\). Check: \(12+4=16\).

**9.01** Add to get \(2x=12\), so \(\boxed{x=6,\ y=3}\).

**9.02** \(x+3x-2=10\), so \(\boxed{x=3,\ y=7}\).

**9.03** Add: \(3x=9\), hence \(\boxed{x=3,\ y=2}\).

**9.04** Subtract the second equation from the first: \(2x=4\), so \(x=2\). Then \(2+2y=8\), giving \(\boxed{y=3}\).

**9.05** Double the first and triple the second: \(4x+6y=14,\ 9x-6y=12\). Add: \(13x=26\), so \(\boxed{x=2,\ y=1}\).

**9.06** Add: \(2x=5\), so \(\boxed{x=5/2,\ y=-3/2}\). Negative and fractional values are allowed because no narrower domain was stated.

**9.07** A pair may satisfy one condition and fail another. “Simultaneous” requires both, and checking both also catches substitution or elimination errors.

**9.08** One combined linear equation usually describes a whole line of pairs. Retaining another independent condition selects its intersection with another line.

**9.09** **No common solution**, provided the transformations were valid and the domain was preserved.

**9.10** Double the right side too: \(\boxed{4x+6y=14}\).

**9.11** From \(x-y=1\), \(4-y=1\), so \(y=3\). The pair is \(\boxed{(4,3)}\); checks are \(8+3=11\) and \(4-3=1\).

**9.12** Let cheap and dear counts be \(x,y\). \(x+y=10\), \(500x+800y=6800\). Subtract \(500(x+y)=5000\): \(300y=1800\), giving **4 cheap and 6 dear tickets**.

**9.13** \(x+y=25,\ x-y=7\). Adding gives \(x=16\), then \(y=9\). **16 and 9**.

**9.14** \(l+w=15,\ l-w=3\). Add: \(l=9\), then \(w=6\). Dimensions: **9 cm by 6 cm**.

**9.15** Double the first: \(2x+2y=6\), inconsistent with 8. **No solution.**

**9.16** The second repeats the first. **All pairs with \(x=y+2\), for any real \(y\)**.

**9.17** From \(x=y+1\), \((y+1)/2+y=5\). Multiply by 2: \(3y+1=10\), so \(\boxed{y=3,\ x=4}\).

**9.18** Multiply the first by 10: \(2x+y=11\). Add \(x-y=1\): \(3x=12\), so \(\boxed{x=4,\ y=3}\).

**9.19** The equations are dependent. Nonnegative integer pairs are \(\boxed{(0,3),(1,2),(2,1),(3,0)}\).

**9.20** Divide the first by nonzero 2 to get \(x+y=7\). Add to \(3x-y=9\): \(4x=16\), so \(\boxed{x=4,\ y=3}\). Both original equations check.
