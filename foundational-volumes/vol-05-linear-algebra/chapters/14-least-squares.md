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

<!-- SOLUTIONS -->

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
