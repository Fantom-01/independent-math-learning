# Linear Algebra

**Volume 5 · Mathematics for Independent Learners**

## How to use this book

Linear algebra studies vectors, linear combinations, and transformations that preserve those combinations. It connects simultaneous equations with geometry, data, graphics, optimisation, and algorithms.

We begin with things you can calculate and draw. Only after those examples are familiar do we name the more abstract structures. A vector space is not introduced as an unexplained list of rules; it describes operations you have already used.

### Prerequisites

Use the arithmetic and algebra of Volumes 1–2, coordinates and elementary trigonometry from Volume 3, and the function/proof language of Volume 4. Calculus is not needed.

In particular, be comfortable solving a simple equation, multiplying signed numbers, interpreting a function, and distinguishing a general argument from examples. Each chapter's readiness check identifies the immediate prerequisites.

No programming experience is assumed. Computing examples explain their mathematical model before discussing implementation.

### The route through the book

- **Chapters 1–2:** vectors, lengths, angles, and elementary projection.
- **Chapters 3–4:** systems of equations and elimination.
- **Chapters 5–7:** matrices, transformations, invertibility, and rank.
- **Chapters 8–10:** subspaces, bases, coordinates, kernels, and images.
- **Chapters 11–12:** determinants, eigenvectors, and repeated transformations.
- **Chapters 13–14:** orthogonality, QR, projection, and least squares.
- **Chapters 15–16:** symmetric matrices, quadratic forms, singular values, and approximation.

Applications are woven through the foundations rather than postponed to a final catalogue. They include mixing models, geometric transformations, network updates, data fitting, and compression.

### How to study

Read a worked example with a pencil. Before each next step, ask what operation is being performed and why it preserves the problem. Then attempt guided practice before independent exercises.

For a matrix calculation, check dimensions first. For a solution, substitute into the original equations. For a theorem, check its hypotheses. For a geometric picture, identify which features are exact and which are only an illustration.

Keep both interpretations in view:

- **Calculation:** what numbers or formulas result?
- **Structure:** what does the result say about freedom, information, dimension, or geometry?

Neither interpretation replaces the other. You can calculate a determinant correctly while misunderstanding invertibility, or describe a projection convincingly while projecting onto the wrong space.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return.

For example, **4.R1** is a readiness check, **4.G1** is guided practice, and **4.12** is Independent Exercise 12 of Chapter 4. Multipart questions retain one label.

The contents contain actual PDF page numbers. Bookmarks provide further navigation.

Try a problem before reading its solution. Afterwards, reconstruct the reasoning without copying. Different valid methods are welcome, but an unexplained answer is not equivalent to an explanation.

### Conventions

- Scalars and vector entries are real unless explicitly stated otherwise.
- Vectors are columns. We sometimes write \((x,y)\) inline to save space; it denotes the same coordinate vector, not a change of multiplication convention.
- \(\mathbb R^n\) is the set of real n-coordinate vectors. Coordinate order matters.
- \(A^T\) is the transpose. \(I_n\) is the n-by-n identity matrix; a subscript may be omitted when size is clear.
- \(\mathbf0\) denotes a zero vector and 0 a scalar or zero matrix when the context determines its type.
- Lengths and orthogonality use the standard Euclidean dot product unless a different inner product is explicitly introduced.
- Exact fractions remain exact. Decimal rounding is indicated, not silently treated as equality.
- Eigenvectors are nonzero. A basis for the zero subspace is the empty list.

### Exact mathematics and numerical work

Early calculations use exact arithmetic to expose structure. Later chapters explain why floating-point computation needs scaling, stable algorithms, and sensible tolerances.

A tiny nonzero number is not mathematically zero. A computed zero may reflect rounding. An exact rank theorem does not by itself tell you how to decide numerical rank in noisy data.

### What this volume does—and does not—promise

The book gives a substantial first course in finite-dimensional real linear algebra. It introduces the spectral theorem and singular value decomposition with clear statements, examples, and supporting arguments; it does not claim to prove every existence theorem from first principles.

Advanced numerical linear algebra, infinite-dimensional spaces, a full complex theory, and deeper geometry remain later subjects. You do not need them to understand the central ideas here.

The aim is independent reasoning: know what a calculation means, which conditions justify it, and how to check whether its answer solves the actual problem.


---

# 1. Vectors, Coordinates, and Linear Combinations

**Starting point:** Signed arithmetic, coordinates, and simple algebra.

**Destination:** Add and scale vectors, distinguish positions from displacements, and interpret a linear combination.

## Readiness check

- **1.R1:** Calculate \(-3+7\) and \(2(-4)\).
- **1.R2:** Move from (1,2) to (4,6). What are the horizontal and vertical changes?
- **1.R3:** Solve \(3t=12\).

Review signed arithmetic and coordinates if needed.

## 1.1 A vector has ordered components

A vector in \(\mathbb R^2\) has two real components. We write

\[
\mathbf v=\begin{pmatrix}3\\2\end{pmatrix}.
\]

It can describe a displacement of 3 units right and 2 units up. The same displacement may begin anywhere; translating its arrow does not change the vector.

:::figure vector-displacement
The same displacement (3,2) can be drawn from different starting points. An arrow's location is not an additional vector component.
:::

A **position vector** describes a point relative to a chosen origin. If points P and Q have position vectors p and q, the displacement from P to Q is q − p.

Vectors also represent quantities that are not physical arrows: three inventory counts, four measured features, or a list of model coefficients. The coordinate meanings and units are part of the model.

\(\mathbb R^3\) contains triples; \(\mathbb R^n\) contains n-tuples. The superscript n counts components; it does not raise each entry to a power.

## 1.2 Addition is component by component

For u = (2,−1) and v = (3,4):

\[
\mathbf u+\mathbf v=(2+3,-1+4)=(5,3).
\]

Geometrically, follow u and then v. The resultant displacement goes from the original start to the final endpoint.

:::figure vector-addition
The head-to-tail route (2,−1) followed by (3,4) ends at (5,3). Reversing the order gives the same final displacement.
:::

Addition is commutative and associative because real-number addition is. The zero vector has every component zero and changes nothing when added.

The additive inverse −v reverses every component. Thus v + (−v) = 0.

Only vectors in the same coordinate space can be added in this way. Adding a two-component vector to a three-component vector is not defined.

### Worked example: displacement between points

P = (−1,3), Q = (4,1). Then

\[
\overrightarrow{PQ}=(4-(-1),1-3)=(5,-2).
\]

Check: starting at P and adding (5,−2) reaches Q. Reversing the trip gives (−5,2), not the same displacement.

### Guided practice

- **1.G1:** For u = (−2,3), v = (5,−1), calculate u + v, u − v, and −v.

## 1.3 Scalars change size and possibly direction

A **scalar** is a real number used to multiply a vector:

\[
c(x_1,\ldots,x_n)=(cx_1,\ldots,cx_n).
\]

For v = (3,2), 2v = (6,4), −v = (−3,−2), and 0v = 0.

Positive scaling preserves direction; negative scaling reverses it. Scaling by zero destroys direction: the zero vector has no unique direction.

Division by a nonzero scalar c means multiplication by 1/c. Division by zero is not defined.

Distributivity works in both forms:

\[
c(\mathbf u+\mathbf v)=c\mathbf u+c\mathbf v,\qquad
(a+b)\mathbf v=a\mathbf v+b\mathbf v.
\]

These rules justify collecting vector terms just as in scalar algebra.

## 1.4 Linear combinations build vectors

A **linear combination** of vectors v₁,…,vₖ is

\[
c_1\mathbf v_1+\cdots+c_k\mathbf v_k
\]

for scalars c₁,…,cₖ. Coefficients may be negative, zero, or fractional unless a problem adds restrictions.

### Worked example: two building directions

Let a = (1,0), b = (1,2). Then

\[
3\mathbf a+2\mathbf b=3(1,0)+2(1,2)=(5,4).
\]

To build a requested vector (x,y), solve

\[
s\mathbf a+t\mathbf b=(s+t,2t)=(x,y).
\]

This requires t = y/2 and s = x − y/2. Every plane vector is reachable, with exactly one such coefficient pair. Later chapters explain this as a basis.

If instead both building vectors lie on the same line, scaling and adding them cannot leave that line.

### Guided practice

- **1.G2:** Express (7,6) as sa + tb for a = (1,0), b = (1,2).

## 1.5 Weighted averages are special combinations

The midpoint of position vectors p,q is \((p+q)/2\). More generally,

\[
(1-t)\mathbf p+t\mathbf q
\]

lies on their joining line. For \(0\le t\le1\), it lies on the segment. Outside that interval it continues beyond an endpoint.

The coefficients sum to 1, which makes this an **affine combination** of positions. Not every linear combination is an average.

For example, 2p + 2q has coefficient sum 4 and is not the midpoint. The origin chosen for positions matters to arbitrary linear combinations; displacements are less dependent on that choice.

## 1.6 Coordinate models need interpretation

Suppose inventory vector (5,2,8) records pens, notebooks, and folders. Adding a delivery (3,4,0) gives (8,6,8).

The mathematical vector space permits negative entries and any real scalar. Actual inventory counts might require nonnegative integers. A linear calculation can be valid algebraically while producing an infeasible practical answer.

Keep the mathematical ambient space separate from the application's restrictions.

## Chapter summary

Vectors have ordered components. Add componentwise, scale every component, and subtract positions to find displacement. Linear combinations are general weighted sums; averages and feasible inventories impose extra conditions.

## Independent exercises

### A. Fluency

- **1.01:** Add (3,−2) and (−1,5).
- **1.02:** Calculate (4,1) − (−2,3).
- **1.03:** Calculate −3(2,−4).
- **1.04:** Calculate 2(1,3) + (4,−1).
- **1.05:** Add (1,2,3) and (−1,0,4).
- **1.06:** Find the zero vector in \(\mathbb R^4\).

### B. Understanding

- **1.07:** Why do translated arrows with the same displacement represent the same vector?
- **1.08:** Why is the zero vector's direction not unique?
- **1.09:** Distinguish a general linear combination from an average.

### C. Error analysis

- **1.10:** A learner calculates 2(3,4) as (6,4). Correct it.
- **1.11:** A learner finds the displacement from P to Q as p − q. What trip does that actually describe?

### D. Applications

- **1.12:** Inventory (4,7,2) receives delivery (3,0,5). Find the new inventory.
- **1.13:** Find the displacement from (2,−1) to (−3,4).
- **1.14:** Find the midpoint of (2,4) and (8,0).

### E. Transfer and review

- **1.15:** Express (4,8) as s(1,0) + t(1,2).
- **1.16:** Find t if t(2,3) = (6,9).
- **1.17:** Can (1,1) be a scalar multiple of (1,0)? Explain.
- **1.18:** Evaluate \((1-t)(0,0)+t(4,2)\) at t = 3/2. Is it on the original segment?
- **1.19:** Prove u + (−u) = 0 by components for u in \(\mathbb R^n\).

### F. Optional challenge

- **1.20:** Solve s(1,1) + t(1,−1) = (a,b) for arbitrary real a,b. Explain why the coefficients are unique.



---

# 2. Length, Dot Products, and Angles

**Starting point:** Vectors, square roots, Pythagoras, and elementary cosine.

**Destination:** Calculate lengths and angles, recognise orthogonality, and split a vector into parallel and perpendicular parts.

## Readiness check

- **2.R1:** Calculate \(\sqrt{3^2+4^2}\).
- **2.R2:** Calculate (2,−1) − (−1,3).
- **2.R3:** What is \(\cos90^\circ\)?

Review square roots, coordinates, or right-triangle trigonometry if needed.

## 2.1 Length in any coordinate dimension

The Euclidean **norm**, or length, of v in \(\mathbb R^n\) is

\[
\|\mathbf v\|=\sqrt{v_1^2+\cdots+v_n^2}.
\]

For v = (3,4), the norm is 5. For (1,2,2), it is 3. Repeated use of Pythagoras extends the familiar plane formula to higher dimensions.

Distance between position vectors p and q is \(\|q-p\|\).

Length is nonnegative and zero only for the zero vector. Scaling satisfies \(\|c\mathbf v\|=|c|\|\mathbf v\|\). The absolute value is necessary: a reversed arrow has the same positive length.

### Worked example: a unit direction

A **unit vector** has norm 1. For nonzero v, divide by its norm:

\[
\widehat{\mathbf v}=\frac{\mathbf v}{\|\mathbf v\|}.
\]

For (3,4), this gives (3/5,4/5). Its squared norm is 9/25 + 16/25 = 1.

Normalising the zero vector is undefined because it would divide by zero.

## 2.2 The dot product measures alignment

For vectors in the same \(\mathbb R^n\):

\[
\mathbf u\cdot\mathbf v=u_1v_1+\cdots+u_nv_n.
\]

The result is a scalar, not a vector. The dot product is symmetric, additive in each input, and compatible with scalar multiplication.

Also \(\mathbf v\cdot\mathbf v=\|\mathbf v\|^2\). Do not take a square root when the squared length is what you need.

### Worked example: calculate before interpreting

For u = (1,2), v = (3,−1):

\[
\mathbf u\cdot\mathbf v=1(3)+2(-1)=1.
\]

Their norms are \(\sqrt5,\sqrt{10}\). For nonzero vectors,

\[
\mathbf u\cdot\mathbf v=\|\mathbf u\|\|\mathbf v\|\cos\theta,
\]

where \(0\le\theta\le180^\circ\) is the angle between them. Here \(\cos\theta=1/\sqrt{50}\), so \(\theta\approx81.87^\circ\).

The formula follows by applying the cosine rule to the triangle with sides u,v,u − v and expanding the squared norm of u − v. It is not a new unrelated definition of angle.

### Guided practice

- **2.G1:** Find u · v and the angle between u = (1,0) and v = (1,1).

## 2.3 Orthogonality includes a boundary case

Vectors are **orthogonal** when their dot product is zero. For two nonzero vectors this means a right angle.

For example, (2,1) · (1,−2) = 0.

The zero vector is orthogonal to every vector by this algebraic definition, although its geometric angle is undefined. Use the dot-product criterion rather than forcing an angle onto zero.

For nonzero vectors, a positive dot product means an acute angle, a negative one an obtuse angle.

:::figure dot-signs
With a fixed rightward vector, a positive horizontal component gives a positive dot product; a vertical vector gives zero; a leftward component gives a negative product.
:::

## 2.4 Projection onto one direction

Let u be nonzero. We want the part of v parallel to u. Write that part as cu and require the remainder v − cu to be orthogonal to u:

\[
(\mathbf v-c\mathbf u)\cdot\mathbf u=0.
\]

Expanding gives \(c=(v\cdot u)/(u\cdot u)\). Thus

\[
\operatorname{proj}_{\mathbf u}\mathbf v
=\frac{\mathbf v\cdot\mathbf u}{\mathbf u\cdot\mathbf u}\mathbf u.
\]

The coefficient c is not generally the projected vector's length. If u is unit length, c is the signed component along that unit direction.

### Worked example: project onto a diagonal

For v = (3,1), u = (1,1), the coefficient is 4/2 = 2. The projection is (2,2), and residual v − (2,2) = (1,−1).

Check: the residual dots with u to give zero. Also projection + residual = original.

:::figure projection-line
The projection (2,2) lies on the line spanned by (1,1). The residual from (2,2) to (3,1) is perpendicular to that line.
:::

### Guided practice

- **2.G2:** Project (4,2) onto u = (1,0). Find and check the perpendicular residual.

## 2.5 Length inequalities explain reliable bounds

The **Cauchy–Schwarz inequality** is

\[
|\mathbf u\cdot\mathbf v|\le\|\mathbf u\|\|\mathbf v\|.
\]

For nonzero vectors the angle formula makes this plausible because \(|\cos\theta|\le1\). An algebraic argument avoids dependence on a drawing: with nonzero u, choose \(c=(v\cdot u)/(u\cdot u)\). Expanding \(\|v-cu\|^2\ge0\) gives the inequality after rearrangement. If u = 0, both sides are zero.

Consequently,

\[
\|\mathbf u+\mathbf v\|\le\|\mathbf u\|+\|\mathbf v\|.
\]

This **triangle inequality** follows by squaring, using Cauchy–Schwarz on the cross term, then taking nonnegative square roots. Equality can occur, so a strict less-than sign would be wrong.

## 2.6 Similarity depends on the model

For nonzero vectors, **cosine similarity** is \((u\cdot v)/(\|u\|\|v\|)\). It compares directions while ignoring positive scale.

If coordinates measure unrelated features with incompatible units, the raw dot product may not represent useful similarity. Scaling one feature changes lengths and angles. Choosing units and feature weights is a modelling decision, not a cosmetic preprocessing step.

## Chapter summary

The norm measures length; the dot product produces a scalar alignment measure. Orthogonality is a zero dot product. Projection splits a vector into parallel and perpendicular parts, with nonzero-direction and unit conventions checked explicitly.

## Independent exercises

### A. Fluency

- **2.01:** Find the norm of (6,8).
- **2.02:** Find the norm of (2,−1,2).
- **2.03:** Calculate (2,3) · (4,−1).
- **2.04:** Are (3,1) and (1,−3) orthogonal?
- **2.05:** Normalise (0,−5).
- **2.06:** Find the distance between (1,2) and (4,6).

### B. Understanding

- **2.07:** Why is \(\|c v\|=|c|\|v\|\), not always \(c\|v\|\)?
- **2.08:** Can the zero vector be normalised?
- **2.09:** Distinguish a projection coefficient from a projected vector.

### C. Error analysis

- **2.10:** A learner divides (3,4) by 25 to obtain a unit vector. Correct the denominator.
- **2.11:** A learner uses \((v\cdot u)u\) as the projection onto arbitrary nonzero u. State the missing denominator and when it can be omitted.

### D. Applications

- **2.12:** A displacement is (3,0,4) metres. Find its length and unit direction.
- **2.13:** Find the cosine similarity between (1,1) and (2,2).
- **2.14:** Project (5,−2) onto the horizontal axis and find the residual.

### E. Transfer and review

- **2.15:** Project (3,1) onto (1,1).
- **2.16:** Find the angle between (1,0) and (−1,1).
- **2.17:** Show \(\|u+v\|^2=\|u\|^2+2u\cdot v+\|v\|^2\) by expansion.
- **2.18:** For u = (1,0), v = (0,1), compare \(\|u+v\|\) with \(\|u\|+\|v\|\).
- **2.19:** Give nonzero vectors attaining equality in Cauchy–Schwarz.

### F. Optional challenge

- **2.20:** Prove that the projection of v onto nonzero u is unchanged when u is replaced by au for any nonzero real a.



---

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



---

# 4. Elimination, Pivots, and Free Variables

**Starting point:** Linear systems and equivalent algebraic equations.

**Destination:** Reduce a system systematically, read its full solution set, and distinguish coefficient pivots from an inconsistency in the augmented column.

## Readiness check

- **4.R1:** Solve 2y = 6.
- **4.R2:** If x + y = 4, does multiplying both sides by −2 preserve its solutions?
- **4.R3:** What does 0 = 5 mean for a simultaneous system?

Review equations and Chapter 3 if needed.

## 4.1 An augmented matrix organises equations

For

\[
x+y+z=6,\quad 2x+y+3z=13,\quad x+2y+z=8,
\]

write

\[
\left[\begin{array}{ccc|c}1&1&1&6\\2&1&3&13\\1&2&1&8\end{array}\right].
\]

Each row represents an equation. The vertical bar separates coefficients from the right-hand side. Unknown order x,y,z must remain fixed.

The array is bookkeeping, not a new mathematical problem. Row operations must include the augmented entry.

## 4.2 Three reversible row operations

1. Exchange two rows.
2. Multiply a row by a nonzero scalar.
3. Add a scalar multiple of one row to another row.

Each preserves the solution set because it has a reverse operation. For the third, undo addition by subtracting the same multiple of the unchanged source row.

Multiplying by zero is not allowed: it would discard a condition and cannot be reversed.

Row operations are not arbitrary column operations. Swapping columns without relabelling variables changes what the coordinates mean.

### Worked example: eliminate and substitute back

For the displayed system, use \(R_2\leftarrow R_2-2R_1\) and \(R_3\leftarrow R_3-R_1\):

\[
\left[\begin{array}{ccc|c}1&1&1&6\\0&-1&1&1\\0&1&0&2\end{array}\right].
\]

Now \(R_3\leftarrow R_3+R_2\) gives last row (0,0,1 | 3). Thus z = 3. The second row gives −y + 3 = 1, so y = 2. The first gives x = 1.

Check in the original system: 1 + 2 + 3 = 6; 2 + 2 + 9 = 13; 1 + 4 + 3 = 8.

Each elimination step simplifies later variables without changing the answers.

### Guided practice

- **4.G1:** Reduce x + 2y = 5, 3x + 7y = 17 by subtracting three times the first row from the second. Solve and check.

## 4.3 Echelon and reduced echelon forms

In **row echelon form**:

- Zero rows lie below nonzero rows.
- Each nonzero row's first nonzero entry lies to the right of the one above it.
- Entries below each such leading entry are zero.

A leading nonzero position is a **pivot position**. In **reduced row echelon form** (RREF), each pivot is 1 and is the only nonzero entry in its column.

:::figure pivot-staircase
Pivots step to the right as rows descend. In the coefficient columns, nonpivot columns correspond to free variables when the system is consistent.
:::

Gaussian elimination reaches echelon form; clearing above pivots as well reaches RREF. RREF is unique for a given matrix, though the intermediate row operations need not be.

An echelon form is enough for back substitution. Reduced form makes parameter descriptions easier to read.

## 4.4 Read freedom rather than setting it to zero

### Worked example: a free variable

Suppose reduction gives

\[
\left[\begin{array}{ccc|c}1&0&2&3\\0&1&-1&1\\0&0&0&0\end{array}\right].
\]

Pivots are in x and y columns. The z column is nonpivot, so let z = t. Then x = 3 − 2t and y = 1 + t:

\[
(x,y,z)=(3,1,0)+t(-2,1,1).
\]

Setting t = 0 produces one solution, not all solutions. A free variable is not required to be zero.

A zero row adds no equation. It does not itself mean inconsistency.

### Guided practice

- **4.G2:** Read all solutions from rows \(x+3z=2,\ y-2z=4,\ 0=0\).

## 4.5 Detect inconsistency first

A row

\[
[\,0\quad0\quad0\mid5\,]
\]

means 0 = 5, so no solution exists. In RREF this gives a pivot in the augmented column.

Do not assign parameters and report solutions while ignoring a contradictory row.

For a consistent system, every unknown either has a coefficient-column pivot or is free:

- No free variables: exactly one solution.
- At least one free variable: infinitely many real solutions.

There cannot be exactly two real solutions to a linear system: if u and v are distinct solutions, \(u+t(v-u)\) gives infinitely many as t varies.

## 4.6 Parameters may change pivot structure

Consider

\[
x+y=2,\qquad 2x+ay=b.
\]

Subtracting twice the first row gives \((a-2)y=b-4\).

- If a ≠ 2, divide by a − 2 to obtain one y and one x.
- If a = 2, b = 4, the second row is zero and there are infinitely many solutions.
- If a = 2, b ≠ 4, the second row contradicts zero.

Dividing by a − 2 before splitting cases would lose exactly the interesting boundary cases.

## 4.7 Exact and floating-point elimination

For hand calculations, fractions preserve exactness. Rounding every step may create a false contradiction or hide a genuine dependency.

Numerical implementations often exchange rows to avoid dividing by a very small candidate pivot. This is **pivoting**, not a change to the exact solution set. Later chapters discuss why tiny computed values require care.

## Chapter summary

Use reversible row operations on the whole augmented row. Find pivots, detect contradictions, then parameterise nonpivot variables. Echelon structure—not the number of written equations—reveals the actual freedom.

## Independent exercises

### A. Fluency

- **4.01:** Apply \(R_2\leftarrow R_2-2R_1\) to rows (1,3 | 4), (2,7 | 10).
- **4.02:** Solve the system represented by the rows in 4.01.
- **4.03:** Read x,y from RREF rows (1,0 | 3), (0,1 | −2).
- **4.04:** Interpret (0,0 | 0).
- **4.05:** Interpret (0,0 | 1).
- **4.06:** In coefficient columns x,y,z, pivots are in x,z. Which variable is free?

### B. Understanding

- **4.07:** Why may a row be multiplied only by a nonzero scalar?
- **4.08:** Why must row operations include the right-hand side?
- **4.09:** Why does a consistent real system with a free variable have infinitely many solutions?

### C. Error analysis

- **4.10:** A learner says a zero row means no solutions. Correct the distinction.
- **4.11:** A learner sets every free variable to zero and calls the result the complete solution set. Explain what was omitted.

### D. Applications

- **4.12:** Solve x + y = 10 and 2x + 3y = 26 by elimination.
- **4.13:** Two sensors report x + y = 5 and 2x + 2y = 11. Are the exact reports compatible?
- **4.14:** A parameter model reduces to \((a-1)y=2\). Which value of a needs separate treatment, and what happens then?

### E. Transfer and review

- **4.15:** Parameterise x + 2z = 3, y − z = 1.
- **4.16:** Classify x + y = 2, 2x + ay = b when a = 2.
- **4.17:** Solve x + y = 2, 2x + 3y = 7.
- **4.18:** Give the RREF of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\).
- **4.19:** Explain why exchanging variable columns is not the same as exchanging equation rows.

### F. Optional challenge

- **4.20:** Prove that if a real linear system has two distinct solutions u,v, then every \(u+t(v-u)\) is a solution, and these give infinitely many distinct solutions.



---

# 5. Matrix Arithmetic and Composition

**Starting point:** Vectors, dot products, and coefficient arrays.

**Destination:** Check matrix dimensions, multiply using rows and columns, and explain why order matters.

## Readiness check

- **5.R1:** Calculate (1,2) · (3,4).
- **5.R2:** Calculate 2(3,−1).
- **5.R3:** How many entries are in an array with 2 rows and 3 columns?

Review Chapters 1–2 if needed.

## 5.1 Dimensions tell you what can happen

An m-by-n matrix has m rows and n columns. Entry \(a_{ij}\) lies in row i, column j. In this book matrix entry indices start at 1.

For

\[
A=\begin{pmatrix}1&2&0\\-1&3&4\end{pmatrix},
\]

the dimensions are 2 by 3, \(a_{12}=2\), and \(a_{23}=4\).

Matrices of the same dimensions add entrywise. Scalars multiply every entry. Subtraction is addition of a negative.

An m-by-n zero matrix has every entry zero. Its size matters even when we abbreviate it as 0.

## 5.2 Matrix–vector multiplication combines columns

If A is m by n and x has n entries, Ax has m entries:

\[
A\mathbf x=x_1\mathbf a_1+\cdots+x_n\mathbf a_n,
\]

where \(\mathbf a_j\) is column j of A.

Equivalently, output entry i is the dot product of row i with x. These are the column and row viewpoints of Chapter 3.

### Worked example: a rectangular product

\[
\begin{pmatrix}1&2&0\\-1&3&4\end{pmatrix}
\begin{pmatrix}2\\1\\-1\end{pmatrix}
=\begin{pmatrix}4\\-3\end{pmatrix}.
\]

First output: 1(2) + 2(1) + 0(−1) = 4. Second: −1(2) + 3(1) + 4(−1) = −3.

As columns this is \(2(1,-1)+(2,3)-(0,4)\), the same result.

### Guided practice

- **5.G1:** Multiply \(\begin{pmatrix}2&-1\\0&3\end{pmatrix}(4,2)\). Show a row calculation and a column combination.

## 5.3 Matrix multiplication applies one rule after another

Suppose B takes n-coordinate inputs to k-coordinate outputs, and A takes those k-coordinate outputs to m-coordinate outputs. Their product AB takes n-coordinate inputs to m-coordinate outputs.

\[
(m\times k)(k\times n)\longrightarrow(m\times n).
\]

The inner dimensions must agree. Entry (i,j) of AB is row i of A dotted with column j of B:

\[
(AB)_{ij}=\sum_{\ell=1}^{k}a_{i\ell}b_{\ell j}.
\]

Why this rule? Column j of AB must be A applied to column j of B, so that \(A(Bx)=(AB)x\) for every x.

:::figure matrix-product
One output entry is formed by matching a row of the left matrix with a column of the right matrix. The shared dimension counts paired products.
:::

### Worked example: calculate both orders

Let

\[
A=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
B=\begin{pmatrix}2&0\\0&3\end{pmatrix}.
\]

Then

\[
AB=\begin{pmatrix}2&6\\0&3\end{pmatrix},\qquad
BA=\begin{pmatrix}2&4\\0&3\end{pmatrix}.
\]

Both products exist, but are different. In AB, B acts first.

With rectangular matrices, one order may not even be defined. Dimensions must be checked before any arithmetic.

### Guided practice

- **5.G2:** If A is 2 by 3 and B is 3 by 4, state the dimensions of AB. Is BA defined?

## 5.4 Rules that survive—and rules that do not

Matrix multiplication is associative:

\[
A(BC)=(AB)C
\]

when dimensions fit. It distributes over addition, but is generally **not commutative**.

The n-by-n **identity** \(I_n\) has diagonal entries 1 and all others zero. For m-by-n A:

\[
I_mA=A=AI_n.
\]

A square matrix can be multiplied repeatedly: \(A^2=AA\), with \(A^0=I\).

From AB = AC one cannot generally cancel A. If A maps two different vectors or columns to the same result, information has been lost. Chapter 7 gives the invertibility condition that permits cancellation.

Also AB = 0 need not make either factor zero. For example, diagonal matrices with diagonals (1,0) and (0,1) multiply to zero.

## 5.5 Transpose exchanges rows and columns

The **transpose** \(A^T\) has entry \(a_{ji}\) in position (i,j). A 2-by-3 matrix becomes 3 by 2.

For the first matrix in this chapter,

\[
A^T=\begin{pmatrix}1&-1\\2&3\\0&4\end{pmatrix}.
\]

The key product rule reverses order:

\[
(AB)^T=B^TA^T.
\]

Entry (i,j) on either side is the same sum of paired entries with their row/column roles exchanged. Writing \(A^TB^T\) instead would often have the wrong dimensions.

For column vectors, \(u^Tv\) is their scalar dot product. By contrast, \(uv^T\) is an **outer product**, a matrix. Types and dimensions distinguish them.

## 5.6 Computing conventions are not universal

Some software uses `*` for entrywise multiplication and a different operator for matrix multiplication. A row vector and column vector may also be different array shapes.

This book uses AB for matrix multiplication. Entrywise multiplication, when intended, will be named explicitly. Do not infer a library's behaviour from mathematical notation alone.

## Chapter summary

Dimensions determine valid operations. Matrix multiplication represents composition and combines columns, so its row-by-column rule is purposeful. Preserve factor order, use identities of the correct size, and reverse order when transposing a product.

## Independent exercises

### A. Fluency

- **5.01:** State the dimensions of \(\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}\).
- **5.02:** Add \(\begin{pmatrix}1&2\\3&4\end{pmatrix}\) and \(\begin{pmatrix}2&-1\\0&5\end{pmatrix}\).
- **5.03:** Multiply \(\begin{pmatrix}1&2\\3&4\end{pmatrix}(2,-1)\).
- **5.04:** Transpose \(\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}\).
- **5.05:** Find \(I_2(3,-2)\).
- **5.06:** If A is 4 by 2 and B is 2 by 5, what size is AB?

### B. Understanding

- **5.07:** Why must the inner dimensions agree in a matrix product?
- **5.08:** Why does AB apply B before A?
- **5.09:** Distinguish \(u^Tv\) and \(uv^T\) for n-coordinate columns.

### C. Error analysis

- **5.10:** A learner assumes AB = BA for all square matrices. Use the chapter's A,B to refute it.
- **5.11:** A learner transposes AB as \(A^TB^T\). Give the correct rule.

### D. Applications

- **5.12:** A price row (2,5) multiplies quantity column (3,4). Find total cost.
- **5.13:** A 3-by-2 matrix maps two inputs to how many outputs?
- **5.14:** A program multiplies a 2-by-3 matrix by a 2-component column. Explain the shape error.

### E. Transfer and review

- **5.15:** Square \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\).
- **5.16:** For u = (1,2), v = (3,4), compute \(uv^T\).
- **5.17:** Give two nonzero 2-by-2 matrices whose product is zero.
- **5.18:** Verify \((AB)^T=B^TA^T\) for the chapter's A,B.
- **5.19:** Show \(A(x+y)=Ax+Ay\) using the column-combination definition.

### F. Optional challenge

- **5.20:** Expand \((A+B)^2\) for square matrices of the same size. Under what condition may the middle terms be combined as 2AB?



---

# 6. Linear Transformations and Geometry

**Starting point:** Matrix multiplication, vectors, and functions.

**Destination:** Recognise linearity, build a matrix from transformed coordinate directions, and interpret composition, shear, reflection, and rotation.

## Readiness check

- **6.R1:** Multiply \(\begin{pmatrix}2&0\\0&3\end{pmatrix}(1,2)\).
- **6.R2:** Find the images of (1,0) and (0,1) under T(x,y) = (x + y,y).
- **6.R3:** What does \(g\circ f\) do first?

Review Chapters 1 and 5 if needed.

## 6.1 Linearity preserves combinations

A map \(T:\mathbb R^n\to\mathbb R^m\) is **linear** when

\[
T(u+v)=T(u)+T(v),\qquad T(cu)=cT(u)
\]

for every allowed u,v and real c. Equivalently, it preserves all linear combinations.

Every matrix map T(x) = Ax is linear by distributivity. Conversely, every such finite-coordinate linear map has a matrix, as we will construct.

A linear map sends zero to zero: \(T(0)=T(0\cdot u)=0T(u)=0\).

This is a necessary test, not a sufficient one. The map T(x) = x² fixes zero but is not linear because T(1 + 1) = 4 whereas T(1) + T(1) = 2.

### Worked example: an affine shift is not linear

T(x,y) = (x + 2,y) sends zero to (2,0), so is not linear. It is **affine**, a linear transformation followed by a translation.

In ordinary graphing language “linear function” sometimes includes y = ax + b. In linear algebra, the map x ↦ ax + b is linear only when b = 0.

### Guided practice

- **6.G1:** Which maps are linear: (a) T(x,y) = (2x − y,3y); (b) S(x,y) = (x,y + 1)? Justify.

## 6.2 The images of coordinate directions determine the map

Let e₁ = (1,0), e₂ = (0,1). Since (x,y) = xe₁ + ye₂,

\[
T(x,y)=xT(e_1)+yT(e_2).
\]

Therefore the matrix's columns are T(e₁),T(e₂). In \(\mathbb R^n\), use all n standard coordinate vectors.

### Worked example: construct a shear

If T(e₁) = (1,0) and T(e₂) = (1,1), then

\[
A=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad T(x,y)=(x+y,y).
\]

Horizontal lines remain horizontal; each point shifts horizontally by its height.

:::figure shear-square
A shear sends the unit square to a parallelogram. The transformed coordinate arrows become the columns (1,0) and (1,1).
:::

The origin is fixed. Lengths and right angles generally are not. “Linear” does not mean “rigid”.

## 6.3 Familiar geometric matrices

| Transformation in the plane | Matrix |
|---|---|
| Scale coordinates by a,b | \(\begin{pmatrix}a&0\\0&b\end{pmatrix}\) |
| Reflect in horizontal axis | \(\begin{pmatrix}1&0\\0&-1\end{pmatrix}\) |
| Exchange x and y | \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) |
| Project onto horizontal axis | \(\begin{pmatrix}1&0\\0&0\end{pmatrix}\) |
| Rotate counterclockwise by \(\theta\) | \(\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\) |

The rotation columns are the rotated unit coordinate directions. At \(90^\circ\), the matrix is \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\), taking (x,y) to (−y,x).

Projection loses the vertical component. Reflection reverses one direction but does not lose information.

:::figure rotation-projection
A quarter-turn preserves lengths and retains both coordinates. Projection onto an axis collapses distinct points and cannot be undone.
:::

## 6.4 Composition order changes the geometry

Let S scale the horizontal coordinate by 2 and R rotate counterclockwise by \(90^\circ\).

\[
RS=\begin{pmatrix}0&-1\\2&0\end{pmatrix},\qquad
SR=\begin{pmatrix}0&-2\\1&0\end{pmatrix}.
\]

On (1,0), RS gives (0,2); SR gives (0,1). Scaling before rotation affects a different physical direction from scaling after it.

To describe “first S, then R”, write RS, not SR.

### Guided practice

- **6.G2:** Reflect (2,3) in the horizontal axis, then rotate it counterclockwise by \(90^\circ\). Compare with doing those operations in reverse order.

## 6.5 Images of lines and grids

A line through the origin with direction v consists of tv. Its image is tT(v), another such line if T(v) ≠ 0, or just zero if T(v) = 0.

An arbitrary line p + tv maps to T(p) + tT(v). Thus linear maps send lines to lines **or points**. Saying “always to lines” would miss collapse.

A grid helps show what a matrix does globally, but the proof comes from linearity, not a finite number of drawn lines.

Parallel directions remain parallel or collapse. Lengths, angles, and areas require additional conditions developed later.

## 6.6 Translations with an extra coordinate

Plane translation by (a,b) is not a linear map on \(\mathbb R^2\), but graphics can encode it using homogeneous coordinates:

\[
\begin{pmatrix}1&0&a\\0&1&b\\0&0&1\end{pmatrix}
\begin{pmatrix}x\\y\\1\end{pmatrix}
=\begin{pmatrix}x+a\\y+b\\1\end{pmatrix}.
\]

This is a linear map on the three-coordinate ambient space. The slice with last coordinate 1 represents plane positions and is not itself a vector subspace.

Represent a displacement as (dx,dy,0); the translation terms then disappear, as they should. This separates moving points from changing directions.

## Chapter summary

Linearity preserves combinations and fixes zero, but fixing zero alone is not enough. Columns are images of standard coordinate directions. Matrix products encode ordered composition; collapse, distortion, and translation must not be confused with rigid motion.

## Independent exercises

### A. Fluency

- **6.01:** Find the matrix of T(x,y) = (3x,−y).
- **6.02:** Apply the quarter-turn matrix to (3,−2).
- **6.03:** Reflect (−1,4) in the horizontal axis.
- **6.04:** Project (5,7) onto the horizontal axis.
- **6.05:** Find the matrix with T(e₁) = (2,1), T(e₂) = (−1,3).
- **6.06:** Apply the shear T(x,y) = (x + y,y) to (2,3).

### B. Understanding

- **6.07:** Why does knowing T(e₁),T(e₂) determine a linear plane map?
- **6.08:** Why does fixing zero not prove linearity?
- **6.09:** Why can a line collapse to a point?

### C. Error analysis

- **6.10:** A learner calls T(x,y) = (x + 1,y) linear. Refute it.
- **6.11:** A learner writes AB for “first A, then B”. Correct the order.

### D. Applications

- **6.12:** Write a 3-by-3 homogeneous-coordinate matrix translating by (2,−3).
- **6.13:** Apply that translation to position (4,5,1).
- **6.14:** Apply it to direction (4,5,0). Explain the difference.

### E. Transfer and review

- **6.15:** Find the matrix reflecting across the line y = x.
- **6.16:** Apply a horizontal scale by 2, then a quarter-turn, to (1,1).
- **6.17:** Find the image of the line t(0,1) under horizontal-axis projection.
- **6.18:** Prove a linear map sends p + tv to T(p) + tT(v).
- **6.19:** Give a linear map that changes lengths but preserves the origin.

### F. Optional challenge

- **6.20:** Prove that a linear map is determined by its values on the n standard coordinate vectors of \(\mathbb R^n\).



---

# 7. Inverses, Rank, and Solvability

**Starting point:** Elimination, matrix products, and linear transformations.

**Destination:** Find inverses, recognise information loss, and connect pivots with unique solutions and reachable outputs.

## Readiness check

- **7.R1:** What does an identity matrix do?
- **7.R2:** Can horizontal-axis projection recover an original point's vertical coordinate?
- **7.R3:** Solve 2x + y = 5, y = 1.

Review Chapters 4–6 if needed.

## 7.1 An inverse undoes the whole map

For a square n-by-n matrix A, an **inverse** B satisfies

\[
BA=AB=I_n.
\]

It is written \(A^{-1}\). An invertible matrix is also called **nonsingular**; a noninvertible square matrix is **singular**.

An inverse is not the entrywise reciprocal. Zero entries do not automatically prevent inversion, and nonzero entries do not guarantee it.

If Ax = b and A is invertible, multiplying on the left by \(A^{-1}\) gives \(x=A^{-1}b\). Every b has exactly one solution.

Uniqueness of the inverse follows from associativity: if B and C are inverses, \(B=B(AC)=(BA)C=C\).

## 7.2 Find an inverse by solving all coordinate targets

Column j of an inverse must solve \(Ax=e_j\). Solve all these systems together by reducing

\[
[\,A\mid I\,]\longrightarrow[\,I\mid A^{-1}\,].
\]

The same row operations act on every target column.

### Worked example: eliminate on both halves

For \(A=\begin{pmatrix}1&2\\1&3\end{pmatrix}\), start with

\[
\left[\begin{array}{cc|cc}1&2&1&0\\1&3&0&1\end{array}\right].
\]

Subtract row 1 from row 2, then subtract twice the new row 2 from row 1:

\[
\left[\begin{array}{cc|cc}1&0&3&-2\\0&1&-1&1\end{array}\right].
\]

Thus \(A^{-1}=\begin{pmatrix}3&-2\\-1&1\end{pmatrix}\). Multiplication in either order gives I. For b = (5,7), the inverse gives x = (1,2); substitution confirms Ax = b.

### Guided practice

- **7.G1:** Find the inverse of \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\), and verify the product is I.

## 7.3 The two-by-two formula

For \(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\), direct multiplication gives

\[
A\begin{pmatrix}d&-b\\-c&a\end{pmatrix}=(ad-bc)I.
\]

If ad − bc ≠ 0, divide by that scalar:

\[
A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.
\]

If ad − bc = 0, elimination cannot provide two pivots, so A is singular. Chapter 11 develops the determinant that appears here.

This formula is for 2 by 2 matrices. Reversing arbitrary diagonal entries of a larger matrix is not a general inversion method.

## 7.4 Rank counts independent pivot information

The **rank** of A is the number of pivots in its row echelon form. Later we show this equals the dimension of its column space.

For m-by-n A, rank is at most \(\min(m,n)\).

- A pivot in every column means no free variables in Ax = 0.
- A pivot in every row means every target b is reachable.
- For square A, either property requires n pivots, so they occur together.

For a square n-by-n matrix, the following are equivalent:

1. A is invertible.
2. Its RREF is I.
3. Its rank is n.
4. Ax = 0 has only the zero solution.
5. Ax = b has exactly one solution for every b.

Elimination explains the links: a missing column pivot gives a nonzero homogeneous solution; a missing row pivot permits a contradictory target. Full pivots permit the inverse construction.

:::figure rank-collapse
An invertible plane map retains two independent directions. A rank-one map sends all outputs onto one line, so different inputs can share an output.
:::

## 7.5 Rectangular matrices separate injective from onto

A 3-by-2 matrix of rank 2 has a pivot in every column: different inputs give different outputs. But not every three-coordinate target is reachable.

A 2-by-3 matrix of rank 2 reaches every plane target, but its three-coordinate inputs include free-variable ambiguity.

For example,

\[
A=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}
\]

embeds (x,y) as (x,y,0). It has a left inverse \(L=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}\), with LA = I₂. Yet AL is a 3-by-3 projection, not I₃.

A one-sided inverse is not a two-sided inverse. Throughout this book an unqualified matrix inverse means the square, two-sided one.

### Guided practice

- **7.G2:** For \(B=\begin{pmatrix}1&0&1\\0&1&0\end{pmatrix}\), find the rank, decide whether every plane target is reached, and describe all solutions of Bx = 0.

## 7.6 Inverse identities preserve factor order

For invertible square A,B,

\[
(AB)^{-1}=B^{-1}A^{-1}.
\]

Undo A first, then B, reversing the forward composition. Verify by multiplying and grouping adjacent inverse pairs.

Also \((A^T)^{-1}=(A^{-1})^T\), by transposing AA⁻¹ = I and A⁻¹A = I.

Do not write A⁻¹b as b/A without an explicit convention; matrices do not have a general commutative division operation.

## 7.7 Solve systems without explicitly forming the inverse

The inverse is conceptually important, but elimination or a matrix factorisation usually solves Ax = b more efficiently and reliably than computing A⁻¹ first.

Near-singular data can cause sensitivity even when an exact inverse exists. Exact invertibility answers whether a unique answer exists, not whether that answer is stable under measurement error.

## Chapter summary

An inverse is a two-sided undoing map, not an entrywise reciprocal. Pivots connect rank, uniqueness, and reachability. Rectangular matrices separate the last two properties, and numerical stability requires more than exact invertibility.

## Independent exercises

### A. Fluency

- **7.01:** Invert \(\begin{pmatrix}2&0\\0&4\end{pmatrix}\).
- **7.02:** Invert \(\begin{pmatrix}1&2\\0&1\end{pmatrix}\).
- **7.03:** Find the rank of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\).
- **7.04:** Find the rank of \(I_3\).
- **7.05:** Is the 2-by-2 zero matrix invertible?
- **7.06:** What is the largest possible rank of a 3-by-5 matrix?

### B. Understanding

- **7.07:** Why is a projection losing a coordinate not invertible?
- **7.08:** Why does Ax = b have at most one solution when A has a pivot in every column?
- **7.09:** Why can a tall matrix be injective but not onto?

### C. Error analysis

- **7.10:** A learner inverts a matrix by reciprocating its entries. Refute this using the chapter's shear.
- **7.11:** A learner writes \((AB)^{-1}=A^{-1}B^{-1}\). Correct the order.

### D. Applications

- **7.12:** Undo T(x,y) = (2x,3y) on output (8,−6).
- **7.13:** An exact model has rank 1 but two input coordinates. Can its output uniquely recover every input?
- **7.14:** For A embedding (x,y) as (x,y,0), is (1,2,3) reachable?

### E. Transfer and review

- **7.15:** Invert \(\begin{pmatrix}1&2\\1&3\end{pmatrix}\).
- **7.16:** Solve Ax = (5,7) for the matrix in 7.15.
- **7.17:** If a square 4-by-4 matrix has rank 3, how many free variables does Ax = 0 have?
- **7.18:** Find all solutions of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}x=0\).
- **7.19:** Prove that an invertible matrix has zero kernel, meaning Ax = 0 implies x = 0.

### F. Optional challenge

- **7.20:** Prove the inverse is unique using associativity and identity matrices.



---

# 8. Span, Subspaces, and Vector Spaces

**Starting point:** Linear combinations, homogeneous systems, and matrix maps.

**Destination:** Describe all combinations of available vectors, test subspaces, and recognise vectors beyond coordinate arrows.

## Readiness check

- **8.R1:** Calculate 2(1,0) − 3(0,1).
- **8.R2:** Does the line y = 2x contain the origin?
- **8.R3:** Why does every homogeneous system have the zero solution?

Review Chapters 1, 3, and 6 if needed.

## 8.1 Span is the set of all available combinations

The **span** of v₁,…,vₖ is

\[
\operatorname{span}\{v_1,\ldots,v_k\}
=\{c_1v_1+\cdots+c_kv_k:c_j\in\mathbb R\}.
\]

It is a set, not one particular sum. Coefficients are unrestricted real numbers.

One nonzero vector spans a line through the origin. Two nonparallel plane vectors span the whole plane. Adding a vector already in the span does not enlarge it.

### Worked example: redundant generators

The vectors (1,2) and (2,4) span just the line y = 2x:

\[
s(1,2)+t(2,4)=(s+2t)(1,2).
\]

Every combination lies on the line, and every line vector r(1,2) is obtained with s = r,t = 0.

Showing both containments identifies the whole span, not just part of it.

### Guided practice

- **8.G1:** Determine whether (3,6) and (3,5) belong to the span of (1,2).

## 8.2 A subspace is closed under the vector operations

A subset W of \(\mathbb R^n\) is a **subspace** if:

1. It contains zero.
2. If u,v belong to W, then u + v belongs to W.
3. If u belongs to W and c is real, then cu belongs to W.

The last two properties are closure under addition and scalar multiplication. They ensure every linear combination of members remains in W.

The zero subspace \(\{0\}\) and the whole \(\mathbb R^n\) are valid boundary cases.

To refute a subspace claim, one failed requirement is enough. To prove it, cover all requirements for arbitrary members, not just some examples.

:::figure subspace-affine
A line through the origin is closed under real scaling. A parallel line displaced from the origin is not a subspace, even though it has the same geometric direction.
:::

### Worked example: a plane through the origin

Let \(W=\{(x,y,z):x+y-z=0\}\).

Zero satisfies the equation. If u and v satisfy it, adding their equations shows u + v does too. Multiplying the equation for u by any real c shows cu also satisfies it. Thus W is a subspace.

This argument extends to every homogeneous linear system.

### Worked example: a tempting nonexample

The first quadrant \(\{(x,y):x\ge0,y\ge0\}\) contains zero and is closed under addition. But −1 times (1,0) leaves it. It is not a real vector subspace.

Nonnegative combinations model useful practical sets, but subspace closure requires **all** real scalars.

## 8.3 Every span is a subspace

Zero is obtained using all coefficients zero. Adding two combinations adds their corresponding coefficients. Scaling a combination scales those coefficients. All results remain combinations of the same generators.

Furthermore, the span is the smallest subspace containing the generators: any such subspace must contain all their linear combinations.

The span of an empty list is defined as \(\{0\}\), since the empty vector sum is zero.

## 8.4 Column spaces and null spaces

For m-by-n A:

- The **column space**, \(\operatorname{Col}(A)\), is the span of its columns, a subspace of \(\mathbb R^m\).
- The **null space**, \(\operatorname{Null}(A)\), is \(\{x\in\mathbb R^n:Ax=0\}\).

The first contains reachable outputs; the second contains input directions mapped to zero. They generally live in different coordinate spaces.

### Worked example: two different ambient spaces

Let \(A=\begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}\).

Its columns (1,0),(2,0),(0,1) span \(\mathbb R^2\). Its homogeneous equations are x₁ + 2x₂ = 0 and x₃ = 0, so

\[
\operatorname{Null}(A)=\operatorname{span}\{(-2,1,0)\}\subseteq\mathbb R^3.
\]

The null space is not “all zero columns”; its elements are input vectors, not selected matrix columns.

### Guided practice

- **8.G2:** For \(A=\begin{pmatrix}1&1\\2&2\end{pmatrix}\), describe its column space and null space.

## 8.5 Intersections behave better than unions

If U and W are subspaces of the same vector space, their intersection is a subspace: zero lies in both, and both closure properties hold in each set.

Their union usually is not. The horizontal and vertical axes are each subspaces, but their union contains (1,0),(0,1) without containing their sum (1,1).

The **sum** \(U+W=\{u+w:u\in U,w\in W\}\) is a subspace. It is different from the union. For the two axes, the sum is the entire plane.

## 8.6 Vector spaces need not be arrows

A **real vector space** is a collection with addition and real scalar multiplication obeying the familiar rules: addition is associative and commutative, has a zero and additive inverses; scalar multiplication respects products, the scalar 1, and both distributive laws.

These rules allow the same reasoning even when the objects are not coordinate columns.

For example, \(P_2\), the real polynomials of degree at most 2 **including the zero polynomial**, is a vector space under ordinary addition and scaling. The polynomial a + bx + cx² can be represented by coefficient vector (a,b,c).

The set of polynomials of **exactly** degree 2 is not a subspace: it excludes zero and can lose its leading term under addition.

Likewise, real 2-by-2 matrices form a vector space under entrywise addition and scaling. Matrix multiplication is extra structure, not required by the vector-space definition.

## Chapter summary

Span collects all linear combinations. Subspaces retain zero and both closure properties. Column and null spaces encode reachable outputs and lost input directions. Vector-space reasoning also applies to polynomials and matrices when their operations satisfy the same rules.

## Independent exercises

### A. Fluency

- **8.01:** Describe the span of (1,0).
- **8.02:** Is (4,8) in the span of (1,2)?
- **8.03:** Is (4,7) in that span?
- **8.04:** Is the line y = 3x a subspace of \(\mathbb R^2\)?
- **8.05:** Is y = 3x + 1 a subspace?
- **8.06:** Find the null space of \(\begin{pmatrix}1&0\\0&0\end{pmatrix}\).

### B. Understanding

- **8.07:** Why is every span a subspace?
- **8.08:** Why is containing zero necessary but not enough?
- **8.09:** In which ambient spaces do the column and null spaces of a 4-by-3 matrix lie?

### C. Error analysis

- **8.10:** A learner calls the first quadrant a subspace because it is closed under addition. Identify the missing condition.
- **8.11:** A learner identifies the null space with zero columns of a matrix. Explain the type error.

### D. Applications

- **8.12:** Available moves are arbitrary real multiples of (1,1) and (2,2). Can their combinations reach (3,4)?
- **8.13:** Why is a nonnegative-inventory set generally not a real subspace?
- **8.14:** Encode polynomial 2 − 3x + 5x² as a coefficient vector in the order 1,x,x².

### E. Transfer and review

- **8.15:** Find the column space of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\).
- **8.16:** Find its null space.
- **8.17:** Prove the intersection of two subspaces is a subspace.
- **8.18:** Give two subspaces whose union is not a subspace.
- **8.19:** Explain why polynomials of exactly degree 2 do not form a subspace.

### F. Optional challenge

- **8.20:** Prove the set of symmetric real 2-by-2 matrices is a subspace of the space of all real 2-by-2 matrices.



---

# 9. Independence, Bases, and Coordinates

**Starting point:** Span, subspaces, and elimination.

**Destination:** Separate essential directions from redundancy, find bases, and change coordinate descriptions without changing the vector.

## Readiness check

- **9.R1:** Is (2,4) a multiple of (1,2)?
- **9.R2:** Solve s(1,0) + t(0,1) = (3,−2).
- **9.R3:** How many pivots does \(I_3\) have?

Review Chapters 4 and 8 if needed.

## 9.1 Independence rules out nontrivial cancellation

Vectors v₁,…,vₖ are **linearly independent** if

\[
c_1v_1+\cdots+c_kv_k=0
\]

forces every coefficient to be zero. Otherwise they are **dependent**.

“Nontrivial” refers to the coefficients, not the vector result: the result is zero in both cases.

For (1,2),(2,4), coefficients 2 and −1 cancel, so the list is dependent. Two nonparallel plane vectors are independent.

A list containing zero is dependent: assign coefficient 1 to that zero vector and 0 elsewhere. A single nonzero vector is independent.

The empty list is independent by convention and spans \(\{0\}\).

### Worked example: test columns by solving

For v₁ = (1,0,1), v₂ = (0,1,1), v₃ = (1,1,2), observe v₁ + v₂ − v₃ = 0. They are dependent.

Without an obvious relationship, put the vectors into columns of A and solve Ac = 0. Free variables mean a nonzero relation exists.

### Guided practice

- **9.G1:** Are (1,1) and (1,−1) independent? Solve the zero-combination equations.

## 9.2 A basis gives exactly one description

A **basis** of W is an independent list that spans W. Its **dimension** is the number of vectors in a basis.

Every vector has a unique combination in a basis:

- Spanning gives at least one coefficient list.
- If two lists represented the same vector, subtracting would give a zero combination. Independence forces all coefficient differences to be zero.

Conversely, uniqueness of every representation implies independence.

:::figure basis-directions
Two nonparallel directions build every plane vector uniquely. Two parallel directions give redundant descriptions and do not span the plane.
:::

All bases of a finite-dimensional space have the same length. The key reason is the **replacement principle**: inserting a new independent direction into a spanning list allows a generator with nonzero coefficient to be replaced; repeating shows an independent list cannot be longer than a spanning list.

Thus in \(\mathbb R^n\), more than n vectors are dependent, and fewer than n cannot span the whole space.

## 9.3 Find column-space bases using original columns

Reduce A and identify its pivot **column indices**. The corresponding columns of the **original A** form a basis for its column space.

Row operations preserve all linear relationships among columns because they apply the same invertible operation to every column. But they can change the column space as an actual subset of the output coordinates.

### Worked example: avoid the transformed-column trap

For \(A=\begin{pmatrix}1&2\\2&4\end{pmatrix}\), the RREF is \(\begin{pmatrix}1&2\\0&0\end{pmatrix}\). Column 1 is pivot.

A basis for the original column space is \(\{(1,2)\}\), not \(\{(1,0)\}\). The latter spans the RREF's column space, a different line.

The number of selected basis vectors equals the pivot count, connecting rank with column-space dimension.

For a null-space basis, parameterise Ax = 0 and collect the coefficient vector for each free variable. Each parameter controls a distinct free coordinate, ensuring independence.

### Guided practice

- **9.G2:** Find bases for the column and null spaces of \(A=\begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}\). State both dimensions.

## 9.4 Nonstandard coordinates describe the same vector

Let \(\mathcal B=(b_1,b_2)\), where b₁ = (1,0), b₂ = (1,2). The basis-coordinate column \([v]_{\mathcal B}\) records coefficients, not standard components.

For v = (5,4), Chapter 1 gave v = 3b₁ + 2b₂. Therefore

\[
[v]_{\mathcal B}=\begin{pmatrix}3\\2\end{pmatrix},
\qquad
v=P[v]_{\mathcal B},\quad
P=\begin{pmatrix}1&1\\0&2\end{pmatrix}.
\]

Hence \([v]_{\mathcal B}=P^{-1}v\).

:::figure basis-coordinates
The vector (5,4) has standard coordinates (5,4) and basis coordinates (3,2) in the directions (1,0),(1,2). The vector itself has not moved.
:::

Coordinate change and physical transformation can use the same matrix algebra but mean different things. Always say what each column represents.

## 9.5 Bases for polynomial and matrix spaces

For \(P_2\), the ordered list (1,x,x²) is a basis: every polynomial a + bx + cx² has exactly those coefficients. Thus \(\dim P_2=3\), not 2.

For symmetric 2-by-2 matrices, every element is

\[
\begin{pmatrix}a&b\\b&c\end{pmatrix}
=a\begin{pmatrix}1&0\\0&0\end{pmatrix}
+b\begin{pmatrix}0&1\\1&0\end{pmatrix}
+c\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\]

The displayed generators are independent, so this space has dimension 3 despite having four entry positions.

Dimension counts independent freedom, not the number of symbols in a display.

## Chapter summary

Independence eliminates redundant descriptions. A basis combines independence and spanning, yielding unique coordinates. Use original pivot columns for column-space bases, parameter vectors for null spaces, and distinguish changed coordinates from changed vectors.

## Independent exercises

### A. Fluency

- **9.01:** Are (1,0),(0,1) independent?
- **9.02:** Are (1,2),(3,6) independent?
- **9.03:** Is a list containing the zero vector independent?
- **9.04:** State the dimension of \(\mathbb R^4\).
- **9.05:** State the dimension of \(P_2\).
- **9.06:** What is a basis for the zero subspace?

### B. Understanding

- **9.07:** Why do basis representations have unique coefficients?
- **9.08:** Can four vectors in \(\mathbb R^3\) be independent?
- **9.09:** Why can RREF columns fail to span the original column space?

### C. Error analysis

- **9.10:** A learner takes (1,0) as a column-space basis of \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\) after reduction. Correct it.
- **9.11:** A learner says every spanning list is a basis. Give a counterexample.

### D. Applications

- **9.12:** Find coordinates of (7,6) in the basis ((1,0),(1,2)).
- **9.13:** Convert basis coordinates (−1,3) in that basis into standard coordinates.
- **9.14:** Encode 4 + 2x − x² in basis (1,x,x²).

### E. Transfer and review

- **9.15:** Find a basis for the span of (1,1),(2,2),(0,1).
- **9.16:** Find a null-space basis of \(\begin{pmatrix}1&2&3\end{pmatrix}\).
- **9.17:** Are (1,0,1),(0,1,1),(1,1,2) independent? Give a relation.
- **9.18:** State the dimension of symmetric real 2-by-2 matrices.
- **9.19:** Explain why adding a vector already in a span does not increase dimension.

### F. Optional challenge

- **9.20:** Prove any independent list of n vectors in \(\mathbb R^n\) is a basis, using elimination.



---

# 10. Linear Maps, Kernels, and Dimension

**Starting point:** Linear transformations, bases, rank, and subspaces.

**Destination:** Describe a linear map independently of coordinates, prove rank–nullity, and interpret solution sets as a particular answer plus lost directions.

## Readiness check

- **10.R1:** What are the two requirements for a basis?
- **10.R2:** What is the null space of a matrix?
- **10.R3:** How many free variables does a rank-2 matrix with 5 columns have?

Review Chapters 7–9 if needed.

## 10.1 Kernel and image name the structural sets

For a linear map T: V → W:

- Its **kernel** is \(\ker T=\{v:T(v)=0\}\).
- Its **image** is \(\operatorname{im}T=\{T(v):v\in V\}\).

Both are subspaces of their respective spaces. Kernel closure follows from T(au + bv) = aT(u) + bT(v) = 0. Image closure follows by writing aT(u) + bT(v) = T(au + bv).

For T(x) = Ax in standard coordinates, these are Null(A) and Col(A).

The map is **injective** exactly when its kernel is {0}. If T(u) = T(v), then T(u − v) = 0; a zero kernel forces u = v. Conversely, injectivity allows only zero to share zero's image.

It is **surjective onto W** exactly when its image is W. Stating the target space remains essential.

## 10.2 Rank–nullity accounts for every input freedom

For finite-dimensional V,

\[
\dim V=\dim\ker T+\dim\operatorname{im}T.
\]

The image dimension is the map's **rank**; kernel dimension is its **nullity**.

### Why the formula holds

Take a basis \(k_1,\ldots,k_s\) of the kernel and extend it to a basis of V:

\[
k_1,\ldots,k_s,v_1,\ldots,v_r.
\]

The images T(v₁),…,T(vᵣ) span the image because the kernel-basis terms contribute zero to every mapped combination.

They are independent: if \(\sum c_jT(v_j)=0\), then \(\sum c_jv_j\) belongs to the kernel and can be written as a combination of the k's. Independence of the full input basis forces all c's to zero.

Thus the image has basis length r, the kernel has basis length s, and the input basis has length r + s.

This is the proof behind “number of columns = pivots + free variables”.

:::figure rank-nullity
Five input dimensions can split into two invisible kernel directions and three independent output directions. Rank–nullity counts input freedom, not the entire codomain.
:::

### Guided practice

- **10.G1:** A linear map \(\mathbb R^5\to\mathbb R^4\) has rank 3. Find its nullity and decide whether it is injective or onto its stated codomain.

## 10.3 Whole solution sets are translated kernels

If T(p) = b, then

\[
T(x)=b\quad\Longleftrightarrow\quad x=p+k
\text{ for some }k\in\ker T.
\]

Indeed, T(x − p) = b − b = 0. Conversely T(p + k) = b + 0.

The solution set is an **affine subspace**, a translated kernel. It is a vector subspace only if it includes zero, equivalently b = 0 for a reachable target.

### Worked example

For T(x,y,z) = (x + z,y), the kernel is \(\operatorname{span}\{(-1,0,1)\}\). Target (4,2) has particular solution p = (4,2,0). All solutions are

\[
(4,2,0)+t(-1,0,1).
\]

Their outputs agree because movement in the kernel is invisible to T.

## 10.4 Abstract maps still have coordinate matrices

Choose input basis \(\mathcal B=(b_1,\ldots,b_n)\) and output basis \(\mathcal C\). Column j of the matrix M is \([T(b_j)]_{\mathcal C}\). Then

\[
[T(v)]_{\mathcal C}=M[v]_{\mathcal B}.
\]

The matrix depends on the chosen bases; kernel dimension, image dimension, and injectivity do not.

### Worked example: evaluating a polynomial

Let \(T:P_2\to\mathbb R^2\) send p to (p(0),p(1)).

For input basis (1,x,x²), the basis images are (1,1),(0,1),(0,1). Thus

\[
M=\begin{pmatrix}1&0&0\\1&1&1\end{pmatrix}.
\]

Its rank is 2 and nullity 1. The kernel polynomials have a = 0 and b + c = 0, so are multiples of x² − x.

Different polynomials can agree at two sample points. Two measurements cannot identify all three coefficient freedoms.

### Guided practice

- **10.G2:** Find the matrix of T(a + bx) = (a,a + b) in input basis (1,x) and standard output coordinates. Is it invertible?

## 10.5 Similarity changes coordinates, not the map

For T: \(\mathbb R^n\to\mathbb R^n\) with standard matrix A, use the same new basis for input and output. If P contains that basis's vectors as columns, then

\[
[T]_{\mathcal B}=P^{-1}AP.
\]

Read right to left: P converts basis coordinates to standard coordinates; A acts; P⁻¹ converts the result back.

Matrices related this way are **similar**. The rule is not PAP⁻¹ for this convention.

Later, an eigenvector basis will make the new matrix diagonal, exposing independent update directions.

## 10.6 Row space and the four fundamental subspaces

The **row space** Row(A) is the span of the rows, treated as vectors in the input space \(\mathbb R^n\). Reversible row operations preserve this span: every new row combines old rows, and the reverse operations recover the old ones.

The nonzero rows of an echelon form are independent because their leading positions step to the right. They therefore form a row-space basis. There are r of them, so row-space dimension equals column-space dimension r.

This contrasts with column spaces: row operations preserve the row space itself, but only the dependency relationships among columns. Use reduced nonzero rows for a row-space basis, and original pivot columns for a column-space basis.

There are four associated spaces for m-by-n A of rank r:

| Space | Ambient space | Dimension |
|---|---|---|
| Row(A) | \(\mathbb R^n\) | r |
| Null(A) | \(\mathbb R^n\) | n − r |
| Col(A) | \(\mathbb R^m\) | r |
| Null(Aᵀ), the left null space | \(\mathbb R^m\) | m − r |

The equation Ax = 0 says x is perpendicular to every row, so Null(A) is exactly the orthogonal complement of Row(A). Likewise, Aᵀy = 0 says y is perpendicular to every column. Chapter 13 develops orthogonal complements further.

### Worked example: separate the two ambient spaces

For \(A=\begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}\), the row space has basis (1,2,0),(0,0,1) in \(\mathbb R^3\). Its perpendicular null direction is (−2,1,0).

The columns span all of \(\mathbb R^2\), leaving only the zero vector perpendicular to them. Thus the left null space is \(\{0\}\). The dimensions are respectively 2,1,2,0.

The same rank r appears in both ambient spaces, but their dimensions and missing directions need not match.

:::figure four-spaces
For this rank-two map, the three-dimensional input has a two-dimensional row space and a one-dimensional null space. The two-dimensional output is entirely reachable; its left null space has dimension zero.
:::

## 10.7 Limits of dimension counting

Rank–nullity applies to linear maps on finite-dimensional spaces here. It does not say any collection of nonlinear measurements loses exactly “input count minus output count” in the same sense.

Even for linear data, exact rank can be unstable under tiny changes. A nearly dependent collection may be mathematically independent but practically difficult to distinguish.

Dimension gives a structural constraint; noise and numerical precision require additional analysis.

## Chapter summary

Kernel measures invisible input directions; image measures reachable outputs. Rank–nullity accounts for all input dimensions. Solution families are translated kernels, and coordinate matrices represent maps relative to explicitly chosen bases.

## Independent exercises

### A. Fluency

- **10.01:** A map from \(\mathbb R^6\) has rank 4. Find its nullity.
- **10.02:** Find the kernel of T(x,y) = (x,0).
- **10.03:** Find its image in \(\mathbb R^2\).
- **10.04:** Is that T injective?
- **10.05:** Is it onto \(\mathbb R^2\)?
- **10.06:** If a map \(\mathbb R^3\to\mathbb R^3\) has zero nullity, find its rank.

### B. Understanding

- **10.07:** Why is zero kernel equivalent to injectivity?
- **10.08:** Why can rank be smaller than the codomain dimension?
- **10.09:** What changes, and what stays intrinsic, when bases change?

### C. Error analysis

- **10.10:** A learner says rank + nullity equals the number of rows of every matrix. Correct it.
- **10.11:** A learner calls the solution set of x + y = 1 a subspace. Refute this and give the correct description.

### D. Applications

- **10.12:** A 4-by-7 measurement matrix has rank 4. How many independent input freedoms are invisible? Find its row-space and left-null-space dimensions as well.
- **10.13:** Give two different polynomials in \(P_2\) agreeing at 0 and 1.
- **10.14:** For T(x,y,z) = (x + z,y), find all inputs producing (2,−1).

### E. Transfer and review

- **10.15:** Find the matrix of p ↦ (p(0),p(1)) on \(P_2\) in basis (1,x,x²).
- **10.16:** Give a basis for that map's kernel.
- **10.17:** State the coordinate-change formula for a square map when P contains the new basis columns.
- **10.18:** Prove the image of a linear map is a subspace.
- **10.19:** Can a linear map \(\mathbb R^4\to\mathbb R^2\) be injective? Justify.

### F. Optional challenge

- **10.20:** If S and T are composable linear maps, prove \(\operatorname{rank}(S\circ T)\le\operatorname{rank}(T)\).



---

# 11. Determinants, Area, and Orientation

**Starting point:** Square matrices, elimination, and plane geometry.

**Destination:** Calculate small determinants, track row-operation effects, and interpret zero and sign correctly.

## Readiness check

- **11.R1:** Calculate 3(4) − 2(5).
- **11.R2:** Find the area of a rectangle with sides 2 and 5.
- **11.R3:** What does a rank-one plane map do to independent directions?

Review arithmetic and rank if needed.

## 11.1 A scalar measures signed area scaling

For \(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\), define

\[
\det A=ad-bc.
\]

The columns (a,c),(b,d) are the images of the coordinate unit directions. Their parallelogram has area \(|ad-bc|\).

One geometric derivation takes the base vector u = (a,c) and a perpendicular vector (−c,a) of the same length. The signed perpendicular component of v = (b,d), multiplied by base length, gives ad − bc. The zero-base case gives area zero directly.

:::figure determinant-area
The shaded parallelogram generated by (2,0) and (1,3) has area 6. Its matrix determinant is 6, retaining the standard orientation.
:::

A positive determinant preserves orientation; a negative one reverses it. Zero means collapse to lower dimension.

Orientation describes the ordered directions, not just the shape. Swapping the columns reverses sign without changing absolute area.

### Worked example: area and inverse condition

For \(A=\begin{pmatrix}2&1\\1&3\end{pmatrix}\), determinant = 6 − 1 = 5. A unit area becomes area 5, and A is invertible.

For \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\), determinant = 0. Its columns are parallel and the unit square collapses onto a line.

### Guided practice

- **11.G1:** Find determinant and area scaling for \(\begin{pmatrix}-2&0\\0&3\end{pmatrix}\). Does it reverse orientation?

## 11.2 Three dimensions and cofactor expansion

For a 3-by-3 matrix, expansion along the first row gives

\[
\det\begin{pmatrix}a&b&c\\d&e&f\\g&h&i\end{pmatrix}
=a(ei-fh)-b(di-fg)+c(dh-eg).
\]

Each 2-by-2 determinant is a **minor**, formed by deleting the chosen entry's row and column. The signs alternate +,−,+.

### Worked example: exploit zeros

\[
A=\begin{pmatrix}1&2&0\\0&3&1\\0&0&4\end{pmatrix}.
\]

Expanding down the first column leaves just \(1\det\begin{pmatrix}3&1\\0&4\end{pmatrix}=12\).

In three dimensions \(|\det A|\) is volume scaling. In higher dimensions it is the corresponding n-dimensional volume scaling; we need not draw that volume to calculate it.

For general square matrices, cofactor expansion recursively defines the determinant. The sign for entry (i,j) is \((-1)^{i+j}\), and expansion may use any row or column. For a 1-by-1 matrix [a], the determinant is a.

Cofactor expansion is useful for small sparse examples. It is usually not an efficient numerical algorithm for large dense matrices.

## 11.3 Row operations change determinants predictably

| Operation | Effect on determinant |
|---|---|
| Swap two rows | Multiply by −1 |
| Multiply one row by c | Multiply by c |
| Add a multiple of a different row | No change |

The corresponding column statements also hold.

The determinant is linear in **each individual row** while the other rows stay fixed, and vanishes when two rows agree. These properties explain the table: row addition creates an extra term with repeated rows, which is zero.

The determinant is not linear in the whole matrix: \(\det(A+B)\) is generally not \(\det A+\det B\).

For a triangular matrix, its determinant is the product of diagonal entries. Elimination therefore computes a determinant, provided swaps and row scalings are tracked.

### Worked example: row reduction without losing factors

\[
A=\begin{pmatrix}2&1&0\\4&3&1\\0&2&1\end{pmatrix}.
\]

Subtract twice row 1 from row 2 to get (0,1,1). Subtract twice that row from row 3 to get (0,0,−1). Only row additions were used, so

\[
\det A=2(1)(-1)=-2.
\]

If instead you first divided row 1 by 2, you would need to restore that factor when recovering the original determinant.

### Guided practice

- **11.G2:** A matrix reduces to upper triangular diagonal (2,3,4) using one row swap and row additions only. Find its original determinant.

## 11.4 Structural identities

For square matrices of matching size:

\[
\det(AB)=\det A\det B,\qquad \det(A^T)=\det A.
\]

The first matches composing volume scalings, including orientation. Algebraically these identities follow from the determinant's alternating multilinearity; we state their general form here without a full derivation.

Also \(\det I=1\). Thus for invertible A,

\[
\det(A^{-1})=\frac1{\det A}.
\]

Most importantly:

\[
A\text{ invertible}\quad\Longleftrightarrow\quad\det A\ne0.
\]

Elimination explains this: n pivots give a nonzero triangular diagonal product; a missing pivot gives a zero row. Reversible row operations cannot turn zero determinant into nonzero determinant.

If A is n by n, scaling the **whole matrix** by c scales all n rows:

\[
\det(cA)=c^n\det A.
\]

Do not use just c unless n = 1 or some special values make the results coincide.

## 11.5 A determinant is not a complete description

Matrices diag(100,0.01) and I₂ both have determinant 1. The first greatly stretches one direction and compresses another; the identity does neither.

A determinant records a product of directional scalings, not each one separately. A small determinant can also reflect harmless overall unit scaling. It is not a scale-independent condition-number test.

For numerical rank and sensitivity, singular values in Chapter 16 offer more precise information.

## Chapter summary

Determinants describe signed volume scaling and test exact square invertibility. Track row effects, distinguish whole-matrix scaling from one-row scaling, and do not treat a determinant as a summary of all geometric distortion.

## Independent exercises

### A. Fluency

- **11.01:** Find \(\det\begin{pmatrix}3&1\\2&4\end{pmatrix}\).
- **11.02:** Find \(\det\begin{pmatrix}1&2\\2&4\end{pmatrix}\).
- **11.03:** Find the determinant of diag(2,3,5).
- **11.04:** What is \(\det I_4\)?
- **11.05:** If det A = 7, what happens after swapping two rows?
- **11.06:** If det A = 7, what happens after multiplying one row by 3?

### B. Understanding

- **11.07:** Why does zero determinant signal dimension collapse?
- **11.08:** Distinguish determinant from area scaling.
- **11.09:** Why does adding a row multiple leave the determinant unchanged?

### C. Error analysis

- **11.10:** A learner says det(2A) = 2 det A for a general 3-by-3 A. Correct the factor.
- **11.11:** A learner concludes determinant 1 means every length is preserved. Give a counterexample.

### D. Applications

- **11.12:** A plane map has determinant −3. What happens to a region of area 5, and to orientation?
- **11.13:** A 3D diagonal scaling has factors 2,3,4. Find the volume factor.
- **11.14:** If det A = 2 and det B = −5, find det(AB).

### E. Transfer and review

- **11.15:** If det A = −4, find det(A⁻¹).
- **11.16:** Find the determinant of \(\begin{pmatrix}1&2&0\\0&3&1\\0&0&4\end{pmatrix}\).
- **11.17:** A row-addition-only reduction yields diagonal (2,1,−1). Find the original determinant.
- **11.18:** Refute det(A + B) = det A + det B using A = B = I₂.
- **11.19:** Explain why a matrix with two equal rows has determinant zero.

### F. Optional challenge

- **11.20:** For a 2-by-2 A with det A = 5, compute det(−A) and explain why negating the whole matrix does not reverse plane orientation.



---

# 12. Eigenvectors and Repeated Transformations

**Starting point:** Matrices, determinants, bases, and powers.

**Destination:** Find simple eigenpairs, diagonalise when possible, and interpret long-term updates without assuming every matrix has a real eigenbasis.

## Readiness check

- **12.R1:** Multiply diag(2,3) by (1,0).
- **12.R2:** Solve \((2-\lambda)(3-\lambda)=0\).
- **12.R3:** What does \(P^{-1}AP\) represent when P contains a new basis?

Review Chapters 9–11 if needed.

## 12.1 Directions that remain on their own line

An **eigenvector** v of a square matrix A is a nonzero vector satisfying

\[
Av=\lambda v.
\]

The scalar \(\lambda\) is its **eigenvalue**. A stretches, shrinks, reverses, or annihilates that direction without mixing in a new direction.

Zero is excluded because A0 = λ0 for every λ and would reveal nothing. The eigenvalue itself may be zero.

For diag(2,−1), e₁ has eigenvalue 2 and e₂ has eigenvalue −1. Every nonzero multiple of an eigenvector has the same eigenvalue.

:::figure eigen-directions
Along one eigenvector, the map doubles vectors. Along another, it reverses them. A general vector combines these different behaviours.
:::

## 12.2 Find eigenvalues, then eigenspaces

Rewrite Av = λv as

\[
(A-\lambda I)v=0.
\]

A nonzero solution exists exactly when

\[
\det(A-\lambda I)=0.
\]

This is the **characteristic equation**. For each eigenvalue, solve the homogeneous system to find the eigenspace, then exclude zero when naming individual eigenvectors.

### Worked example: two independent eigendirections

Let \(A=\begin{pmatrix}2&1\\0&3\end{pmatrix}\). Its characteristic determinant is (2 − λ)(3 − λ), so eigenvalues are 2 and 3.

- For λ = 2, the equations force y = 0. Eigenspace: span{(1,0)}.
- For λ = 3, −x + y = 0. Eigenspace: span{(1,1)}.

Check: A(1,0) = 2(1,0), and A(1,1) = (3,3).

### Guided practice

- **12.G1:** Find eigenvalues and eigenspaces of \(\begin{pmatrix}3&0\\0&1\end{pmatrix}\).

## 12.3 An eigenbasis diagonalises the update

Put independent eigenvectors into columns of P, with corresponding eigenvalues in diagonal D. Then

\[
AP=PD,\qquad A=PDP^{-1}.
\]

In that eigenvector basis the matrix is D. Repeated updates become

\[
A^k=PD^kP^{-1}\qquad(k\ge0).
\]

The adjacent P⁻¹P factors cancel in the product; matrix powers do not require repeatedly multiplying a dense A.

For the worked example,

\[
P=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\quad D=\begin{pmatrix}2&0\\0&3\end{pmatrix},
\quad A^k=\begin{pmatrix}2^k&3^k-2^k\\0&3^k\end{pmatrix}.
\]

The k = 0 case gives I, a useful boundary check.

Eigenvectors associated with distinct eigenvalues are independent. For two vectors, if v₂ = cv₁ with c ≠ 0, applying A would force their eigenvalues equal. The general distinct-eigenvalue statement follows by a similar elimination argument on a shortest nontrivial relation.

## 12.4 Repetition is not enough

For \(J=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), the only eigenvalue is 1, repeated twice in its characteristic polynomial. But (J − I)v = 0 forces y = 0, giving only one independent eigenvector.

J is not diagonalizable. In fact

\[
J^k=\begin{pmatrix}1&k\\0&1\end{pmatrix},
\]

which shows growth despite every eigenvalue being 1.

Repeated eigenvalues do not automatically prevent diagonalization either: I has one repeated eigenvalue but every nonzero vector is an eigenvector.

The criterion is having n independent eigenvectors for an n-by-n matrix.

### Guided practice

- **12.G2:** Is \(\begin{pmatrix}2&0\\0&2\end{pmatrix}\) diagonalizable? Give an eigenbasis and compare with J.

## 12.5 Real maps may need complex eigenvalues

A \(90^\circ\) plane rotation has characteristic equation λ² + 1 = 0. There are no real roots, and no nonzero real direction maps to a scalar multiple of itself.

Over complex numbers the roots are i and −i. A full complex eigenvalue theory is beyond this volume, but the boundary matters: a real matrix need not have even one real eigenvector.

Symmetric real matrices behave better, as Chapter 15 explains.

## 12.6 A two-state mixing model

Let x = (x₁,x₂) contain nonnegative proportions summing to 1. Each update moves some mass between two states:

\[
M=\begin{pmatrix}0.8&0.3\\0.2&0.7\end{pmatrix},\qquad x_{\text{new}}=Mx.
\]

Columns sum to 1 and entries are nonnegative, so total mass and nonnegativity are preserved. This is a column-stochastic transition matrix; other conventions use row vectors instead.

The vector s = (0.6,0.4) satisfies Ms = s, an eigenvector with eigenvalue 1. It is a **stationary distribution**.

The difference direction d = (1,−1) satisfies Md = 0.5d. Every total-one initial vector can be written s + td, so

\[
M^kx=s+t(0.5)^kd\longrightarrow s.
\]

:::figure mixing-decay
The stationary component stays fixed while deviations in direction (1,−1) halve each update. Starting from (1,0), the first-state proportion approaches 0.6.
:::

This explicit decomposition proves convergence for this model. It does not establish that every stochastic matrix converges: exchanging the two states each step can oscillate forever.

## Chapter summary

Eigenvectors expose invariant directions. An eigenbasis makes repeated updates diagonal, but repeated eigenvalues and complex roots require care. Long-term claims must consider the actual decomposition and assumptions, not just a list of eigenvalues.

## Independent exercises

### A. Fluency

- **12.01:** Find eigenvalues of diag(4,−2).
- **12.02:** Is (1,1) an eigenvector of diag(2,3)?
- **12.03:** Find the eigenspace for eigenvalue 0 of diag(1,0).
- **12.04:** Is the zero vector an eigenvector?
- **12.05:** Find \(D^3\) for D = diag(2,3).
- **12.06:** Find eigenvalues of \(\begin{pmatrix}2&5\\0&4\end{pmatrix}\).

### B. Understanding

- **12.07:** Why must eigenvectors be nonzero?
- **12.08:** What makes an n-by-n matrix diagonalizable?
- **12.09:** Why does a quarter-turn have no real eigenvectors?

### C. Error analysis

- **12.10:** A learner says a repeated eigenvalue always prevents diagonalization. Refute this.
- **12.11:** A learner says J is diagonalizable because its characteristic polynomial has two roots counting repetition. Identify the missing requirement.

### D. Applications

- **12.12:** For the mixing matrix M, verify that (0.6,0.4) is stationary.
- **12.13:** Starting from (1,0), compute one update under M.
- **12.14:** From that start, find the first-state proportion after k updates.

### E. Transfer and review

- **12.15:** Find eigenvectors for eigenvalues 2 and 3 of \(\begin{pmatrix}2&1\\0&3\end{pmatrix}\).
- **12.16:** Use the chapter's formula to find its square.
- **12.17:** Find \(J^4\).
- **12.18:** Give a stochastic matrix that swaps two states and does not converge from (1,0).
- **12.19:** Prove that a nonzero scalar multiple of an eigenvector has the same eigenvalue.

### F. Optional challenge

- **12.20:** Prove that an eigenvalue of A is zero exactly when A is singular.



---

# 13. Orthonormal Bases and Orthogonal Projection

**Starting point:** Dot products, subspaces, bases, and transpose.

**Destination:** Build perpendicular unit directions, project onto a subspace, and factor an independent-column matrix as QR.

## Readiness check

- **13.R1:** Are (1,1) and (1,−1) orthogonal?
- **13.R2:** Normalise (3,0).
- **13.R3:** What is the projection of (2,5) onto the horizontal axis?

Review Chapter 2 if needed.

## 13.1 Orthonormal means two things

A list is **orthogonal** if distinct vectors have dot product zero. It is **orthonormal** if, additionally, every vector has norm 1.

Nonzero orthogonal vectors are automatically independent: dot a zero combination with vᵢ. Every other term vanishes, leaving \(c_i\|v_i\|^2=0\), hence cᵢ = 0.

If q₁,…,qᵣ form an orthonormal basis for W and v belongs to W, then its coefficients are simply

\[
v=\sum_{j=1}^r(q_j^Tv)q_j.
\]

To see this, dot its basis representation with each qᵢ. Orthogonality removes the cross terms and unit length removes the denominator.

## 13.2 Project onto several directions

For any v in the ambient space, define

\[
p=\sum_{j=1}^r(q_j^Tv)q_j,\qquad e=v-p.
\]

Then p is in W and e is orthogonal to every qⱼ, hence to every vector of W.

The set of all vectors orthogonal to W is its **orthogonal complement**, \(W^\perp\). We have split v into a component in W and one in \(W^\perp\).

### Worked example: a plane in three dimensions

Let q₁ = (1,1,0)/√2 and q₂ = (0,0,1). These form an orthonormal basis of W = {(a,a,b)}.

For v = (3,1,2), the coefficients are 4/√2 and 2. Thus

\[
p=(2,2,2),\qquad e=(1,-1,0).
\]

The residual is perpendicular to both basis vectors. Projection + residual recovers v.

:::figure subspace-projection
The residual joins the projected point to the original vector and is perpendicular to the target subspace. The diagram illustrates the decomposition; exact coordinates are checked algebraically.
:::

### Guided practice

- **13.G1:** Project (2,−1,4) onto the xy-plane using e₁,e₂. Find the orthogonal residual.

## 13.3 Why the projection is the closest point

For any other w in W,

\[
v-w=(v-p)+(p-w).
\]

The two terms are orthogonal, so

\[
\|v-w\|^2=\|v-p\|^2+\|p-w\|^2\ge\|v-p\|^2.
\]

Equality holds only when w = p. This proves unique closest-point projection, not merely a convenient decomposition.

The relevant distance is Euclidean. Other error criteria can give different best approximations.

## 13.4 Projection matrices

Put orthonormal qⱼ into columns of an n-by-r matrix Q. Then \(Q^TQ=I_r\), and

\[
p=QQ^Tv,\qquad P=QQ^T.
\]

P is symmetric and **idempotent**: P² = P. Projecting a second time changes nothing.

If r < n, QQᵀ is not Iₙ. QᵀQ = I does not permit reversing the factors.

For the line span{(1,1)},

\[
P=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]

If Q is square and orthonormal, it is an **orthogonal matrix** and Q⁻¹ = Qᵀ. Such a map preserves dot products and lengths:

\[
(Qu)^T(Qv)=u^TQ^TQv=u^Tv.
\]

Reflections as well as rotations are orthogonal; determinant need not be +1.

## 13.5 Gram–Schmidt removes old directions

Given independent a₁,…,aᵣ, build an orthonormal list:

1. Set u₁ = a₁ and q₁ = u₁/‖u₁‖.
2. From a₂ subtract its projection onto q₁, then normalise.
3. From each new aⱼ subtract projections onto all earlier q's, then normalise the residual.

In symbols:

\[
u_j=a_j-\sum_{i<j}(q_i^Ta_j)q_i,\qquad
q_j=u_j/\|u_j\|.
\]

Each residual is perpendicular to the earlier directions. Independence ensures it is nonzero in exact arithmetic; otherwise the new input was already in their span.

### Worked example

Take a₁ = (1,1), a₂ = (1,0). First q₁ = (1,1)/√2. Subtracting the projection of a₂ gives

\[
u_2=(1,0)-(1/2,1/2)=(1/2,-1/2).
\]

Normalise to q₂ = (1,−1)/√2. The new basis spans the same plane but makes coordinates easier to calculate.

:::figure gram-schmidt
Subtract the component of the second vector along the first. The remainder supplies a new perpendicular direction; normalisation changes its length, not its span.
:::

### Guided practice

- **13.G2:** Apply Gram–Schmidt to a₁ = (1,0), a₂ = (1,2).

## 13.6 QR records the same construction

For A with independent columns, Gram–Schmidt gives

\[
A=QR,
\]

where Q has orthonormal columns and R is square upper triangular with nonzero diagonal. In this convention each diagonal entry is the positive residual norm.

For the worked example,

\[
Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
R=\begin{pmatrix}\sqrt2&1/\sqrt2\\0&1/\sqrt2\end{pmatrix}.
\]

Column j of A is expressed using q₁,…,qⱼ, which explains the upper triangular shape. Also R = QᵀA.

QR is useful for least squares. In floating-point software, Householder reflections or modified Gram–Schmidt are generally preferable to the simplest classical implementation; near dependence can spoil computed orthogonality.

## Chapter summary

Orthonormal bases turn coefficients into dot products. Projection is a unique closest-point decomposition. Gram–Schmidt constructs perpendicular directions, while QR records their coefficients and supports stable solving methods.

## Independent exercises

### A. Fluency

- **13.01:** Normalise (1,1).
- **13.02:** Is ((1,0),(0,2)) orthonormal?
- **13.03:** Project (3,4,5) onto the xy-plane.
- **13.04:** Find its residual.
- **13.05:** For q = (1,0), compute \(qq^T\).
- **13.06:** What is P² when P is an orthogonal projection?

### B. Understanding

- **13.07:** Why are nonzero orthogonal vectors independent?
- **13.08:** Why does QᵀQ = I not generally imply QQᵀ = I?
- **13.09:** Why is the projection the closest point in its subspace?

### C. Error analysis

- **13.10:** A learner calls (2,0),(0,3) orthonormal. Correct the terminology.
- **13.11:** Gram–Schmidt produces a zero residual. A learner divides by its norm. Explain the mistake and what zero means.

### D. Applications

- **13.12:** Project (5,1) onto the line span{(1,1)}.
- **13.13:** Find the distance from (5,1) to that line.
- **13.14:** Does reflection in the horizontal axis preserve lengths? Is it orthogonal?

### E. Transfer and review

- **13.15:** Apply Gram–Schmidt to (1,1),(1,0).
- **13.16:** Find a basis of the orthogonal complement of span{(1,1)} in the plane.
- **13.17:** Verify P² = P for \(P=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}\).
- **13.18:** Prove Qᵀ is the inverse of a square orthogonal Q.
- **13.19:** In a thin QR factorisation of a 5-by-3 independent-column matrix, state Q and R dimensions.

### F. Optional challenge

- **13.20:** Prove \(\ker P=W^\perp\) for orthogonal projection P onto W.



---

# 14. Least Squares and Data Fitting

**Starting point:** Systems, orthogonal projection, transpose, and QR.

**Destination:** Find the best Euclidean fit to an inconsistent linear model and distinguish unique fitted outputs from unique coefficients.

## Readiness check

- **14.R1:** Can one number equal both 1 and 3?
- **14.R2:** What characterises the residual of an orthogonal projection?
- **14.R3:** What shape is AᵀA for m-by-n A?

Review Chapters 5 and 13 if needed.

## 14.1 An inconsistent system can still have a best fit

Measurements often do not satisfy an exact model. Instead of solving Ax = b exactly, **least squares** minimises

\[
\|Ax-b\|^2=\sum_i((Ax)_i-b_i)^2.
\]

This penalises squared output errors, not coefficient size. A different objective may produce a different answer.

Every Ax lies in Col(A), so the problem is to find the closest reachable output to b. Chapter 13 proves that this is its orthogonal projection p.

The fitted output p is unique. Coefficients x producing it may not be.

:::figure least-squares-residual
The residual b − Ax points perpendicular to the column space at the closest reachable output. A nonzero residual signals an imperfect fit, not necessarily a failed computation.
:::

## 14.2 Derive the normal equations without calculus

At a best fit \(\widehat x\), the residual r = b − A\(\widehat x\) must be perpendicular to every column of A:

\[
A^T(b-A\widehat x)=0.
\]

Therefore

\[
A^TA\widehat x=A^Tb.
\]

These are the **normal equations**; “normal” here refers to perpendicularity.

They are sufficient as well as necessary: an orthogonal residual gives the Pythagorean closest-point argument.

If A has independent columns, AᵀA is invertible. Indeed,

\[
z^TA^TAz=\|Az\|^2,
\]

which is positive for nonzero z when the kernel is zero. Thus AᵀAz = 0 forces z = 0.

This proves uniqueness of coefficients in the full-column-rank case.

## 14.3 A constant fit gives the arithmetic mean

### Worked example: fit one number to three measurements

For measurements 1,2,6, model every output as c:

\[
A=\begin{pmatrix}1\\1\\1\end{pmatrix},\qquad b=\begin{pmatrix}1\\2\\6\end{pmatrix}.
\]

The normal equation is 3c = 9, so c = 3.

The fitted output is (3,3,3); residual b − Ac = (−2,−1,3), whose entries sum to zero. The squared error is 4 + 1 + 9 = 14.

For n ≥ 1 equally weighted measurements, the same calculation gives \(c=(b_1+\cdots+b_n)/n\).

### Guided practice

- **14.G1:** Find the constant least-squares fit to 2,4,9. Give residuals and their sum.

## 14.4 Fit a line using a design matrix

For observations \((t_i,y_i)\), model \(y_i\approx a+bt_i\). The unknown vector is x = (a,b), not the measurement coordinate t.

The **design matrix** has row (1,tᵢ). For points (0,1),(1,2),(2,2):

\[
A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix},
\qquad y=\begin{pmatrix}1\\2\\2\end{pmatrix}.
\]

Then

\[
A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix},
\qquad A^Ty=\begin{pmatrix}5\\6\end{pmatrix}.
\]

The equations are 3a + 3b = 5 and 3a + 5b = 6. Subtraction gives b = 1/2, then a = 7/6.

Fitted values are (7/6,5/3,13/6). Residuals are (−1/6,1/3,−1/6), with squared error 1/6.

Check Aᵀr = 0: residuals sum to zero, and their t-weighted sum is 1/3 − 2/6 = 0. They need not be individually zero.

:::figure fitted-line
The line y = 7/6 + t/2 minimises squared vertical residuals for the three observations. It does not minimise perpendicular distances to a freely oriented line.
:::

The model is linear in unknown coefficients a,b. A polynomial model a + bt + ct² is also linear in those coefficients even though its graph is curved.

### Guided practice

- **14.G2:** Fit y ≈ a + bt to (0,1),(1,3),(2,5). Do the residuals vanish?

## 14.5 Rank deficiency preserves output uniqueness

Suppose the model is y ≈ c₁ + c₂ at every observation. Its two identical columns are dependent. Only the sum c₁ + c₂ is identified.

For measurements 1 and 3, the best fitted output is (2,2). Every coefficient pair satisfying c₁ + c₂ = 2 produces it.

AᵀA is singular, but a least-squares fit still exists. The coefficient solution set is a particular minimiser plus Null(A).

Chapter 16 gives a principled way to choose the minimum-length coefficient vector among these possibilities.

## 14.6 QR avoids forming AᵀA

For independent-column A = QR, the projection is QQᵀb. Since Ax = QRx, the best fit satisfies

\[
R\widehat x=Q^Tb.
\]

Solve this upper triangular system by back substitution.

In exact arithmetic this agrees with the normal equations. In floating-point computation, explicitly forming AᵀA can magnify conditioning problems; QR is generally a better default for full-rank least squares.

Do not interpret the formula \((A^TA)^{-1}A^Tb\) as a recommendation to compute a matrix inverse explicitly.

## 14.7 A mathematical optimum is not model validation

Squared error gives large residuals strong influence. Outliers, unequal uncertainty, inappropriate units, or a wrong functional model can make the best least-squares fit misleading.

Weighted least squares changes the objective to \(\sum_iw_ir_i^2\) with positive weights. It can be implemented by multiplying row i and its target by \(\sqrt{w_i}\).

Weights require justification. An excellent training fit also does not guarantee good predictions outside the observed range.

## Chapter summary

Least squares projects a target onto reachable outputs. Orthogonal residuals yield the normal equations; full column rank gives unique coefficients. QR computes the same fit without explicitly forming the normal matrix, and modelling choices remain essential.

## Independent exercises

### A. Fluency

- **14.01:** Find the constant least-squares fit to 1,3.
- **14.02:** Find it for 2,4,6.
- **14.03:** For the fit c = 2 to 1,3, find residuals and squared error.
- **14.04:** If A is 5 by 2, what sizes are AᵀA and Aᵀb?
- **14.05:** Write the design row for a + bt at t = 4.
- **14.06:** What equation does an optimal residual satisfy with Aᵀ?

### B. Understanding

- **14.07:** Why is the fitted output unique even if coefficients are not?
- **14.08:** Why do independent columns make AᵀA invertible?
- **14.09:** Why is fitting a quadratic polynomial still linear in its coefficients?

### C. Error analysis

- **14.10:** A learner concludes a nonzero residual means least squares failed. Correct this.
- **14.11:** A learner inverts AᵀA despite dependent columns. What is wrong?

### D. Applications

- **14.12:** Fit a constant to 3,6,9,10.
- **14.13:** Write the design matrix for a + bt at t = −1,0,1.
- **14.14:** Fit a line to (0,2),(1,4),(2,6).

### E. Transfer and review

- **14.15:** Find the chapter's line fit for (0,1),(1,2),(2,2).
- **14.16:** Verify its residuals are orthogonal to both design columns.
- **14.17:** A model uses identical columns (1,1) and (1,1), with target (1,3). Describe all least-squares coefficients.
- **14.18:** If A = QR has independent columns, state the triangular system for the least-squares coefficients.
- **14.19:** Explain how to implement positive weights wᵢ by row scaling.

### F. Optional challenge

- **14.20:** Prove that if r = b − A\(\widehat x\) satisfies Aᵀr = 0, then \(\widehat x\) minimises squared error.



---

# 15. Symmetric Matrices and Quadratic Forms

**Starting point:** Eigenvectors, orthogonality, and matrix products.

**Destination:** Use orthogonal diagonalization, classify quadratic forms, and connect eigen-directions with data variation.

## Readiness check

- **15.R1:** Transpose \(\begin{pmatrix}2&1\\1&3\end{pmatrix}\).
- **15.R2:** Find the dot product of (1,1) and (1,−1).
- **15.R3:** Expand \((x+y)^2\).

Review Chapters 12–13 if needed.

## 15.1 Symmetry produces a stronger eigenvalue theory

A real square matrix is **symmetric** if Aᵀ = A. Its entries mirror across the diagonal.

The real **spectral theorem** states:

> Every real symmetric n-by-n matrix has an orthonormal basis of real eigenvectors. Equivalently, \(A=Q\Lambda Q^T\), where Q is orthogonal and Λ is real diagonal.

This holds even with repeated eigenvalues. It is stronger than the generic diagonalization criterion: symmetry guarantees the required basis exists.

**Proof status:** We use the full finite-dimensional existence theorem without proving it here. Its usual proofs need a careful argument about extrema on a sphere or an equivalent deeper result. We do prove the orthogonality calculation below and verify our concrete examples directly.

If Au = λu and Av = μv for symmetric A, then

\[
\lambda u^Tv=(Au)^Tv=u^TA^Tv=u^TAv=\mu u^Tv.
\]

For λ ≠ μ this forces uᵀv = 0. Thus distinct eigenspaces are perpendicular. Within a repeated eigenspace, choose an orthonormal basis.

### Worked example: rotate to independent directions

Let \(A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\). The characteristic equation is (2 − λ)² − 1 = 0, so λ = 3,1.

Corresponding orthonormal eigenvectors are

\[
q_1=\frac1{\sqrt2}(1,1),\qquad
q_2=\frac1{\sqrt2}(1,-1).
\]

Putting them into Q gives \(Q^TAQ=\operatorname{diag}(3,1)\), or \(A=Q\operatorname{diag}(3,1)Q^T\).

The diagonal basis separates stretching along two perpendicular directions.

### Guided practice

- **15.G1:** Find an orthonormal eigenbasis of \(\begin{pmatrix}4&0\\0&-2\end{pmatrix}\), and write Q,Λ.

## 15.2 Quadratic forms encode squared-direction costs

A **quadratic form** is

\[
q(x)=x^TAx.
\]

For symmetric 2-by-2 A,

\[
q(x,y)=a_{11}x^2+2a_{12}xy+a_{22}y^2.
\]

The factor 2 matters because off-diagonal contributions occur twice.

The expression 2x² + 2xy + 2y² corresponds to the worked-example matrix, not to off-diagonal entries 2.

Any real square matrix produces the same quadratic form as its symmetric part \((A+A^T)/2\). Indeed xᵀAx is a scalar, equal to its transpose xᵀAᵀx; average the two expressions.

## 15.3 Eigen-coordinates remove cross terms

Set x = Qz in the spectral decomposition. Then

\[
x^TAx=z^T\Lambda z=\sum_i\lambda_i z_i^2.
\]

For the worked example,

\[
z_1=(x+y)/\sqrt2,\quad z_2=(x-y)/\sqrt2,
\qquad q=3z_1^2+z_2^2.
\]

The level set q = 1 is an ellipse with principal-axis radii \(1/\sqrt3\) and 1.

:::figure quadratic-ellipse
The ellipse 2x² + 2xy + 2y² = 1 is aligned with the perpendicular eigen-directions (1,1) and (1,−1), not the original coordinate axes.
:::

A diagonal form makes geometric features visible that cross terms hide.

## 15.4 Positive, negative, semidefinite, or indefinite

For symmetric A:

- **Positive definite:** xᵀAx > 0 for every nonzero x.
- **Positive semidefinite:** xᵀAx ≥ 0 for every x.
- **Negative definite/semidefinite:** the corresponding reversed inequalities.
- **Indefinite:** the form takes both positive and negative values.

The spectral theorem makes the classification exact:

- All eigenvalues positive ⇔ positive definite.
- All eigenvalues nonnegative ⇔ positive semidefinite.
- Both positive and negative eigenvalues ⇔ indefinite.

Positive semidefinite includes positive definite under these definitions. A zero eigenvalue in a semidefinite form gives a nonzero direction of zero cost.

### Worked example: determinant alone is insufficient

diag(−1,−1) has determinant +1, but xᵀAx is negative for nonzero x. A positive determinant does not imply positive definiteness.

For symmetric 2-by-2 \(A=\begin{pmatrix}a&b\\b&d\end{pmatrix}\), a convenient criterion is a > 0 and ad − b² > 0. Completing the square gives

\[
ax^2+2bxy+dy^2
=a(x+by/a)^2+\frac{ad-b^2}{a}y^2.
\]

Both coefficients are positive exactly under the stated conditions.

### Guided practice

- **15.G2:** Classify diag(2,0) and diag(2,−1). Give vectors demonstrating any zero or negative values.

## 15.5 AᵀA is always positive semidefinite

For any real rectangular A,

\[
x^TA^TAx=\|Ax\|^2\ge0.
\]

It is positive definite exactly when A has independent columns. This connects least-squares uniqueness with quadratic-form geometry.

For an objective \(\|Ax-b\|^2\), expanding gives

\[
x^TA^TAx-2x^TA^Tb+b^Tb.
\]

The first term describes curvature in coefficient directions. A kernel direction contributes no change to the fit; a nearly invisible direction can make coefficients sensitive.

No differentiation is required for these identities or the projection proof of least squares.

## 15.6 Data directions without a statistics prerequisite

Place observations in rows of a data matrix X. Subtract each column's mean first to obtain centred rows. Define the **scatter matrix**

\[
S=X^TX.
\]

For a unit direction v, the squared projected-coordinate total is

\[
\|Xv\|^2=v^TSv.
\]

Write v in S's orthonormal eigenbasis. Since its squared coordinates sum to 1, \(v^TSv=\sum_i\lambda_i z_i^2\) is at most the largest eigenvalue. Equality is attained at a corresponding unit eigenvector.

Thus a leading eigenvector gives a direction of maximum squared spread. This is the core of **principal component analysis**. Dividing S by a common positive normalisation constant does not change its eigenvectors.

Centring matters, and differently scaled features can dominate. Maximum spread does not automatically mean maximum usefulness, fairness, or predictive value.

## Chapter summary

Symmetry guarantees an orthonormal real eigenbasis. Eigen-coordinates simplify quadratic forms and classify directional signs. AᵀA links squared error, least squares, and data directions, while proof status and modelling choices remain explicit.

## Independent exercises

### A. Fluency

- **15.01:** Is \(\begin{pmatrix}1&2\\2&3\end{pmatrix}\) symmetric?
- **15.02:** Write the quadratic form for \(\begin{pmatrix}3&2\\2&4\end{pmatrix}\).
- **15.03:** Write the symmetric matrix for x² + 6xy + 2y².
- **15.04:** Classify diag(3,1).
- **15.05:** Classify diag(3,0).
- **15.06:** Classify diag(3,−1).

### B. Understanding

- **15.07:** What does symmetry guarantee that arbitrary real matrices lack?
- **15.08:** Why does an off-diagonal entry contribute twice in a quadratic form?
- **15.09:** Why is AᵀA always positive semidefinite?

### C. Error analysis

- **15.10:** A learner represents 2xy using both off-diagonal entries 2. Correct them.
- **15.11:** A learner infers positive definiteness from positive determinant alone. Give a counterexample.

### D. Applications

- **15.12:** Find the principal-axis radii of 4x² + y² = 1.
- **15.13:** For scatter matrix diag(9,1), which unit direction maximises squared projected spread?
- **15.14:** Why should centring and feature units be considered before interpreting principal directions?

### E. Transfer and review

- **15.15:** Find eigenvalues of \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\).
- **15.16:** Give an orthonormal eigenbasis for it.
- **15.17:** Use completing the square to show 2x² + 2xy + 2y² is positive for every nonzero (x,y).
- **15.18:** Prove a symmetric matrix's eigenvectors with distinct eigenvalues are orthogonal.
- **15.19:** Is diag(−2,−3) positive definite, negative definite, or indefinite?

### F. Optional challenge

- **15.20:** Prove \(x^TAx=x^T(A+A^T)x/2\) for every real square A and compatible real x.



---

# 16. Singular Values, Approximation, and Reliable Computing

**Starting point:** Eigenvalues, orthonormal bases, least squares, and symmetric matrices.

**Destination:** Interpret rectangular maps through perpendicular directions, understand low-rank approximation, and distinguish exact structure from numerical reliability.

## Readiness check

- **16.R1:** What size is AᵀA for a 3-by-2 matrix A?
- **16.R2:** Why are its eigenvalues nonnegative?
- **16.R3:** What does an orthogonal matrix do to lengths?

Review Chapters 13–15 if needed.

## 16.1 A decomposition for every real matrix

Eigenvalue decomposition applies to square matrices and may not provide a real eigenbasis. The **singular value decomposition**, or **SVD**, works for every real m-by-n matrix:

\[
A=U\Sigma V^T.
\]

Here U is m-by-m orthogonal, V is n-by-n orthogonal, and Σ is an m-by-n diagonal-shaped matrix. Its nonnegative diagonal entries are the **singular values**, conventionally sorted largest first.

If rank A = r, exactly r singular values are positive. The remaining \(\min(m,n)-r\) are zero.

Read right to left:

1. Vᵀ expresses input in perpendicular unit directions.
2. Σ stretches, shrinks, or kills those coordinates.
3. U expresses the result in perpendicular output directions.

U,V can include reflections, not just rotations. Rectangular Σ changes coordinate dimension as well as scaling.

:::figure svd-circle
The transformed circle becomes an ellipse. Its principal semiaxis lengths are the singular values 3 and 1; perpendicular input and output directions need not be the same.
:::

## 16.2 Where the singular directions come from

By the spectral theorem, symmetric positive semidefinite AᵀA has an orthonormal eigenbasis vᵢ with eigenvalues σᵢ² ≥ 0.

For each positive σᵢ, define

\[
u_i=Av_i/\sigma_i.
\]

These output vectors are orthonormal:

\[
u_i^Tu_j=\frac{v_i^TA^TAv_j}{\sigma_i\sigma_j},
\]

which is 0 for i ≠ j and 1 for i = j. If σᵢ = 0, then \(\|Av_i\|^2=0\), so Avᵢ = 0.

Complete the positive-output list to an orthonormal basis of the output space. These directions produce the stated U,Σ,V.

Thus SVD existence follows from the spectral theorem and orthonormal basis extension. We have not smuggled in the assumption that A itself is diagonalizable.

## 16.3 Work a rectangular example

For

\[
A=\begin{pmatrix}3&0\\0&1\\0&0\end{pmatrix},
\qquad A^TA=\begin{pmatrix}9&0\\0&1\end{pmatrix},
\]

singular values are 3 and 1. Choose U = I₃, V = I₂, Σ = A.

The map sends (x,y) to (3x,y,0). It is injective, but its outputs occupy only a plane in \(\mathbb R^3\). Both singular values are positive even though A is not onto \(\mathbb R^3\).

### Worked example: a rank-one matrix with mixed inputs

Let \(B=\begin{pmatrix}1&1\\0&0\end{pmatrix}\). Then

\[
B^TB=\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]

Its eigenvalues are 2 and 0, so singular values are √2 and 0. Choose v₁ = (1,1)/√2, v₂ = (1,−1)/√2, and u₁ = (1,0).

The rank-one outer-product formula is

\[
B=\sqrt2\,u_1v_1^T.
\]

Inputs along v₂ disappear. Inputs along v₁ stretch by √2 and emerge along u₁. Eigenvectors and singular vectors are not interchangeable concepts.

### Guided practice

- **16.G1:** Find singular values of diag(−4,2). Why is the first singular value positive despite a negative diagonal entry?

## 16.4 SVD separates a matrix into simple pieces

Writing only positive singular directions gives

\[
A=\sum_{i=1}^r\sigma_i u_iv_i^T.
\]

Each term has rank one. Keeping only the first k terms gives a rank-at-most-k approximation \(A_k\).

The **Frobenius norm** is the square root of the sum of all squared entries. The **matrix 2-norm** is \(\|A\|_2=\max_{\|x\|=1}\|Ax\|\), equal to the largest singular value.

For k < r,

\[
\|A-A_k\|_F=\sqrt{\sum_{i>k}\sigma_i^2},
\qquad
\|A-A_k\|_2=\sigma_{k+1}.
\]

The discarded orthogonal pieces give these error formulas.

**Best-approximation theorem:** This truncated SVD achieves the smallest error among all matrices of rank at most k in either of these norms. We use this optimality theorem without a full proof. The explicit errors above are not being presented as a proof of that universal optimality.

For diag(3,1), keeping diag(3,0) discards singular value 1, so both errors are 1.

:::figure low-rank-pieces
A matrix is the sum of rank-one directional pieces. Dropping the smaller piece gives a simpler approximation with a quantified, nonzero error.
:::

For an m-by-n image-like array, a rank-k representation stores roughly k(m + n + 1) numbers rather than mn, before file-format overhead. Compression occurs only when that count is smaller and the approximation is acceptable.

## 16.5 Minimum-norm least squares

For a target b, SVD separates reachable output components from perpendicular residuals. A particular least-squares coefficient vector is

\[
x^\dagger=\sum_{i=1}^r\frac{u_i^Tb}{\sigma_i}v_i.
\]

It reproduces the projection of b onto the image. Other minimisers add arbitrary kernel vectors.

Since x† uses only positive singular-input directions, it is perpendicular to the kernel. Pythagoras then proves it has the smallest norm among all least-squares coefficient vectors.

The map b ↦ x† is represented by the **Moore–Penrose pseudoinverse**, A†. Here we need its computational interpretation, not its full abstract characterisation.

For B from the worked example and b = (2,3), the closest output is (2,0). All minimisers satisfy x₁ + x₂ = 2. The minimum-norm choice is (1,1), and residual (0,3) has norm 3.

### Guided practice

- **16.G2:** For B and target (4,−1), find the closest output, all minimising inputs, and the minimum-norm input.

## 16.6 Small singular values reveal sensitivity

For invertible square A, define the Euclidean **condition number**

\[
\kappa_2(A)=\frac{\sigma_{\max}}{\sigma_{\min}}.
\]

For diag(1,0.001), κ₂ = 1,000. Solving Ax = b divides the second output component by 0.001. An absolute error of 0.001 in that component changes the recovered coefficient by 1.

For compatible nonzero b and a perturbation δb, the relative sensitivity bound is

\[
\frac{\|\delta x\|}{\|x\|}
\le\kappa_2(A)\frac{\|\delta b\|}{\|b\|}.
\]

It follows from \(\delta x=A^{-1}\delta b\), the norm bounds, and \(\|b\|=\|Ax\|\le\|A\|_2\|x\|\). It is a worst-case bound, not a prediction that every error is maximally amplified.

Multiplying A by a nonzero scalar leaves κ₂ unchanged. Its determinant may change dramatically, which explains why determinant magnitude alone is not a conditioning test.

## 16.7 Exact rank, numerical rank, and practical choices

In exact mathematics, any positive singular value counts toward rank. In measured or floating-point data, a tiny singular value may be indistinguishable from noise.

A **numerical rank** decision uses a tolerance informed by scale, precision, and the application. There is no universal absolute cutoff suitable for every problem.

Discarding tiny singular directions can reduce amplification but changes the problem: it trades exact fitting for robustness. A trusted numerical library should normally compute QR or SVD directly rather than forming AᵀA and taking its eigendecomposition, which can lose accuracy.

## 16.8 A linear-algebra problem-solving checklist

1. Identify the vector spaces, units, and matrix dimensions.
2. State the goal: exact solve, fit, transform, compress, or recover information.
3. Check rank, domain restrictions, and required uniqueness.
4. Choose structure: elimination, a basis, orthogonality, eigenvectors, QR, or SVD.
5. Verify results through substitution, reconstruction, residuals, or invariants.
6. Assess sensitivity and modelling assumptions before trusting a numerical answer.

## Chapter summary

SVD describes every real finite matrix through perpendicular input/output directions and nonnegative stretch factors. It unifies rank, approximation, minimum-norm fitting, and sensitivity. Exact theorems guide computation, but precision and modelling determine what is trustworthy in practice.

## Independent exercises

### A. Fluency

- **16.01:** Find singular values of diag(5,2).
- **16.02:** Find singular values of diag(−3,0).
- **16.03:** What is the rank if singular values are 4,1,0?
- **16.04:** Find κ₂ for diag(6,2).
- **16.05:** Find the Frobenius norm of diag(3,4).
- **16.06:** Find the matrix 2-norm of diag(3,4).

### B. Understanding

- **16.07:** Why are singular values nonnegative?
- **16.08:** Why can SVD apply when A is rectangular?
- **16.09:** Why need singular-input directions and output directions differ?

### C. Error analysis

- **16.10:** A learner calls −4 a singular value. Correct the sign convention.
- **16.11:** A learner chooses numerical rank by an unexplained absolute threshold for all unit systems. Explain the problem.

### D. Applications

- **16.12:** Approximate diag(5,2) by keeping its largest singular piece. Give both 2-norm and Frobenius errors.
- **16.13:** A 100-by-80 array uses rank 5 storage k(m + n + 1). Compare the approximate number of stored scalars with the original.
- **16.14:** Solve diag(1,0.001)x = (1,0.002). What happens if the second target changes to 0.003?

### E. Transfer and review

- **16.15:** Find singular values of \(B=\begin{pmatrix}1&1\\0&0\end{pmatrix}\).
- **16.16:** For Bx ≈ (2,3), find the minimum-norm minimiser.
- **16.17:** If singular values are 5,3,1, find the Frobenius error after keeping only the largest.
- **16.18:** For invertible A, prove κ₂(cA) = κ₂(A) when c ≠ 0.
- **16.19:** Why does computing a good fit not automatically make its coefficients reliable?

### F. Optional challenge

- **16.20:** Prove that among all inputs x with Bx = (2,0), for \(B=\begin{pmatrix}1&1\\0&0\end{pmatrix}\), the unique minimum-norm input is (1,1).



---

# Quick Reference · Glossary and Symbols

## Vectors and geometry

\[
u\cdot v=\sum_i u_iv_i,\qquad
\|v\|=\sqrt{v\cdot v},\qquad
\operatorname{proj}_u v=\frac{v\cdot u}{u\cdot u}u\quad(u\ne0).
\]

Normalise nonzero v by v/‖v‖. Distance between p,q is ‖q − p‖. A dot product of zero means orthogonality; angles involving a zero vector are undefined.

## Matrices and shapes

An m-by-n A maps n-coordinate columns to m-coordinate columns.

\[
(AB)_{ij}=\sum_k a_{ik}b_{kj},\qquad
(AB)^T=B^TA^T.
\]

The shared inner dimensions must agree. AB applies B first. Multiplication is generally not commutative.

For square invertible factors, \((AB)^{-1}=B^{-1}A^{-1}\).

\[
\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}
=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}
\quad(ad-bc\ne0).
\]

## Systems, rank, and spaces

Row operations: swap; multiply a row by a nonzero scalar; add a multiple of another row. Apply them to the whole augmented row.

A zero coefficient row with nonzero augmented entry is inconsistent. In a consistent system, nonpivot variables are free.

Span is the set of all linear combinations. A subspace contains zero and is closed under addition and real scaling.

Independent vectors have no nonzero coefficient relation producing zero. A basis is independent and spanning; dimension is basis length.

Column space = reachable outputs. Null space = inputs mapped to zero. Rank = pivot count = column-space dimension.

\[
\operatorname{rank}(A)+\dim\operatorname{Null}(A)=n
\quad(A\text{ has }n\text{ columns}).
\]

If Ax = b has particular solution p, its whole solution set is p + Null(A).

Use original pivot columns for a column-space basis. Use free-parameter coefficient vectors for a null-space basis.

The nonzero echelon rows form a row-space basis. Row(A) has dimension rank A and lies in the input space. Null(A) is its orthogonal complement. In the output space, Null(Aᵀ) is the orthogonal complement of Col(A), with dimension m − rank A.

## Coordinates and determinants

If P contains new basis vectors as standard-coordinate columns,

\[
v=P[v]_{\mathcal B},\qquad
[T]_{\mathcal B}=P^{-1}AP.
\]

\[
\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc,\qquad
\det(AB)=\det A\det B.
\]

Swapping rows changes determinant sign; scaling one row scales it; adding a different row's multiple leaves it unchanged.

A triangular determinant is the diagonal product. Whole-matrix scaling gives \(\det(cA)=c^n\det A\) for n-by-n A.

A square matrix is invertible exactly when its determinant is nonzero, equivalently when its rank is n.

## Eigenvectors

Av = λv with v ≠ 0. Find eigenvalues from det(A − λI) = 0, then solve each eigenspace.

An eigenbasis gives \(A=PDP^{-1}\) and \(A^k=PD^kP^{-1}\). Not every real matrix has a real eigenbasis.

## Orthogonality and least squares

Orthonormal columns satisfy QᵀQ = I. Projection onto their span is QQᵀ. A square orthogonal Q has Q⁻¹ = Qᵀ.

Gram–Schmidt subtracts earlier orthonormal projections, then normalises a nonzero residual.

For independent-column A = QR, R is square upper triangular.

\[
A^TA\widehat x=A^Tb
\]

are the least-squares normal equations. Optimal residual b − A\(\widehat x\) is perpendicular to Col(A). QR instead solves \(R\widehat x=Q^Tb\).

Least-squares output is unique; coefficients are unique exactly when A has independent columns.

## Symmetric matrices and SVD

Symmetric A has \(A=Q\Lambda Q^T\) with Q orthogonal and Λ real diagonal.

The quadratic form is \(x^TAx\). Positive definite means strictly positive away from zero; positive semidefinite allows zero. Signs of symmetric eigenvalues determine the classification.

Every real rectangular A has \(A=U\Sigma V^T\). Singular values are nonnegative square roots of eigenvalues of AᵀA, with the appropriate rectangular count. Positive singular values count rank.

\[
A=\sum_{i=1}^r\sigma_i u_iv_i^T,\qquad
x^\dagger=\sum_{i=1}^r\frac{u_i^Tb}{\sigma_i}v_i.
\]

The latter is the minimum-norm least-squares solution.

Keeping the largest k singular pieces gives best rank-at-most-k approximation in Frobenius and matrix 2-norms. Errors are respectively \(\sqrt{\sum_{i>k}\sigma_i^2}\) and \(\sigma_{k+1}\) when k < rank.

For invertible square A, \(\kappa_2(A)=\sigma_{\max}/\sigma_{\min}\). Conditioning describes sensitivity; a tiny residual alone does not guarantee accurate coefficients.

## Check before trusting an answer

Dimensions → assumptions → exact algebra → substitution or reconstruction → residual geometry → numerical sensitivity → practical interpretation.

Full spectral-theorem existence and general truncated-SVD optimality are explicitly used without complete proofs in this volume.


---

# Worked Solutions


---

## Chapter 1



**1.R1** \(\boxed{4,-8}\).

**1.R2** Horizontal change 3 and vertical change 4.

**1.R3** Divide by 3: \(\boxed{t=4}\).

**1.G1** \(\boxed{(3,2),(-7,4),(-5,1)}\), respectively. Each operation is componentwise.

**1.G2** The second component gives 2t = 6, so t = 3. The first gives s + 3 = 7, so \(\boxed{s=4,t=3}\). Check: (4,0) + (3,6) = (7,6).

**1.01** \(\boxed{(2,3)}\).

**1.02** \(\boxed{(6,-2)}\).

**1.03** \(\boxed{(-6,12)}\).

**1.04** (2,6) + (4,−1) = \(\boxed{(6,5)}\).

**1.05** \(\boxed{(0,2,7)}\).

**1.06** \(\boxed{(0,0,0,0)}\).

**1.07** A displacement records component changes, not a fixed starting point. Translation leaves those changes unchanged.

**1.08** Its length is zero; no nonzero arrow direction is selected. Scaling any direction by zero gives it.

**1.09** A linear combination permits arbitrary real coefficients. A weighted average uses nonnegative coefficients summing to 1.

**1.10** Scale both components: \(\boxed{(6,8)}\).

**1.11** It describes Q to P. The required displacement is q − p.

**1.12** \(\boxed{(7,7,7)}\).

**1.13** (−3 − 2, 4 − (−1)) = \(\boxed{(-5,5)}\).

**1.14** \(\boxed{(5,2)}\), by averaging corresponding coordinates.

**1.15** 2t = 8 gives t = 4, then s + t = 4 gives \(\boxed{s=0,t=4}\).

**1.16** \(\boxed{t=3}\), satisfying both components.

**1.17** **No.** Every multiple of (1,0) has second component zero.

**1.18** \(\boxed{(6,3)}\). It is on the joining line beyond (4,2), not on the segment because t > 1.

**1.19** Component j is \(u_j+(-u_j)=0\). This holds for every j, so the sum is the zero vector.

**1.20** The component equations are s + t = a and s − t = b. Adding and subtracting give \(\boxed{s=(a+b)/2,\ t=(a-b)/2}\). These operations force the values, and substitution verifies them, proving existence and uniqueness.


---

## Chapter 2



**2.R1** \(\boxed5\).

**2.R2** \(\boxed{(3,-4)}\).

**2.R3** \(\boxed0\).

**2.G1** Dot product 1; norms 1 and \(\sqrt2\). Hence cosine \(1/\sqrt2\), giving \(\boxed{45^\circ}\).

**2.G2** Coefficient \(4/1=4\); projection \(\boxed{(4,0)}\), residual \(\boxed{(0,2)}\). The residual dot (1,0) is zero.

**2.01** \(\sqrt{36+64}=\boxed{10}\).

**2.02** \(\sqrt{4+1+4}=\boxed3\).

**2.03** \(8-3=\boxed5\).

**2.04** **Yes:** 3 − 3 = 0.

**2.05** Norm 5, so \(\boxed{(0,-1)}\).

**2.06** Difference (3,4) has norm \(\boxed5\).

**2.07** Norms cannot be negative. A negative scalar reverses direction without creating negative length.

**2.08** **No:** its norm is zero, so the required division is undefined.

**2.09** The coefficient is a scalar multiplying the direction vector. The projection is that scalar times the vector.

**2.10** Divide by norm \(\boxed5\), yielding (3/5,4/5). Dividing by squared norm does not give unit length here.

**2.11** Use \(\boxed{u\cdot u}\). It may be omitted when u has norm 1.

**2.12** Length \(\boxed5\) metres; unit direction \(\boxed{(3/5,0,4/5)}\).

**2.13** \(4/(\sqrt2\sqrt8)=\boxed1\). They have the same direction.

**2.14** Projection \(\boxed{(5,0)}\); residual \(\boxed{(0,-2)}\).

**2.15** Coefficient 4/2 = 2, so \(\boxed{(2,2)}\).

**2.16** Cosine \(-1/\sqrt2\), hence \(\boxed{135^\circ}\).

**2.17** Expand \((u+v)\cdot(u+v)\). Bilinearity gives u · u + u · v + v · u + v · v; symmetry combines the middle terms.

**2.18** \(\sqrt2<2\). The inequality is strict for these perpendicular nonzero vectors.

**2.19** For example u = (1,0), v = (3,0): both sides equal 3.

**2.20** The new expression is \(\frac{v\cdot(au)}{(au)\cdot(au)}(au)=\frac{a}{a^2}a\frac{v\cdot u}{u\cdot u}u\), the original projection. The cancellations are valid because a and u are nonzero.


---

## Chapter 3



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


---

## Chapter 4



**4.R1** \(\boxed{y=3}\).

**4.R2** **Yes**, since −2 is nonzero and the operation is reversible.

**4.R3** The system is inconsistent.

**4.G1** The new second equation is y = 2. Then x = 1. Check 1 + 4 = 5, 3 + 14 = 17.

**4.G2** Let z = t: \(\boxed{(x,y,z)=(2-3t,4+2t,t)}\).

**4.01** First row unchanged; second becomes \(\boxed{(0,1\mid2)}\).

**4.02** y = 2, x + 6 = 4, so \(\boxed{(x,y)=(-2,2)}\). Original second equation: −4 + 14 = 10.

**4.03** \(\boxed{x=3,y=-2}\).

**4.04** The identity 0 = 0, imposing no condition.

**4.05** Contradiction 0 = 1, hence no solution.

**4.06** \(\boxed y\).

**4.07** Multiplication by zero discards information and cannot be reversed.

**4.08** It is an operation on an equation, so both sides must change consistently.

**4.09** A free real parameter can take infinitely many distinct values, producing distinct coordinate vectors.

**4.10** A wholly zero augmented row is harmless. A row with all coefficient entries zero but nonzero right-hand side is contradictory.

**4.11** Only a particular solution was found. Arbitrary parameter values generate the omitted solutions.

**4.12** Subtract twice the first equation from the second: y = 6. Then \(\boxed{x=4,y=6}\).

**4.13** **No.** Subtract twice the first from the second to obtain 0 = 1. Real sensor noise might motivate an approximate model instead.

**4.14** a = 1 gives 0 = 2, so there is no solution in that case. Otherwise y = 2/(a − 1).

**4.15** \(\boxed{(3-2t,1+t,t),\ t\in\mathbb R}\).

**4.16** If b = 4, infinitely many; if b ≠ 4, none.

**4.17** Subtraction gives y = 3, then \(\boxed{x=-1,y=3}\).

**4.18** Subtract twice row 1 from row 2: \(\boxed{\begin{pmatrix}1&2\\0&0\end{pmatrix}}\).

**4.19** Rows reorder conditions without changing the unknowns. Columns reorder coefficients attached to unknowns; variable labels must be tracked.

**4.20** For each equation, its left side at \(u+t(v-u)\) is \(b+t(b-b)=b\). If t₁ ≠ t₂, the difference is \((t_1-t_2)(v-u)\ne0\), since v ≠ u. Thus infinitely many distinct solutions occur.


---

## Chapter 5



**5.R1** \(3+8=\boxed{11}\).

**5.R2** \(\boxed{(6,-2)}\).

**5.R3** \(\boxed6\).

**5.G1** Row outputs are 8 − 2 = 6 and 6, giving \(\boxed{(6,6)}\). Columns give \(4(2,0)+2(-1,3)=(6,6)\).

**5.G2** AB is \(\boxed{2\text{ by }4}\). BA would require 4 = 2 as inner dimensions, so it is undefined.

**5.01** \(\boxed{2\text{ by }3}\).

**5.02** \(\boxed{\begin{pmatrix}3&1\\3&9\end{pmatrix}}\).

**5.03** Outputs 2 − 2 and 6 − 4 give \(\boxed{(0,2)}\).

**5.04** \(\boxed{\begin{pmatrix}1&4\\2&5\\3&6\end{pmatrix}}\).

**5.05** \(\boxed{(3,-2)}\).

**5.06** \(\boxed{4\text{ by }5}\).

**5.07** Each row and column dot product needs matching numbers of entries; composition also requires the intermediate output/input dimensions to match.

**5.08** \(ABx=A(Bx)\), so B first transforms x and A transforms that result.

**5.09** The first is a 1-by-1 scalar dot product; the second is an n-by-n outer-product matrix.

**5.10** Their products have upper-right entries 6 and 4, respectively, so are unequal.

**5.11** \(\boxed{(AB)^T=B^TA^T}\).

**5.12** \(2(3)+5(4)=\boxed{26}\) cost units.

**5.13** \(\boxed3\).

**5.14** The matrix needs 3 input components, not 2.

**5.15** \(\boxed{\begin{pmatrix}1&2\\0&1\end{pmatrix}}\), by row-by-column multiplication.

**5.16** \(\boxed{\begin{pmatrix}3&4\\6&8\end{pmatrix}}\).

**5.17** For example \(\begin{pmatrix}1&0\\0&0\end{pmatrix}\) and \(\begin{pmatrix}0&0\\0&1\end{pmatrix}\). Their nonzero diagonal entries occupy different positions, so every product entry is zero.

**5.18** Both sides equal \(\boxed{\begin{pmatrix}2&0\\6&3\end{pmatrix}}\).

**5.19** The coefficient of column j on the left is \(x_j+y_j\). Distribute each scalar sum, then group all x terms and all y terms.

**5.20** \(\boxed{A^2+AB+BA+B^2}\). The middle sum equals 2AB when AB = BA; that condition is also necessary over the reals.


---

## Chapter 6



**6.R1** \(\boxed{(2,6)}\).

**6.R2** \(\boxed{(1,0),(1,1)}\).

**6.R3** It applies f first, then g.

**6.G1** (a) **Linear**, with matrix \(\begin{pmatrix}2&-1\\0&3\end{pmatrix}\). (b) **Not linear**, since it sends zero to (0,1).

**6.G2** Reflection gives (2,−3), then rotation gives \(\boxed{(3,2)}\). Reverse order: rotate to (−3,2), reflect to \(\boxed{(-3,-2)}\).

**6.01** \(\boxed{\begin{pmatrix}3&0\\0&-1\end{pmatrix}}\).

**6.02** (x,y) ↦ (−y,x), so \(\boxed{(2,3)}\).

**6.03** \(\boxed{(-1,-4)}\).

**6.04** \(\boxed{(5,0)}\).

**6.05** Place images as columns: \(\boxed{\begin{pmatrix}2&-1\\1&3\end{pmatrix}}\).

**6.06** \(\boxed{(5,3)}\).

**6.07** Every vector is xe₁ + ye₂; linearity forces the corresponding combination of their images.

**6.08** T(x) = x² is a counterexample: it fixes zero but does not preserve sums.

**6.09** If the line's direction v satisfies T(v) = 0, all p + tv map to the single point T(p).

**6.10** T(0,0) = (1,0), contradicting the necessary zero-image property.

**6.11** \(\boxed{BA}\), since B acts on A's output.

**6.12** \(\boxed{\begin{pmatrix}1&0&2\\0&1&-3\\0&0&1\end{pmatrix}}\).

**6.13** \(\boxed{(6,2,1)}\).

**6.14** \(\boxed{(4,5,0)}\). A translation changes positions but not displacements.

**6.15** \(\boxed{\begin{pmatrix}0&1\\1&0\end{pmatrix}}\).

**6.16** (1,1) → (2,1) → \(\boxed{(-1,2)}\).

**6.17** Every vector maps to zero, so the image is the single point \(\boxed{\mathbf0}\).

**6.18** Apply additivity to T(p + tv), then homogeneity to T(tv).

**6.19** For example T(x,y) = (2x,2y), which doubles every length.

**6.20** Write \(x=\sum_jx_je_j\). Linearity gives \(T(x)=\sum_jx_jT(e_j)\). The right side uses only the specified images, so any two linear maps agreeing on those images agree everywhere.


---

## Chapter 7



**7.R1** Leaves every compatible vector unchanged.

**7.R2** **No**, the discarded coordinate is not encoded in the output.

**7.R3** y = 1 gives 2x = 4, so \(\boxed{(2,1)}\).

**7.G1** \(\boxed{\begin{pmatrix}1&-1\\0&1\end{pmatrix}}\). The upper-right product entry is −1 + 1 = 0, with diagonal entries 1 and lower-left 0.

**7.G2** Rank \(\boxed2\), so every plane target is reached. For the homogeneous system x₁ + x₃ = 0, x₂ = 0, the solutions are \(\boxed{t(-1,0,1)}\).

**7.01** \(\boxed{\begin{pmatrix}1/2&0\\0&1/4\end{pmatrix}}\).

**7.02** \(\boxed{\begin{pmatrix}1&-2\\0&1\end{pmatrix}}\).

**7.03** Second row is twice the first; one pivot gives \(\boxed1\).

**7.04** \(\boxed3\).

**7.05** **No**, it maps every input to zero.

**7.06** \(\boxed3\), the smaller dimension.

**7.07** Distinct inputs share an output, so there is no unique original to return.

**7.08** If u,v are solutions, A(u − v) = 0. Full column pivots force u − v = 0.

**7.09** It can retain all input directions while its output space has additional directions not attained.

**7.10** The shear \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\) has inverse \(\begin{pmatrix}1&-1\\0&1\end{pmatrix}\). Entrywise reciprocals are not even defined at its zero entry.

**7.11** \(\boxed{B^{-1}A^{-1}}\).

**7.12** Divide corresponding coordinates: \(\boxed{(4,-2)}\).

**7.13** **No.** A missing column pivot gives a nonzero homogeneous direction, so different inputs can share an output.

**7.14** **No:** every output has last coordinate zero.

**7.15** \(\boxed{\begin{pmatrix}3&-2\\-1&1\end{pmatrix}}\).

**7.16** Multiply the inverse by (5,7): (15 − 14,−5 + 7) = \(\boxed{(1,2)}\).

**7.17** \(\boxed1\), because four variables minus three coefficient pivots leaves one.

**7.18** x₁ = −2x₂, so \(\boxed{t(-2,1)}\).

**7.19** Multiply Ax = 0 by A⁻¹ on the left to obtain x = 0.

**7.20** If B,C both invert A, then \(B=B(AC)=(BA)C=C\), so no two different inverses exist.


---

## Chapter 8



**8.R1** \(\boxed{(2,-3)}\).

**8.R2** **Yes**, x = y = 0 satisfies it.

**8.R3** Substituting zero gives zero in each equation.

**8.G1** (3,6) = 3(1,2), so it belongs. If (3,5) = c(1,2), the first coordinate forces c = 3 but the second would be 6; it does not belong.

**8.G2** Column space \(\boxed{\operatorname{span}\{(1,2)\}}\); null space \(\boxed{\operatorname{span}\{(-1,1)\}}\), since x₁ + x₂ = 0.

**8.01** The horizontal axis: \(\boxed{\{(t,0):t\in\mathbb R\}}\).

**8.02** **Yes**, coefficient 4.

**8.03** **No**, coefficient 4 would require second component 8.

**8.04** **Yes**, it is the span of (1,3).

**8.05** **No**, it does not contain zero.

**8.06** x₁ = 0 and x₂ is free: \(\boxed{\{(0,t):t\in\mathbb R\}}\).

**8.07** Zero coefficients yield zero; sums and scalar multiples of combinations remain combinations of the same generators.

**8.08** The first quadrant contains zero but fails closure under negative scaling.

**8.09** Column space lies in \(\boxed{\mathbb R^4}\); null space in \(\boxed{\mathbb R^3}\).

**8.10** Closure under every real scalar fails, for example −(1,0) is outside.

**8.11** Null-space members are vectors x satisfying Ax = 0. A zero column only tells us one standard input vector lies in that null space; nonzero-column dependencies can also produce null vectors.

**8.12** **No.** Every reachable vector has equal coordinates.

**8.13** Negative scaling makes a nonzero nonnegative inventory negative. The feasible set imposes restrictions absent from a real subspace.

**8.14** \(\boxed{(2,-3,5)}\).

**8.15** \(\boxed{\operatorname{span}\{(1,2)\}}\), since the second column is twice the first.

**8.16** x₁ + 2x₂ = 0, so \(\boxed{\operatorname{span}\{(-2,1)\}}\).

**8.17** Zero belongs to both. If u,v belong to both, each subspace contains u + v. Each also contains cu for every real c. Thus all conditions hold in their intersection.

**8.18** Horizontal and vertical axes: their union misses (1,1), the sum of (1,0) and (0,1).

**8.19** Zero is excluded. Also x² and −x² add to zero, so addition closure fails.

**8.20** Zero is symmetric. If Aᵀ = A and Bᵀ = B, then \((A+B)^T=A+B\); also \((cA)^T=cA\). Both closure properties follow.


---

## Chapter 9



**9.R1** **Yes**, it is twice (1,2).

**9.R2** \(\boxed{s=3,t=-2}\).

**9.R3** \(\boxed3\).

**9.G1** s + t = 0 and s − t = 0 force s = t = 0. Thus they are independent.

**9.G2** Pivot columns are 1 and 3. A column-space basis is \(\boxed{\{(1,0),(0,1)\}}\), dimension 2. Null vectors are t(−2,1,0), so a null-space basis is \(\boxed{\{(-2,1,0)\}}\), dimension 1.

**9.01** **Yes**, a zero combination forces each coordinate coefficient to zero.

**9.02** **No**, 3(1,2) − (3,6) = 0 is nontrivial.

**9.03** **No**, coefficient 1 on zero already gives a nontrivial relation.

**9.04** \(\boxed4\).

**9.05** \(\boxed3\).

**9.06** The **empty list**, not a list containing zero.

**9.07** Subtract two representations; independence forces all coefficient differences to vanish.

**9.08** **No**, the 3-by-4 column matrix has at most three pivots, so its homogeneous system has a free variable.

**9.09** Row operations change output coordinates and may move the entire spanned subspace. They preserve column dependencies, not necessarily the actual column vectors' span.

**9.10** Use original column 1: \(\boxed{\{(1,2)\}}\).

**9.11** (1,0),(0,1),(1,1) span the plane but are dependent because the third is the sum of the first two.

**9.12** Second coordinate gives 2t = 6; first gives s + t = 7. Thus \(\boxed{(4,3)}\).

**9.13** \(-(1,0)+3(1,2)=\boxed{(2,6)}\).

**9.14** \(\boxed{(4,2,-1)}\).

**9.15** For example \(\boxed{\{(1,1),(0,1)\}}\). They are nonparallel and span the original list.

**9.16** x₁ = −2s − 3t with x₂ = s,x₃ = t, giving basis \(\boxed{\{(-2,1,0),(-3,0,1)\}}\).

**9.17** **Dependent:** v₁ + v₂ − v₃ = 0.

**9.18** \(\boxed3\), corresponding to the independent entries a,b,c in \(\begin{pmatrix}a&b\\b&c\end{pmatrix}\).

**9.19** The set of reachable combinations stays unchanged: substitute that vector's old combination wherever it appears in a new combination.

**9.20** Independence forces a pivot in each of the n columns of their n-by-n matrix. There are then n row pivots as well, so every target has a solution. Thus the list also spans.


---

## Chapter 10



**10.R1** Independence and spanning the space.

**10.R2** All input vectors x with Ax = 0.

**10.R3** \(\boxed3\).

**10.G1** Nullity \(5-3=\boxed2\), so not injective. Rank 3 < 4, so not onto \(\mathbb R^4\).

**10.G2** Images of 1 and x are (1,1),(0,1), giving \(\boxed{\begin{pmatrix}1&0\\1&1\end{pmatrix}}\). It has two pivots, so is invertible.

**10.01** \(\boxed2\).

**10.02** \(\boxed{\operatorname{span}\{(0,1)\}}\).

**10.03** \(\boxed{\operatorname{span}\{(1,0)\}}\).

**10.04** **No**, the kernel contains nonzero vectors.

**10.05** **No**, outputs always have second component zero.

**10.06** \(\boxed3\).

**10.07** Equal outputs mean the input difference lies in the kernel. If that kernel is zero, the inputs are equal; the converse follows by comparing any kernel vector with zero.

**10.08** Some codomain directions may be unreachable. Rank counts only the image's dimension.

**10.09** Coordinate entries and matrices can change; the map and its kernel/image dimensions do not.

**10.10** It equals the input dimension, the \(\boxed{\text{number of columns}}\).

**10.11** Zero is absent, so it is not a subspace. It is the affine line \((1,0)+t(-1,1)\).

**10.12** Nullity \(7-4=\boxed3\). Row-space dimension equals rank, \(\boxed4\); left-null-space dimension is \(4-4=\boxed0\).

**10.13** For example zero and x² − x both evaluate to zero at 0 and 1.

**10.14** \(\boxed{(2-t,-1,t),\ t\in\mathbb R}\).

**10.15** \(\boxed{\begin{pmatrix}1&0&0\\1&1&1\end{pmatrix}}\).

**10.16** \(\boxed{\{x^2-x\}}\), since a = 0 and b = −c.

**10.17** \(\boxed{P^{-1}AP}\).

**10.18** Zero is T(0). If outputs are T(u),T(v), their combination aT(u) + bT(v) = T(au + bv) is another output. Thus the image has zero and closure.

**10.19** **No.** Rank ≤ 2 forces nullity ≥ 2 by rank–nullity, contradicting the zero kernel required for injectivity.

**10.20** If w₁,…,wᵣ span im T, then S(w₁),…,S(wᵣ) span im(S ∘ T). Their span has dimension at most r, proving the bound.


---

## Chapter 11



**11.R1** \(\boxed2\).

**11.R2** \(\boxed{10}\) square units.

**11.R3** It sends the plane into a line, losing one independent direction.

**11.G1** Determinant \(\boxed{-6}\), area factor \(\boxed6\). It reverses orientation.

**11.G2** The final determinant is 24. One swap reversed the original sign, so the original is \(\boxed{-24}\).

**11.01** 12 − 2 = \(\boxed{10}\).

**11.02** 4 − 4 = \(\boxed0\).

**11.03** \(2(3)(5)=\boxed{30}\).

**11.04** \(\boxed1\).

**11.05** \(\boxed{-7}\).

**11.06** \(\boxed{21}\).

**11.07** Elimination has a missing pivot, so the columns cannot span the full square output space. The image has smaller dimension.

**11.08** Determinant is signed; area scaling is its absolute value in two dimensions.

**11.09** Row-wise linearity splits off an extra determinant containing two proportional rows; that extra term is zero.

**11.10** Three rows scale, giving \(\boxed{2^3=8}\).

**11.11** diag(2,1/2) has determinant 1 but doubles horizontal lengths and halves vertical lengths.

**11.12** Area becomes \(\boxed{15}\); orientation reverses.

**11.13** \(\boxed{24}\).

**11.14** \(\boxed{-10}\).

**11.15** \(\boxed{-1/4}\).

**11.16** \(\boxed{12}\), the diagonal product.

**11.17** \(\boxed{-2}\), since row additions preserve determinant.

**11.18** det(2I₂) = 4, while det I₂ + det I₂ = 2.

**11.19** Swapping those rows leaves the matrix unchanged but reverses the determinant, so d = −d and d = 0 over the reals.

**11.20** \(\boxed5\), since \(\det(-A)=(-1)^2\det A\). Negating both coordinate directions adds two sign reversals, equivalent geometrically to a half-turn after A.


---

## Chapter 12



**12.R1** \(\boxed{(2,0)}\).

**12.R2** \(\boxed{\lambda=2,3}\).

**12.R3** The same map expressed in the new input and output basis.

**12.G1** Eigenvalues \(\boxed{3,1}\); corresponding eigenspaces \(\boxed{\operatorname{span}\{(1,0)\},\operatorname{span}\{(0,1)\}}\).

**12.G2** **Yes:** standard coordinate vectors form an eigenbasis, both with eigenvalue 2. Unlike J, its eigenspace has dimension 2.

**12.01** \(\boxed{4,-2}\).

**12.02** **No:** the output (2,3) is not a scalar multiple of (1,1).

**12.03** \(\boxed{\operatorname{span}\{(0,1)\}}\).

**12.04** **No**, by definition.

**12.05** \(\boxed{\operatorname{diag}(8,27)}\).

**12.06** The triangular characteristic determinant is (2 − λ)(4 − λ), so \(\boxed{2,4}\).

**12.07** Zero satisfies the equation for every scalar and would not distinguish eigenvalues or directions.

**12.08** Having n independent eigenvectors, allowing them to form the basis columns of P.

**12.09** Every nonzero real vector is rotated perpendicular to itself rather than remaining on its line. Equivalently λ² + 1 has no real root.

**12.10** I₂ has repeated eigenvalue 1 and is already diagonal with a full eigenbasis.

**12.11** Algebraic root multiplicity does not count independent eigenvectors. J has only a one-dimensional eigenspace.

**12.12** \(M(0.6,0.4)=(0.48+0.12,0.12+0.28)=\boxed{(0.6,0.4)}\).

**12.13** \(\boxed{(0.8,0.2)}\), the first column.

**12.14** Since (1,0) = s + 0.4(1,−1), the first-state proportion is \(\boxed{0.6+0.4(0.5)^k}\).

**12.15** For λ = 2 choose \(\boxed{(1,0)}\); for λ = 3 choose \(\boxed{(1,1)}\). Their nonzero multiples give all eigenvectors in each eigenspace.

**12.16** \(\boxed{\begin{pmatrix}4&5\\0&9\end{pmatrix}}\).

**12.17** \(\boxed{\begin{pmatrix}1&4\\0&1\end{pmatrix}}\).

**12.18** \(\boxed{\begin{pmatrix}0&1\\1&0\end{pmatrix}}\). Successive states alternate (1,0),(0,1).

**12.19** If Av = λv and c ≠ 0, then A(cv) = cAv = λ(cv), with cv nonzero.

**12.20** Eigenvalue zero means Av = 0 for some nonzero v, so the kernel is nonzero and A is singular. Conversely a singular square matrix has a nonzero kernel vector, which is an eigenvector for zero.


---

## Chapter 13



**13.R1** **Yes**, 1 − 1 = 0.

**13.R2** \(\boxed{(1,0)}\).

**13.R3** \(\boxed{(2,0)}\).

**13.G1** Projection \(\boxed{(2,-1,0)}\); residual \(\boxed{(0,0,4)}\), perpendicular to both coordinate directions.

**13.G2** q₁ = (1,0). Subtract its projection from a₂: (1,2) − (1,0) = (0,2). Normalise to \(\boxed{q_2=(0,1)}\).

**13.01** \(\boxed{(1/\sqrt2,1/\sqrt2)}\).

**13.02** **No.** They are orthogonal, but the second has norm 2.

**13.03** \(\boxed{(3,4,0)}\).

**13.04** \(\boxed{(0,0,5)}\).

**13.05** \(\boxed{\begin{pmatrix}1&0\\0&0\end{pmatrix}}\).

**13.06** \(\boxed P\).

**13.07** Dotting a zero combination with each vector isolates its coefficient times a positive squared norm.

**13.08** For a tall Q, QQᵀ acts on a larger space and projects onto only the column space. For example Q = (1,0)ᵀ gives diag(1,0).

**13.09** Orthogonality gives \(\|v-w\|^2=\|v-p\|^2+\|p-w\|^2\). The added term is nonnegative and vanishes only at p.

**13.10** They are **orthogonal**, not normalised.

**13.11** Zero cannot be normalised. It means that input column was already in the earlier columns' span in exact arithmetic.

**13.12** Coefficient 6/2 = 3; projection \(\boxed{(3,3)}\).

**13.13** Residual (2,−2) has norm \(\boxed{2\sqrt2}\).

**13.14** **Yes to both.** Matrix diag(1,−1) satisfies QᵀQ = I.

**13.15** \(\boxed{q_1=(1,1)/\sqrt2,\ q_2=(1,-1)/\sqrt2}\), obtained by subtracting (1/2,1/2) from the second vector and normalising.

**13.16** \(\boxed{\{(1,-1)\}}\), because x + y = 0 characterises perpendicular vectors.

**13.17** The all-ones 2-by-2 matrix squares to twice itself, so \(P^2=(1/4)2\begin{pmatrix}1&1\\1&1\end{pmatrix}=P\).

**13.18** QᵀQ = I gives independent columns, so square Q is invertible. Multiply on the right by Q⁻¹ to get Qᵀ = Q⁻¹, hence also QQᵀ = I.

**13.19** \(\boxed{Q:5\text{ by }3,\ R:3\text{ by }3}\).

**13.20** If v is orthogonal to W, all its orthonormal-basis dot products are zero, so Pv = 0. Conversely, if Pv = 0, the decomposition v − Pv is perpendicular to W, so v itself is in \(W^\perp\).


---

## Chapter 14



**14.R1** **No**, so the exact two-measurement constant model is inconsistent.

**14.R2** It is perpendicular to the target subspace.

**14.R3** \(\boxed{n\text{ by }n}\).

**14.G1** Mean \(\boxed5\). Residuals \(\boxed{(-3,-1,4)}\) sum to zero; squared error is 26.

**14.G2** The line \(\boxed{a=1,b=2}\) matches every observation exactly, so all residuals are zero and squared error zero is minimal.

**14.01** \(\boxed2\).

**14.02** \(\boxed4\).

**14.03** Residuals \(\boxed{(-1,1)}\), squared error \(\boxed2\).

**14.04** \(\boxed{2\text{ by }2}\) and \(\boxed{2\text{ by }1}\).

**14.05** \(\boxed{(1,4)}\).

**14.06** \(\boxed{A^Tr=0}\).

**14.07** Orthogonal projection is a unique closest point in the column space. A kernel may allow several inputs to produce that same point.

**14.08** A nonzero z has Az ≠ 0, so \(z^TA^TAz=\|Az\|^2>0\). Therefore AᵀA has zero kernel and is invertible.

**14.09** The observations multiply the unknowns a,b,c by known numbers 1,t,t². Unknown coefficients are not multiplied together.

**14.10** Inconsistent data cannot have zero residual. Success means the residual has minimum norm and is orthogonal to the column space.

**14.11** AᵀA is singular when A has dependent columns; its inverse does not exist.

**14.12** \((3+6+9+10)/4=\boxed7\).

**14.13** \(\boxed{\begin{pmatrix}1&-1\\1&0\\1&1\end{pmatrix}}\).

**14.14** \(\boxed{y=2+2t}\), with zero residuals.

**14.15** \(\boxed{a=7/6,b=1/2}\), from 3a + 3b = 5 and 3a + 5b = 6.

**14.16** r = (−1/6,1/3,−1/6). Its dot with (1,1,1) is zero, and with (0,1,2) is \(1/3-2/6=0\).

**14.17** The fitted constant is 2, so \(\boxed{(c_1,c_2)=(2-t,t)}\) for arbitrary real t.

**14.18** \(\boxed{R\widehat x=Q^Tb}\).

**14.19** Scale row i and its target by \(\sqrt{w_i}\). The new residual component is \(\sqrt{w_i}r_i\), whose square is \(w_ir_i^2\).

**14.20** For any x, \(b-Ax=r+A(\widehat x-x)\). The terms are orthogonal because r is perpendicular to every column combination. Hence \(\|b-Ax\|^2=\|r\|^2+\|A(\widehat x-x)\|^2\ge\|r\|^2\).


---

## Chapter 15



**15.R1** It is unchanged: \(\boxed{\begin{pmatrix}2&1\\1&3\end{pmatrix}}\).

**15.R2** \(\boxed0\).

**15.R3** \(\boxed{x^2+2xy+y^2}\).

**15.G1** Choose standard unit vectors, so \(\boxed{Q=I_2,\ \Lambda=\operatorname{diag}(4,-2)}\).

**15.G2** diag(2,0) is positive semidefinite but not definite: (0,1) has value zero. diag(2,−1) is indefinite: (1,0) gives 2 and (0,1) gives −1.

**15.01** **Yes**, its transpose agrees with it.

**15.02** \(\boxed{3x^2+4xy+4y^2}\).

**15.03** \(\boxed{\begin{pmatrix}1&3\\3&2\end{pmatrix}}\).

**15.04** **Positive definite**, because both eigenvalues are positive.

**15.05** **Positive semidefinite, not definite**, due to the zero eigenvalue.

**15.06** **Indefinite**, with both positive and negative eigendirections.

**15.07** An orthonormal basis of real eigenvectors, hence orthogonal diagonalization.

**15.08** The terms from positions (1,2) and (2,1) are a₁₂xy and a₂₁yx; symmetry makes them equal.

**15.09** Its quadratic form is \(\|Ax\|^2\), which cannot be negative.

**15.10** Use \(\boxed1\) in each off-diagonal position.

**15.11** \(-I_2\) has determinant 1 but quadratic form −x² − y², negative away from zero.

**15.12** \(\boxed{1/2}\) horizontally and \(\boxed1\) vertically.

**15.13** \(\boxed{(1,0)}\) or its negative. For unit v, \(9v_1^2+v_2^2\le9\).

**15.14** Uncentred data include displacement of the mean from the origin, and changing units changes squared spread and the dominant directions.

**15.15** \(\boxed{3,1}\).

**15.16** \(\boxed{(1,1)/\sqrt2,\ (1,-1)/\sqrt2}\).

**15.17** \(2(x+y/2)^2+(3/2)y^2\). Both terms are nonnegative; both vanish only at x = y = 0.

**15.18** Symmetry gives \(\lambda u^Tv=(Au)^Tv=u^TAv=\mu u^Tv\). Since λ ≠ μ, uᵀv = 0.

**15.19** **Negative definite**, since both eigenvalues are negative.

**15.20** The scalar xᵀAx equals its transpose xᵀAᵀx. Averaging these equal scalars gives the identity.


---

## Chapter 16



**16.R1** \(\boxed{2\text{ by }2}\).

**16.R2** Its quadratic form is a squared norm, so it is positive semidefinite; the spectral theorem makes its eigenvalues nonnegative.

**16.R3** It preserves them.

**16.G1** Singular values \(\boxed{4,2}\), the square roots of eigenvalues 16 and 4 of AᵀA. A reflection handles the negative sign; stretch magnitudes are nonnegative.

**16.G2** Closest output \(\boxed{(4,0)}\). All minimisers are \(\boxed{(4-t,t)}\). Their minimum-norm member is \(\boxed{(2,2)}\), splitting the required sum equally.

**16.01** \(\boxed{5,2}\).

**16.02** \(\boxed{3,0}\).

**16.03** \(\boxed2\), the number of positive singular values.

**16.04** \(6/2=\boxed3\).

**16.05** \(\sqrt{9+16}=\boxed5\).

**16.06** The largest singular value is \(\boxed4\).

**16.07** They are defined as nonnegative square roots of AᵀA eigenvalues.

**16.08** Input and output use separate orthogonal bases of their respective dimensions, joined by rectangular Σ.

**16.09** A may send a perpendicular input direction to a different output direction. Eigenvectors require remaining on the same line in one square space; singular vectors do not.

**16.10** Use the nonnegative magnitude \(\boxed4\); any reversal belongs in orthogonal direction choices.

**16.11** Changing units rescales entries and singular values. A cutoff must account for relative scale, data uncertainty, and arithmetic precision.

**16.12** Approximation diag(5,0). Both errors are \(\boxed2\), the one discarded singular value.

**16.13** \(5(100+80+1)=\boxed{905}\) scalars versus \(\boxed{8,000}\), before overhead.

**16.14** First solution \(\boxed{(1,2)}\); perturbed solution \(\boxed{(1,3)}\). Target error 0.001 causes coefficient change 1.

**16.15** \(\boxed{\sqrt2,0}\), since BᵀB has eigenvalues 2 and 0.

**16.16** \(\boxed{(1,1)}\). It produces closest output (2,0), and has smallest length among inputs summing to 2.

**16.17** \(\sqrt{3^2+1^2}=\boxed{\sqrt{10}}\).

**16.18** All singular values scale by |c|, because \((cA)^T(cA)=c^2A^TA\). The ratio of largest to smallest is unchanged.

**16.19** Small singular values can allow large coefficient changes with tiny output changes. Model noise and nearly invisible directions may make recovery sensitive.

**16.20** Write x = (1+t,1−t), which parameterises x₁ + x₂ = 2. Its squared norm is \(2+2t^2\), uniquely minimised at t = 0, giving (1,1).
