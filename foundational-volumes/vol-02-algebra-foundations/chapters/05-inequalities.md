# 5. Inequalities and Solution Sets

**Starting point:** Signed numbers and solving linear equations (Chapter 3).

**Destination:** Solve and represent linear inequalities, justify sign reversal, and interpret boundaries and whole-number restrictions.

## Readiness check

- **5.R1:** Which is greater, \(-2\) or \(-7\)?
- **5.R2:** Solve \(-3x=12\).
- **5.R3:** Simplify \(2(x+1)-x\).

Review negative-number order or Chapters 2–3 if needed.

## 5.1 A condition can allow a range

The equation \(x+3=8\) selects one value, 5. The inequality \(x+3<8\) selects every real \(x\) less than 5.

The symbols mean:

| Symbol | Meaning |
|---|---|
| \(<\) | Less than |
| \(>\) | Greater than |
| \(\le\) | Less than or equal to |
| \(\ge\) | Greater than or equal to |

“At most” means \(\le\); “at least” means \(\ge\). “More than” and “less than” exclude the boundary.

A **solution set** contains all allowed values satisfying a condition. For \(x<5\), 4.9 and \(-100\) are solutions, but 5 is not.

On a number line:

- An **open circle** excludes the endpoint.
- A **filled circle** includes it.
- A ray shows all values in a direction, not just the labelled integers.

:::figure inequality-rays
The upper line represents x < 3 and excludes 3. The lower line represents x ≥ −1 and includes −1.
:::

## 5.2 Adding and positive scaling preserve order

If \(2<5\), adding 3 gives \(5<8\). Both positions shift equally. Subtracting the same amount also preserves their order.

Multiplying or dividing both sides by the same **positive** number preserves order.

### Worked example: \(3x+2\le14\)

Subtract 2, then divide by positive 3:

\[
3x\le12,\qquad x\le4.
\]

The endpoint is included. Substituting \(x=4\) gives equality \(14\le14\), which is true.

Try an interior value such as \(x=0\): \(2\le14\). Try an excluded value such as \(x=5\): \(17\le14\) is false. These checks support the direction of the solution.

## 5.3 Negative scaling reverses order

Start with \(2<5\). Multiply both sides by \(-1\): the values become \(-2\) and \(-5\). Now \(-2>-5\).

Multiplication by a negative number reverses positions on the number line and scales distances. Therefore multiplying or dividing both sides of an inequality by a negative number **reverses the inequality sign**.

:::figure order-reflection
Reflection through zero sends 2 < 5 to −2 > −5. The rightmost of the reflected values is −2.
:::

### Worked example: \(-2x+3>11\)

Subtract 3:

\[
-2x>8.
\]

Divide by \(-2\), reversing \(>\) to \(<\):

\[
x<-4.
\]

Check \(x=-5\): \(10+3>11\) is true. The endpoint \(-4\) gives 11, so is excluded.

Do not multiply or divide by an expression whose sign is unknown and simply choose one direction. If the expression might be positive, negative, or zero, separate cases are needed. This chapter avoids that complication by using known numerical divisors.

### Guided practice

- **5.G1:** Solve \(7-3x\le16\). State exactly where the direction reverses.

## 5.4 Compound inequalities: “and” versus “or”

\[
-2<x\le4
\]

means **both** \(x>-2\) and \(x\le4\). It describes the interval between the boundaries, excluding the left and including the right.

### Worked example: \(1<2x+3\le9\)

Subtract 3 from **all three parts**:

\[
-2<2x\le6.
\]

Divide all three by positive 2:

\[
-1<x\le3.
\]

The allowed integer values are 0, 1, 2, and 3, but the real solution set also includes numbers such as \(-0.5\) and 2.7.

In contrast, “\(x<-2\) **or** \(x>4\)” describes two outside regions. A value need satisfy only one condition. The words are not interchangeable.

:::figure compound-interval
The upper line is −2 < x ≤ 4, an inside interval. The lower line is x < −2 or x > 4, two outside rays. Different endpoint inclusions follow the symbols.
:::

### Guided practice

- **5.G2:** Solve \(-3\le2x+1<7\), and list its integer solutions.

## 5.5 Restrictions from the situation

### Worked example: a budget

You have ₦5,000. Delivery is ₦800 and each item costs ₦600. Let \(n\) be the number of items:

\[
800+600n\le5000.
\]

Subtract 800 and divide by 600: \(n\le7\).

The situation also requires \(n\) to be a nonnegative integer. Thus \(n=0,1,\ldots,7\), assuming the fixed delivery fee applies to the model. The maximum is **7 items**.

If the algebraic bound were \(n\le7.4\), the maximum whole-item count would still be 7. Rounding 7.4 to 7 is not the fundamental rule: we need the largest allowed integer that stays within the budget.

For “at least enough containers,” the direction changes. If \(12n\ge53\), then \(n\ge53/12\), and the least whole number is 5.

## 5.6 When the variable disappears

For \(2x+1<2x+4\), subtracting \(2x\) gives \(1<4\), true for every real \(x\).

For \(3x+5\le3x+2\), it gives \(5\le2\), false for every real \(x\). There is no solution.

As with equations, disappearance of the variable is not a reason to report zero. Interpret the statement that remains.

## 5.7 Absolute value describes a distance

The distance between \(x\) and a fixed number \(c\) is \(\lvert x-c\rvert\). Distance is nonnegative, regardless of which number is farther right.

### Worked example: \(\lvert x-2\rvert\le3\)

The condition says that \(x\) is at most three units away from 2. Moving three units left reaches \(-1\); moving three right reaches 5. Therefore:

\[
-1\le x\le5.
\]

Algebraically, the same inside condition is \(-3\le x-2\le3\); add 2 to all parts.

In contrast, \(\lvert x-2\rvert>3\) means farther than three units away: \(x<-1\) **or** \(x>5\). The equality \(\lvert x-2\rvert=3\) selects just the two endpoints, \(-1\) and 5.

Do not erase absolute-value bars and keep only one side. A distance condition may describe positions on both sides of its centre.

## Chapter summary

Track strict versus inclusive endpoints. Add or subtract equally, preserve direction under positive scaling, and reverse it under negative scaling. Intersect “and” conditions, distinguish “or,” and apply the domain after solving.

## Independent exercises

### A. Fluency

- **5.01:** Solve \(x+4<9\).
- **5.02:** Solve \(3x-2\ge10\).
- **5.03:** Solve \(-2x<8\).
- **5.04:** Solve \(5-3x\le14\).
- **5.05:** Solve \(2(x+1)>x+5\).
- **5.06:** Solve \(1\le3x+4<10\).

### B. Understanding

- **5.07:** Explain why dividing by \(-2\) reverses an inequality.
- **5.08:** Describe the difference between \(x<2\) and \(x\le2\) on a number line.
- **5.09:** Is \(x<-1\) or \(x>3\) the same condition as \(-1<x<3\)? Explain.

### C. Error analysis

- **5.10:** A learner solves \(-4x\ge12\) as \(x\ge-3\). Correct it.
- **5.11:** A learner says the integer solutions of \(x<3\) are just 0, 1, and 2. What unstated restriction would make that list correct, and what is missing without it?

### D. Applications

- **5.12:** A ₦4,000 budget must cover a ₦500 fee and items at ₦450 each. Find the largest whole number of items affordable.
- **5.13:** A score \(s\) must be at least 50 but below 80. Write a compound inequality.
- **5.14:** Crates hold at most 8 bottles each. Find the minimum crates for 53 bottles using an inequality.

### E. Transfer and review

- **5.15:** Solve \(4x+1<4x+6\).
- **5.16:** Solve \(2x+7\le2x+3\).
- **5.17:** Solve \(x/3-1\ge2\).
- **5.18:** Solve \(-5<1-2x\le3\).
- **5.19:** (a) List all integers satisfying \(-2\le x<2\). (b) Solve \(\lvert x-1\rvert\le2\) over the real numbers.

### F. Optional challenge

- **5.20:** Find all real \(x\) satisfying both \(2x-1\ge5\) and \(7-x>1\). Then state the integer solutions.

<!-- SOLUTIONS -->

**5.R1** **\(-2\)** is greater because it is farther right on the number line.

**5.R2** Divide by \(-3\): \(\boxed{x=-4}\).

**5.R3** \(2x+2-x=\boxed{x+2}\).

**5.G1** Subtract 7: \(-3x\le9\). Divide by negative 3 and reverse: \(\boxed{x\ge-3}\).

**5.G2** Subtract 1: \(-4\le2x<6\). Divide by 2: \(\boxed{-2\le x<3}\). Integers: **\(-2,-1,0,1,2\)**.

**5.01** Subtract 4: \(\boxed{x<5}\).

**5.02** Add 2 and divide by 3: \(\boxed{x\ge4}\).

**5.03** Divide by \(-2\) and reverse: \(\boxed{x>-4}\).

**5.04** Subtract 5: \(-3x\le9\), so \(\boxed{x\ge-3}\).

**5.05** Expand: \(2x+2>x+5\). Subtract \(x\) and 2: \(\boxed{x>3}\).

**5.06** Subtract 4: \(-3\le3x<6\). Divide by 3: \(\boxed{-1\le x<2}\).

**5.07** Negative scaling reflects order through zero. For example, \(2<6\), but dividing by \(-2\) gives \(-1>-3\). The inequality must describe the reflected ordering.

**5.08** Both shade to the left. \(x<2\) has an open endpoint at 2; \(x\le2\) has a filled endpoint and includes 2.

**5.09** **No.** The “or” condition selects outside regions; the chained condition selects the inside. For example, 0 satisfies the inside condition but neither outside condition.

**5.10** Dividing by negative 4 reverses the sign: \(\boxed{x\le-3}\). For instance, \(-4\) works, while 0 does not.

**5.11** The list is correct for **nonnegative integers**. With all integers allowed, \(-1,-2,-3,\ldots\) are solutions too.

**5.12** \(500+450n\le4000\), hence \(n\le3500/450=70/9\). The largest allowed integer is \(\boxed7\). Eight items would cost ₦4,100.

**5.13** \(\boxed{50\le s<80}\).

**5.14** Need \(8n\ge53\), or \(n\ge53/8=6.625\). The minimum whole count is \(\boxed7\).

**5.15** Subtract \(4x\): \(1<6\), always true. **Every real \(x\)** works.

**5.16** Subtract \(2x\): \(7\le3\), false. **No solution.**

**5.17** Add 1 and multiply by 3: \(\boxed{x\ge9}\).

**5.18** Subtract 1: \(-6<-2x\le2\). Dividing by \(-2\) gives \(3>x\ge-1\), normally written \(\boxed{-1\le x<3}\).

**5.19** (a) \(\boxed{-2,-1,0,1}\). The right endpoint 2 is excluded. (b) At most two units from 1 gives \(\boxed{-1\le x\le3}\), including both endpoints.

**5.20** The first condition gives \(x\ge3\); the second gives \(x<6\). Together: \(\boxed{3\le x<6}\). Integer solutions: **3, 4, 5**.
