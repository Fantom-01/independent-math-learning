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

<!-- SOLUTIONS -->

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
