# 6. Decimals

**Starting point:** Place value (Chapter 1) and equivalent fractions and fraction operations (Chapter 5).

**Destination:** Read decimals as fractions, calculate with them, convert familiar fractions, and distinguish exact values from rounded ones.

## Readiness check

- **6.R1:** Simplify \(25/100\).
- **6.R2:** Calculate \(3/10+4/10\).
- **6.R3:** What is the value of 4 in 2,403?

Review Chapter 5 for the first two and Chapter 1 for the third if needed.

## 6.1 Place value continues to the right

In whole numbers, each step right divides a place's value by ten. Continue beyond ones:

| Tens | Ones | Decimal point | Tenths | Hundredths | Thousandths |
|---|---|---|---|---|---|
| 10 | 1 | . | \(1/10\) | \(1/100\) | \(1/1,000\) |

The **decimal point** marks the boundary between ones and tenths. It is not a multiplication sign.

\[
2.47=2+\frac4{10}+\frac7{100}.
\]

Read 2.47 as “two point four seven.” It contains 247 hundredths, not 247 tenths.

:::figure decimal-grid
A whole divided into 100 equal squares. Twenty-five shaded squares represent 25/100, written 0.25.
:::

### Worked example: why \(0.4=0.40\)

Four tenths is forty hundredths:

\[
0.4=\frac4{10}=\frac{40}{100}=0.40.
\]

Zeros added at the **right end of a decimal's fractional part** do not change its value. But a zero inserted just after the decimal point does: \(0.04\) is four hundredths, one tenth of 0.4.

Money often uses two decimal places: ₦3.50 and ₦3.5 name the same monetary amount.

## 6.2 Comparing decimals

Align decimal points, add trailing zeros if useful, then compare equal place values.

### Worked example: compare 0.8 and 0.75

Write \(0.8=0.80\). Eighty hundredths exceeds seventy-five hundredths, so \(0.8>0.75\). A longer string of digits does not necessarily mean a larger decimal.

Between 0.4 and 0.5 lies 0.45. Between 0.40 and 0.45 lies 0.425. There is no “next decimal” in the way there is a next whole number: finer places create further numbers between.

## 6.3 Addition and subtraction

The columns must represent equal units.

### Worked example: \(3.7+0.46\)

Write 3.70, then add hundredths to hundredths and tenths to tenths:

\[
3.70+0.46=4.16.
\]

Think in hundredths: 370 hundredths plus 46 hundredths makes 416 hundredths.

For \(5-2.38\), write 5.00. Subtracting gives 2.62. Regrouping across the point uses the same base-ten exchanges as before: one whole becomes ten tenths.

### Guided practice

- **6.G1:** Calculate \(4.08+2.7\), then \(6-4.08\). Align the decimal places.

## 6.4 Multiplication and the size of the unit

### Worked example: \(0.3\times0.4\)

Three tenths times four tenths is twelve hundredths:

\[
0.3\times0.4=\frac3{10}\times\frac4{10}=\frac{12}{100}=0.12.
\]

This explains the familiar method of multiplying the digit strings and then placing the decimal point. The unit has become hundredths, not tenths.

For \(1.2\times0.35\), write fractions:

\[
\frac{12}{10}\times\frac{35}{100}
=\frac{420}{1,000}=0.420=0.42.
\]

The first factor has one decimal place and the second has two, so the product is initially expressed in thousandths. Three decimal places are needed before optional trailing zeros are removed.

Multiplication by 10 moves each digit into a place worth ten times as much: \(0.47\times10=4.7\). Saying “move the point” is a visual shortcut; it is the values of the digits that change.

## 6.5 Division: rescale both amounts

### Worked example: \(4.8\div0.6\)

How many six-tenths-sized groups fit in forty-eight tenths? Eight:

\[
4.8\div0.6=48\div6=8.
\]

Multiplying **both** dividend and divisor by 10 preserves the number of groups. Multiplying only one changes the quotient.

For \(3.15\div0.05\), multiply both by 100:

\[
3.15\div0.05=315\div5=63.
\]

For division by a whole number, share by place value. In \(7.2\div3\), seven wholes give two wholes each, with one whole left. Exchange that whole for ten tenths; add the original two tenths to make twelve tenths. Shared among three, that is four tenths each. Answer: 2.4.

### Guided practice

- **6.G2:** Calculate \(1.44\div0.12\). Explain which common scale factor makes the divisor a whole number.

## 6.6 Fractions, exact decimals, and repeating decimals

A decimal can be written as a fraction using its place value:

\[
0.125=\frac{125}{1,000}=\frac18.
\]

To turn a fraction into a decimal, divide numerator by denominator. For \(3/4\), first divide 3 wholes among 4: none each, with 3 wholes left. Exchange for 30 tenths. Each gets 7 tenths, leaving 2 tenths. Exchange those for 20 hundredths, giving 5 hundredths each. Thus \(3/4=0.75\).

Some divisions do not finish. Sharing one whole among three produces three tenths each, then three hundredths each, then three thousandths each, forever:

\[
\frac13=0.333\ldots.
\]

The dots mean that the 3s continue indefinitely. Writing \(1/3=0.33\) is incorrect: 0.33 is only an approximation. Use \(1/3\approx0.33\) to two decimal places.

Other useful exact pairs are \(1/2=0.5,\ 1/4=0.25,\ 1/5=0.2,\ 1/8=0.125\).

## 6.7 Rounding decimals

The same nearest-value idea from Chapter 1 applies.

### Worked example: round 2.746 to two decimal places

Two decimal places means hundredths. The neighbouring hundredths are 2.74 and 2.75. The number is nearer 2.75, so \(2.746\approx2.75\).

The third decimal digit, 6, tells us to round upward. If it were 0–4, we would keep 2.74. At an exact halfway value such as 2.745, this book chooses 2.75.

Rounding can carry: 1.995 to two decimal places is 2.00. Preserve the two zeros when the requested precision matters.

For several steps, keep exact fractions or extra decimal digits where possible and round at the end. Early rounding can accumulate error.

**Computing connection:** Many programming languages store ordinary decimal inputs using binary approximations. A display such as \(0.1+0.2=0.30000000000000004\) in some software reflects representation limits, not a change in exact decimal arithmetic.

## Chapter summary

Decimals extend place value to fractional units. Align places for addition and subtraction. Account for the fractional unit when multiplying; scale both numbers together when dividing. An unfinished decimal may repeat, and a rounded value must be marked as approximate.

## Independent exercises

### A. Fluency

- **6.01:** Write 3.06 as a mixed number in simplest form.
- **6.02:** Put 0.7, 0.07, 0.707, and 0.77 in increasing order.
- **6.03:** Calculate \(2.85+0.9\).
- **6.04:** Calculate \(7-3.46\).
- **6.05:** Calculate \(0.24\times0.5\).
- **6.06:** Calculate \(5.4\div0.09\).

### B. Understanding

- **6.07:** Explain why 0.60 and 0.6 are equal but 0.06 is different.
- **6.08:** Without calculating exactly, should \(4.2\times0.8\) be smaller or larger than 4.2? Why?
- **6.09:** Explain why 0.333 is not exactly one third.

### C. Error analysis

- **6.10:** A learner writes \(1.2+0.35=0.47\), adding 12 and 35. Correct the place-value error.
- **6.11:** A learner changes \(2.4\div0.6\) into \(24\div0.6\). Explain what must also change.

### D. Applications

- **6.12:** Three notebooks cost ₦245.50 each. Find the total cost.
- **6.13:** A 2.5-metre rope is cut into pieces of length 0.25 metre. How many pieces result, assuming no material is lost?
- **6.14:** A runner covers 1.75 km in the morning and 2.6 km in the evening. What is the total?

### E. Transfer and review

- **6.15:** Convert \(7/8\) to a decimal.
- **6.16:** Round 4.995 to two decimal places.
- **6.17:** Find a decimal strictly between 0.3 and 0.31.
- **6.18:** Evaluate \(1/2+0.25\), giving an exact decimal.
- **6.19:** Estimate \(19.8\times0.51\) using 20 and 0.5, then calculate exactly.

### F. Optional challenge

- **6.20:** A learner replaces each of three copies of \(1/3\) by 0.33 before adding. Compare that total with the exact total and explain the discrepancy.

<!-- SOLUTIONS -->

**6.R1** \(25/100=\boxed{1/4}\), dividing numerator and denominator by 25.

**6.R2** \(3/10+4/10=\boxed{7/10}\).

**6.R3** The 4 represents **400**.

**6.G1** \(4.08+2.70=\boxed{6.78}\). Also \(6.00-4.08=\boxed{1.92}\). Check: \(4.08+1.92=6\).

**6.G2** Multiply both amounts by 100: \(1.44\div0.12=144\div12=\boxed{12}\).

**6.01** \(3.06=3+6/100=\boxed{3\frac3{50}}\).

**6.02** Write comparable thousandths: \(0.070<0.700<0.707<0.770\). Thus **0.07, 0.7, 0.707, 0.77**.

**6.03** \(2.85+0.90=\boxed{3.75}\).

**6.04** \(7.00-3.46=\boxed{3.54}\). Check: \(3.46+3.54=7\).

**6.05** \(24/100\times1/2=12/100=\boxed{0.12}\).

**6.06** Scale both by 100: \(540\div9=\boxed{60}\). Check: \(60\times0.09=5.4\).

**6.07** Sixty hundredths is six tenths. Six hundredths is only one tenth of that amount: \(0.06=6/100\), whereas \(0.6=60/100\).

**6.08** **Smaller.** Multiplying a positive amount by 0.8 takes only eight tenths of it.

**6.09** \(0.333=333/1,000\). Multiplying by 3 gives 0.999, not 1. The exact decimal for one third requires infinitely many 3s.

**6.10** Twelve tenths and thirty-five hundredths cannot be added as equal units. Write \(1.20+0.35=\boxed{1.55}\).

**6.11** The divisor must also be multiplied by 10: \(24\div6=\boxed4\). Scaling only the starting amount makes the quotient ten times too large.

**6.12** \(245.50\times3=\boxed{\text{₦}736.50}\). Twice the price is ₦491; one more is ₦736.50.

**6.13** \(2.5\div0.25=250\div25=\boxed{10\text{ pieces}}\).

**6.14** \(1.75+2.60=\boxed{4.35\text{ km}}\).

**6.15** \(7/8=875/1,000=\boxed{0.875}\), multiplying both fraction terms by 125.

**6.16** **5.00**. The value is halfway between 4.99 and 5.00, so use the higher one under our convention.

**6.17** For example, **0.305**: \(0.300<0.305<0.310\).

**6.18** \(1/2=0.5\), so \(0.5+0.25=\boxed{0.75}\).

**6.19** Estimate: \(20\times0.5=10\). Exact: \(19.8\times0.51=10.098\), which is close.

**6.20** The rounded sum is \(0.33+0.33+0.33=0.99\). The exact sum is \(1/3+1/3+1/3=1\). The rounded sum is **0.01 too small** because each approximation omitted part of one third.
