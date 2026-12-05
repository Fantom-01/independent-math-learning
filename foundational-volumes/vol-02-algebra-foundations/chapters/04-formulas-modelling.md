# 4. Formulas, Rearrangement, and Modelling

**Starting point:** Substitution, expansion, and linear equations (Chapters 1–3).

**Destination:** Change the subject of a formula, state necessary restrictions, and build and interpret simple algebraic models.

## Readiness check

- **4.R1:** Solve \(3x+4=19\).
- **4.R2:** Expand \(2(a+b)\).
- **4.R3:** Calculate \(18\div0.6\).

Review Chapters 2–3 or decimal division if needed.

## 4.1 A formula records a relationship

The formula \(A=lw\) relates a rectangle's area, length, and width. The letters are not all unknown in every use. If two values are given, the formula may determine the third.

The **subject** is the variable isolated on one side. In \(A=lw\), \(A\) is the subject.

To make \(w\) the subject, divide both sides by \(l\):

\[
w=\frac Al,\qquad l\ne0.
\]

In a physical rectangle, \(l>0\), so the restriction is already satisfied. In a purely algebraic statement, it must be stated.

Changing the subject does not change the relationship when the steps are reversible and their conditions hold.

## 4.2 Reverse the outermost operation first

### Worked example: make \(x\) the subject of \(y=3x+7\)

Subtract 7, then divide by 3:

\[
y-7=3x,\qquad x=\frac{y-7}{3}.
\]

The entire difference \(y-7\) is divided by 3. The answer is not \(y-7/3\).

### Worked example: make \(h\) the subject of \(V=abh\)

Divide by the whole factor \(ab\):

\[
h=\frac{V}{ab},\qquad ab\ne0.
\]

If \(a\) or \(b\) were zero, the formula would instead give \(V=0\) independently of \(h\). There would be no unique rearranged value of \(h\).

:::figure inverse-chain
To recover x from 3x + 7, reverse the last operation first: subtract 7, then divide by 3.
:::

### Guided practice

- **4.G1:** Make \(x\) the subject of \(y=5x-4\). State why division is permitted.

## 4.3 Fractions and grouped numerators

### Worked example: \(v=(s-u)/t\), make \(s\) the subject

The formula requires \(t\ne0\). Multiply by \(t\), then add \(u\):

\[
vt=s-u,\qquad s=vt+u.
\]

The new expression can be evaluated even at \(t=0\), but that does not make it an equivalent version of the **original fraction formula** there. Carry the original domain into the result.

### Worked example: \(P=2l+2w\), make \(l\) the subject

\[
P-2w=2l,\qquad l=\frac{P-2w}{2}=\frac P2-w.
\]

Both forms are equivalent. Which is more convenient depends on the calculation.

## 4.4 When the subject occurs more than once

Suppose \(y=ax+bx\). Both terms contain \(x\), so distribution in reverse gives:

\[
y=(a+b)x.
\]

Therefore:

\[
x=\frac{y}{a+b},\qquad a+b\ne0.
\]

Here **factorising** means rewriting a sum as a product. Chapter 7 develops it further. Without first collecting the copies of \(x\), there is no single numerical factor to divide out.

If \(a+b=0\), the original relationship becomes \(y=0\). When \(y=0\), every \(x\) works; when \(y\ne0\), none does. The formula for a unique \(x\) cannot cover both situations by dividing by zero.

### Guided practice

- **4.G2:** Make \(x\) the subject of \(p=4x+kx\). State the restriction and explain the special case \(k=-4\).

## 4.5 Build a model in four decisions

1. **Define the quantities and units.**
2. **Choose the relationship and state its assumptions.**
3. **Translate the relationship into algebra.**
4. **Interpret and check the result in context.**

### Worked example: break-even sales

A seller spends ₦12,000 preparing a stall. Each item costs a further ₦400 to supply and sells for ₦700. Let \(n\) be the number sold, assuming all supplied items are sold, with no other costs.

Cost in naira: \(12000+400n\). Revenue in naira: \(700n\). **Profit** is revenue minus cost:

\[
700n-(12000+400n)=300n-12000.
\]

Breaking even means profit is zero:

\[
300n-12000=0,\qquad n=40.
\]

At 40 items, both cost and revenue are ₦28,000. For fewer items, the model gives a loss; for more, a profit. Real sales may introduce unsold stock or changing unit prices, so the assumptions matter.

## 4.6 Units can diagnose a formula

Average speed is distance divided by elapsed time:

\[
v=\frac dt,\qquad t>0.
\]

If distance is in kilometres and time in hours, the result is km/h. Rearranging gives \(d=vt\).

A proposed formula \(d=v+t\) combines km/h and hours by addition, which does not produce a distance. Unit checking can expose this before any numerical substitution.

Matching units is necessary, not sufficient: a formula \(d=2vt\) has distance units but would still be wrong for the stated constant-speed relationship. A sensible-looking unit does not prove the numerical rule.

## Chapter summary

Treat rearrangement like solving, but retain other letters. Reverse operations in order, divide only by nonzero factors, and preserve original restrictions. A useful model defines quantities, units, assumptions, and the meaning of its answer.

## Independent exercises

### A. Fluency

- **4.01:** Make \(x\) the subject of \(y=4x+9\).
- **4.02:** Make \(r\) the subject of \(C=2pr\), with \(p\ne0\).
- **4.03:** Make \(h\) the subject of \(A=bh/2\), with \(b\ne0\).
- **4.04:** Make \(u\) the subject of \(v=u+at\).
- **4.05:** Make \(t\) the subject of \(d=vt\), stating a restriction.
- **4.06:** Make \(x\) the subject of \(y=(x-3)/5\).

### B. Understanding

- **4.07:** Why must a rearrangement involving division by a variable state a nonzero condition?
- **4.08:** Explain why \(y=(x+2)/3\) rearranges to \(x=3y-2\), not \(x=3(y-2)\).
- **4.09:** Does matching the expected units prove a model correct? Explain.

### C. Error analysis

- **4.10:** A learner rearranges \(y=2x+6\) as \(x=y-3\). Correct it.
- **4.11:** A learner rearranges \(q=ax+bx\) as \(x=q/a+b\). Correct it and state the restriction.

### D. Applications

- **4.12:** A fixed fee of ₦1,200 plus ₦250 per item gives a bill of ₦3,200. Find the item count.
- **4.13:** A rectangle has area \(45\text{ m}^2\) and length 7.5 m. Use a rearranged formula to find its width.
- **4.14:** A business has fixed cost ₦9,000, variable cost ₦200 per item, and selling price ₦500 per item. Find its break-even sales count under the same assumptions as the worked example.

### E. Transfer and review

- **4.15:** Make \(x\) the subject of \(q=3x+cx\), and state the condition.
- **4.16:** Make \(b\) the subject of \(P=2a+2b\).
- **4.17:** If \(y=3x+7\), use the rearranged formula to find \(x\) when \(y=-2\).
- **4.18:** A constant-speed model is \(d=vt\). Find \(t\) for \(d=150\) km and \(v=60\) km/h.
- **4.19:** For \(q=(a+b)x\), describe the solutions for \(x\) when \(a+b=0\), considering both possible types of \(q\).

### F. Optional challenge

- **4.20:** Make \(x\) the subject of \(y=(2x-1)/(x+3)\). Start with the original restriction, and identify any further restriction on \(y\). Check whether your answer can ever give the excluded value of \(x\).

<!-- SOLUTIONS -->

**4.R1** \(3x=15\), hence \(\boxed{x=5}\).

**4.R2** \(\boxed{2a+2b}\).

**4.R3** Scale both by 10: \(180\div6=\boxed{30}\).

**4.G1** Add 4 and divide by 5: \(\boxed{x=(y+4)/5}\). The divisor is the known nonzero number 5.

**4.G2** \(p=(4+k)x\), so \(\boxed{x=p/(4+k)}\), provided \(k\ne-4\). If \(k=-4\), the original equation is \(p=0\): every real \(x\) works when \(p=0\), and none when \(p\ne0\).

**4.01** \(y-9=4x\), so \(\boxed{x=(y-9)/4}\).

**4.02** Divide by \(2p\): \(\boxed{r=C/(2p)}\). The given \(p\ne0\) ensures the divisor is nonzero.

**4.03** Multiply by 2 and divide by \(b\): \(\boxed{h=2A/b}\).

**4.04** Subtract \(at\): \(\boxed{u=v-at}\).

**4.05** \(\boxed{t=d/v}\), requiring \(\boxed{v\ne0}\).

**4.06** Multiply by 5 and add 3: \(\boxed{x=5y+3}\).

**4.07** Division by zero is undefined. If the divisor can vanish, that case may instead give no solution or several solutions, so a single divided expression cannot represent it.

**4.08** The complete sum \(x+2\) is divided by 3. Undo that division first: \(3y=x+2\). Then subtract 2 to get \(x=3y-2\). Subtracting 2 before undoing the division would reverse the operations in the wrong order.

**4.09** **No.** For example, \(d=vt\) and \(d=2vt\) both have distance units, but they cannot both describe the same stated constant-speed relationship.

**4.10** First \(y-6=2x\), then \(\boxed{x=(y-6)/2=y/2-3}\). The learner failed to divide the \(y\) term by 2.

**4.11** Factor \(x\): \(q=(a+b)x\). Thus \(\boxed{x=q/(a+b)}\), with \(\boxed{a+b\ne0}\).

**4.12** \(1200+250n=3200\), so \(250n=2000\), giving \(\boxed{8\text{ items}}\).

**4.13** \(w=A/l=45/7.5=\boxed{6\text{ m}}\).

**4.14** Profit \(=500n-(9000+200n)=300n-9000\). Set to zero: \(\boxed{n=30\text{ items}}\).

**4.15** \(q=(3+c)x\), giving \(\boxed{x=q/(3+c)}\), provided \(\boxed{c\ne-3}\).

**4.16** \(P-2a=2b\), so \(\boxed{b=(P-2a)/2=P/2-a}\).

**4.17** \(x=(y-7)/3=(-2-7)/3=\boxed{-3}\).

**4.18** \(t=d/v=150/60=\boxed{2.5\text{ hours}}\).

**4.19** The equation reduces to \(q=0\). If \(q=0\), **every real \(x\)** is allowed. If \(q\ne0\), **no \(x\)** works.

**4.20** Initially \(x\ne-3\). Multiply by \(x+3\): \(yx+3y=2x-1\). Collect \(x\)-terms: \((y-2)x=-1-3y\). Thus

\[
x=\frac{-1-3y}{y-2}=\frac{1+3y}{2-y},\qquad y\ne2.
\]

If \(y=2\), the original multiplication would give \(2x+6=2x-1\), a contradiction. The rearranged value cannot equal \(-3\): that would require \(1+3y=-3(2-y)\), or \(1=-6\). Hence every real \(y\ne2\) produces an allowed \(x\).
