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

<!-- SOLUTIONS -->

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
