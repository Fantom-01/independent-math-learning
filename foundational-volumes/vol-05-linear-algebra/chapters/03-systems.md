# 3. Linear Systems and Their Geometry

**Starting point:** Algebraic equations, straight lines, and linear combinations.

**Destination:** Model simultaneous linear conditions and interpret zero, one, or infinitely many solutions.

## Readiness check

- **3.R1:** Solve x + 3 = 7.
- **3.R2:** Does (2,1) satisfy 2x + y = 5?
- **3.R3:** Expand 3(x + y).

Review substitution and equations if needed.

## 3.1 What makes an equation linear?

A linear equation in unknowns x₁,…,xₙ has the form

\[
a_1x_1+\cdots+a_nx_n=b,
\]

where the coefficients and b are fixed real numbers. Unknowns occur only to the first power and are not multiplied together.

Thus 2x − 3y = 5 is linear; xy = 5 and x² + y = 5 are not. A coefficient may be irrational or negative without making the equation nonlinear.

A **system** asks for values satisfying all its equations at once. Solving each equation separately without finding common values does not solve the system.

## 3.2 A model begins with named quantities

### Worked example: two ticket prices

An adult ticket costs a and a child ticket costs c. Two adults and one child pay 25 units; one adult and two children pay 20 units:

\[
2a+c=25,\qquad a+2c=20.
\]

From the first, c = 25 − 2a. Substitute into the second:

\[
a+2(25-2a)=20,\qquad -3a=-30.
\]

So a = 10 and c = 5. Check **both original equations**: 20 + 5 = 25 and 10 + 10 = 20.

The units and nonnegative-price restriction belong to the model. A negative result would prompt investigation of assumptions or data; it would not automatically invalidate algebra.

### Guided practice

- **3.G1:** Solve x + y = 7 and x − y = 1. Check both equations.

## 3.3 Intersections explain solution counts

In two unknowns, a nondegenerate linear equation represents a line. Two lines may meet once, be parallel and distinct, or coincide.

:::figure system-lines
Intersecting lines give one solution; distinct parallel lines give none; coincident lines give infinitely many. Equation count alone does not decide which occurs.
:::

Examples:

- x + y = 3 and x − y = 1 give (2,1).
- x + y = 3 and x + y = 4 have no solution.
- x + y = 3 and 2x + 2y = 6 describe the same line.

A system is **consistent** if it has at least one solution and **inconsistent** otherwise.

The equation 0x + 0y = 0 imposes no restriction. The equation 0x + 0y = 1 is impossible. Neither describes an ordinary line.

In three unknowns, a nondegenerate equation describes a plane. Several planes may meet at a point, line, plane, or not at all. Drawing only two-dimensional examples does not limit the algebra to two dimensions.

## 3.4 Free parameters describe whole families

For x + y = 3, choose y = t. Then x = 3 − t, giving

\[
(x,y)=(3-t,t)=(3,0)+t(-1,1),\qquad t\in\mathbb R.
\]

This is not a list of examples. It describes every solution, because any solution must have x = 3 − y, and every real t produces a valid pair.

### Worked example: three unknowns and one freedom

Consider x + y + z = 4 and y − z = 2. Set z = t, so y = 2 + t and x = 2 − 2t:

\[
(x,y,z)=(2,2,0)+t(-2,1,1).
\]

Substitution verifies both equations. The parameter can be any real number unless practical restrictions narrow it.

### Guided practice

- **3.G2:** Describe every solution of x + 2y = 6 using parameter y = t. Identify any solutions with x,y both nonnegative.

## 3.5 Row and column viewpoints

The system

\[
2x+y=5,\qquad x+3y=5
\]

can be seen as two line conditions, or as one vector equation:

\[
x\begin{pmatrix}2\\1\end{pmatrix}
+y\begin{pmatrix}1\\3\end{pmatrix}
=\begin{pmatrix}5\\5\end{pmatrix}.
\]

The coefficients x,y tell how to combine two column vectors to reach the target. Here x = 2, y = 1.

:::figure column-combination
Twice the first column (2,1), plus once the second column (1,3), reaches the target (5,5).
:::

The **row viewpoint** asks which input satisfies every condition. The **column viewpoint** asks whether the output target can be built from available columns. Both describe exactly the same equations.

## 3.6 Homogeneous systems and superposition

A **homogeneous** system has zero on every right-hand side. The zero vector is always a solution.

If u and v solve a homogeneous linear system, any combination su + tv also solves it. Each equation is additive and respects scaling; its right-hand side remains zero.

For a nonzero target, this unrestricted conclusion generally fails. If u and v each solve x + y = 3, their sum solves x + y = 6, not 3.

However, subtracting any two solutions of the **same** system gives a homogeneous solution. Thus a nonempty solution set is a particular solution plus the homogeneous solution set. Chapters 8–10 explain the structure behind this fact.

## Chapter summary

Linear systems impose simultaneous conditions. Count solutions from consistency and freedom, not equation count alone. Parameters describe whole families, and row conditions and column combinations provide complementary interpretations.

## Independent exercises

### A. Fluency

- **3.01:** Which is linear: x + 2y = 3 or xy = 3?
- **3.02:** Does (1,2) satisfy 3x − y = 1?
- **3.03:** Solve x + y = 5, x − y = 3.
- **3.04:** Solve 2x + y = 7, y = 1.
- **3.05:** Is 0x + 0y = 2 consistent?
- **3.06:** Is 0x + 0y = 0 satisfied by every pair?

### B. Understanding

- **3.07:** Why do two equations in two unknowns not guarantee one solution?
- **3.08:** Explain the role of a free parameter.
- **3.09:** Why is every homogeneous linear system consistent?

### C. Error analysis

- **3.10:** A learner says x + y = 2 and 2x + 2y = 4 are independent restrictions because they are two equations. Correct this.
- **3.11:** A learner adds two solutions of x + y = 3 and claims the sum is another solution. Give a counterexample.

### D. Applications

- **3.12:** Two notebooks and one pen cost 11; one notebook and two pens cost 10. Find the two prices.
- **3.13:** A mixture uses x litres of 10% solution and y litres of 30% solution. Write equations for 10 litres at 20%, assuming volumes add.
- **3.14:** Solve the mixture equations in 3.13.

### E. Transfer and review

- **3.15:** Parameterise x + y = 4.
- **3.16:** Parameterise x + y + z = 0 using y = s and z = t.
- **3.17:** Classify x + y = 1, x + y = 2.
- **3.18:** Write x + 2y = 3, 3x + y = 4 as a column combination.
- **3.19:** Prove that the difference of two solutions to the same linear system solves its homogeneous version.

### F. Optional challenge

- **3.20:** Show x + y = 1, y + z = 1, x + z = 1 has exactly one solution. Explain why three unknowns do not necessarily mean free parameters.

<!-- SOLUTIONS -->

**3.R1** \(\boxed{x=4}\).

**3.R2** **Yes:** 2(2) + 1 = 5.

**3.R3** \(\boxed{3x+3y}\).

**3.G1** Adding gives 2x = 8, so x = 4 and y = 3. Check 4 + 3 = 7, 4 − 3 = 1.

**3.G2** \(\boxed{(x,y)=(6-2t,t)}\). Nonnegativity requires t ≥ 0 and 6 − 2t ≥ 0, so \(\boxed{0\le t\le3}\).

**3.01** Only \(\boxed{x+2y=3}\); xy multiplies unknowns.

**3.02** **Yes:** 3 − 2 = 1.

**3.03** Adding gives x = 4, then y = 1: \(\boxed{(4,1)}\).

**3.04** 2x = 6, so \(\boxed{(3,1)}\).

**3.05** **No:** its left side is always zero.

**3.06** **Yes:** it imposes no restriction.

**3.07** The equations may be redundant or contradictory, as coincident or parallel lines illustrate.

**3.08** It represents a choice not fixed by the equations. Dependent coordinates are then expressed in terms of that choice.

**3.09** All unknowns zero satisfy every zero-right-hand-side equation.

**3.10** The second is twice the first. Both describe the same line, so there are infinitely many solutions.

**3.11** (3,0) and (0,3) are solutions; their sum (3,3) gives 6, not 3.

**3.12** Let n,p be prices. Subtracting the equations gives n − p = 1. With n = p + 1, \(3p+1=10\), so \(\boxed{p=3,n=4}\). Checks: 8 + 3 = 11 and 4 + 6 = 10.

**3.13** \(\boxed{x+y=10,\quad0.1x+0.3y=2}\). The second equation counts litres of solute.

**3.14** Subtract 0.1 times the first equation from the second: 0.2y = 1. Hence \(\boxed{x=y=5}\) litres. This totals 10 litres and 2 litres of solute.

**3.15** \(\boxed{(4-t,t),\ t\in\mathbb R}\).

**3.16** \(\boxed{(-s-t,s,t),\ s,t\in\mathbb R}\).

**3.17** **Inconsistent**, because the same sum cannot equal both numbers.

**3.18** \(\boxed{x(1,3)+y(2,1)=(3,4)}\).

**3.19** In each equation, subtract \(\sum a_jv_j=b\) from \(\sum a_ju_j=b\). The result is \(\sum a_j(u_j-v_j)=0\), exactly the homogeneous condition.

**3.20** From the first two equations x = z. The third gives 2x = 1, hence \(\boxed{x=y=z=1/2}\). These forced values satisfy all equations, proving uniqueness. The constraints can determine all three coordinates.
