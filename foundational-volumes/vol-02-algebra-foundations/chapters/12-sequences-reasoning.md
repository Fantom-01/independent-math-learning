# 12. Sequences and Algebraic Reasoning

**Starting point:** Variables, indices, and equations (Chapters 1–11).

**Destination:** Describe arithmetic and geometric sequences, calculate finite sums, distinguish a rule from a guessed pattern, and use algebra for general arguments.

## Readiness check

- **12.R1:** Solve \(3n+2=20\).
- **12.R2:** Evaluate \(5\cdot2^4\).
- **12.R3:** Expand \((n+1)^2-n^2\).

Review equations, powers, or expansion as needed.

## 12.1 A sequence is an ordered list with a rule

A **sequence** places numbers in order: first term, second term, third term, and so on. We write \(a_n\) for the term in position \(n\). The subscript is a label, not an exponent or a multiplier.

Here positions are positive integers \(n=1,2,3,\ldots\), unless another starting point is explicitly given.

For \(a_n=2n+1\), substitution gives:

\[
a_1=3,\quad a_2=5,\quad a_3=7.
\]

An **explicit rule** calculates a term directly from its position. A **recurrence** calculates later terms from earlier ones, together with a starting value.

For example, \(a_1=3,\ a_{n+1}=a_n+2\) describes the same sequence. Without the initial value, “add 2 each time” describes many possible sequences.

:::figure sequence-steps
Starting at 3 and repeatedly adding 2 gives 3, 5, 7, 9. The arrow labels describe the change, not the term values.
:::

## 12.2 Arithmetic sequences have a constant difference

In an **arithmetic sequence**, each term increases by the same number \(d\), the **common difference**. The difference may be negative or zero.

To get from term 1 to term \(n\), take \(n-1\) steps:

\[
a_n=a_1+(n-1)d.
\]

### Worked example: \(7,11,15,19,\ldots\), assuming the arithmetic rule

Here \(a_1=7,\ d=4\), so:

\[
a_n=7+4(n-1)=4n+3.
\]

The 20th term is \(4(20)+3=83\).

To ask whether 99 appears, solve \(4n+3=99\). This gives \(n=24\), a valid positive integer, so 99 is the 24th term.

For 100, the same calculation gives \(n=97/4=24.25\). There is no fractional position in this sequence, so 100 is not a term.

### Guided practice

- **12.G1:** An arithmetic sequence starts at 12 and has common difference \(-3\). Find its explicit rule and its 8th term.

## 12.3 Sum an arithmetic sequence

Let \(S_n\) mean the sum of the first \(n\) terms, with \(n\ge1\). Writing the sum forward and backward pairs each first-plus-last total with the same value:

\[
2S_n=n(a_1+a_n).
\]

Therefore:

\[
S_n=\frac n2(a_1+a_n)
=\frac n2[2a_1+(n-1)d].
\]

This works for odd \(n\) too: the doubled sum has \(n\) equal pairs, so division by 2 is still valid.

:::figure arithmetic-pairs
Writing 2 + 5 + 8 + 11 forward and backward forms four columns, each totalling 13. The doubled sum is 4 × 13, so the original sum is 26.
:::

### Worked example: sum the first 20 terms of \(7,11,15,\ldots\)

We already found \(a_{20}=83\):

\[
S_{20}=\frac{20}{2}(7+83)=10(90)=900.
\]

The average of the first and last terms is 45. With 20 evenly spaced terms, that gives the same total \(20\times45\).

## 12.4 Geometric sequences have a constant multiplying factor

In a **geometric sequence**, each term is multiplied by the same **common ratio** \(r\).

For \(3,6,12,24,\ldots\), the first term is 3 and \(r=2\). There are \(n-1\) multiplications before position \(n\):

\[
a_n=a_1r^{n-1}.
\]

The displayed formula assumes \(r\ne0\). If \(r=0\), handle the sequence directly as \(a_1,0,0,\ldots\), avoiding \(0^0\) at the first position.

A negative ratio alternates signs. With \(a_1=2,\ r=-3\), the sequence is \(2,-6,18,-54,\ldots\). A positive ratio below 1 gives decay: \(80,40,20,10,\ldots\) has \(r=1/2\).

If the terms used for division are nonzero, dividing a term by its predecessor finds the ratio. A sequence of all zeros does not determine a unique ratio by that division.

### Worked example: a compound-growth sequence

A balance is ₦5,000 at the beginning, and grows by 10% at each year-end. If \(a_1=5000\) is the starting balance, then \(a_n=5000(1.1)^{n-1}\).

After 3 full years, use **term 4**, not term 3: \(5000(1.1)^3=\text{₦}6,655\). State whether the index counts positions or elapsed periods.

### Guided practice

- **12.G2:** A geometric sequence has \(a_1=4,\ r=3\). Find its rule and its 5th term.

## 12.5 Sum a finite geometric sequence

To derive the formula, first take \(r\ne0,1\) and write:

\[
S_n=a_1+a_1r+\cdots+a_1r^{n-1}.
\]

Multiply by \(r\), then subtract. The middle terms cancel:

\[
(1-r)S_n=a_1-a_1r^n.
\]

Thus:

\[
S_n=\frac{a_1(1-r^n)}{1-r},\qquad r\ne1.
\]

When \(r=0\), only the first term contributes, so \(S_n=a_1\); the displayed closed formula also gives this result. When \(r=1\), every term is \(a_1\), so \(S_n=na_1\). Do not substitute 1 into a formula whose denominator then vanishes.

### Worked example: \(3+6+12+24+48\)

\[
S_5=\frac{3(1-2^5)}{1-2}=93.
\]

Direct addition checks it: \(3+6+12+24+48=93\).

An alternative notation is \(\sum_{k=1}^{n}a_k\), read “the sum of \(a_k\) from \(k=1\) to \(n\).” The sigma symbol \(\sum\) instructs addition; the index \(k\) runs through the integer positions.

## 12.6 A finite pattern does not force a unique continuation

The terms \(1,2,3\) might continue with 4 under rule \(a_n=n\). But consider:

\[
a_n=n+(n-1)(n-2)(n-3).
\]

At \(n=1,2,3\), the product contains a zero factor, so the same first three values appear. At \(n=4\), the value is \(4+6=10\).

“Find the next term” needs an assumed rule or a request for a plausible pattern, not a claim that a finite list logically determines every future term.

**Computing connection:** A recurrence resembles an iterative update. To compute term \(n\) from \(a_1\), perform \(n-1\) updates. An off-by-one error confuses the initial state with the first update. The explicit formula gives an independent check.

## 12.7 Algebra as a general argument

An example checks one input. An algebraic proof explains why all inputs satisfying its assumptions work.

### Worked example: two odd integers sum to an even integer

Write the odd integers as \(2m+1\) and \(2n+1\), where \(m,n\) are integers. Then:

\[
(2m+1)+(2n+1)=2(m+n+1).
\]

Since \(m+n+1\) is an integer, the sum is divisible by 2. The argument covers every allowed pair, not just a few positive examples.

The form of the numbers is the key. Introducing letters does not automatically make an argument general if the reasoning still assumes a special case.

## Chapter summary

Distinguish term position from elapsed updates. Arithmetic sequences add a fixed difference; geometric sequences multiply by a fixed ratio. Finite sums follow from pairing or cancellation. State the rule, respect special ratios, and use algebra to justify claims rather than merely extend a guessed pattern.

## Independent exercises

### A. Fluency

- **12.01:** Find the 10th term of the arithmetic sequence \(5,8,11,\ldots\).
- **12.02:** Find an explicit rule for the arithmetic sequence \(20,16,12,\ldots\).
- **12.03:** Sum the first 15 terms of \(2,5,8,\ldots\), assuming the arithmetic rule.
- **12.04:** Find the 6th term of the geometric sequence \(3,6,12,\ldots\).
- **12.05:** Find an explicit rule for the geometric sequence \(81,27,9,\ldots\).
- **12.06:** Sum the first 4 terms of \(5,10,20,\ldots\), assuming the geometric rule.

### B. Understanding

- **12.07:** Can a nonzero constant sequence be both arithmetic and geometric? State its difference and ratio.
- **12.08:** Why does the arithmetic nth-term formula use \(n-1\), not \(n\)?
- **12.09:** Does a finite list uniquely determine its next term? Explain.

### C. Error analysis

- **12.10:** A learner finds term 5 of \(2,6,18,\ldots\) as \(2\cdot3^5\). Correct the index.
- **12.11:** A learner substitutes \(r=1\) into the geometric-sum formula and reports \(0/0=0\). Correct the case.

### D. Applications

- **12.12:** You save ₦500 in week 1 and ₦100 more each subsequent week. Find the week-10 deposit and the total deposited over 10 weeks.
- **12.13:** A balance starts at ₦10,000 and grows by 5% at each year-end. Find the balance after 2 full years.
- **12.14:** A machine produces 4 units in round 1 and doubles output each round. Find round-6 output and total output over six rounds.

### E. Transfer and review

- **12.15:** Is 74 a term of the arithmetic sequence with \(a_n=5n-1\)? If so, identify its position.
- **12.16:** List the first four terms of \(a_1=2,\ a_{n+1}=a_n+5\), and give an explicit rule.
- **12.17:** Find term 4 of a geometric sequence with \(a_1=3,\ r=-2\).
- **12.18:** Prove algebraically that the sum of two even integers is even.
- **12.19:** Interpret and evaluate \(\sum_{k=1}^{4}(2k+1)\).

### F. Optional challenge

- **12.20:** Show that \(1+3+5+\cdots+(2n-1)=n^2\) for positive integers \(n\), using the arithmetic-sum formula. Explain why this covers all allowed \(n\).

<!-- SOLUTIONS -->

**12.R1** \(3n=18\), so \(\boxed{n=6}\).

**12.R2** \(5\cdot16=\boxed{80}\).

**12.R3** \(n^2+2n+1-n^2=\boxed{2n+1}\).

**12.G1** \(a_n=12-3(n-1)=\boxed{15-3n}\). The 8th term is \(15-24=\boxed{-9}\).

**12.G2** \(a_n=\boxed{4\cdot3^{n-1}}\). Term 5 is \(4\cdot3^4=\boxed{324}\).

**12.01** \(a_{10}=5+9(3)=\boxed{32}\).

**12.02** \(a_n=20-4(n-1)=\boxed{24-4n}\).

**12.03** Term 15 is \(2+14(3)=44\). Sum \(=15(2+44)/2=\boxed{345}\).

**12.04** \(a_6=3\cdot2^5=\boxed{96}\).

**12.05** \(a_n=\boxed{81(1/3)^{n-1}}\).

**12.06** \(5+10+20+40=\boxed{75}\), also \(5(1-2^4)/(1-2)\).

**12.07** **Yes.** A repeated nonzero value has arithmetic difference **0** and geometric ratio **1**.

**12.08** The first term is already present before any steps. Reaching position \(n\) from position 1 takes \(n-1\) changes.

**12.09** **No, without a specified rule.** Different rules can match all listed positions and differ later, as the chapter's polynomial example shows.

**12.10** There are four multiplications after term 1, so \(a_5=\boxed{2\cdot3^4=162}\).

**12.11** The displayed quotient is undefined at \(r=1\), not zero. Use the constant-sequence case: \(\boxed{S_n=na_1}\).

**12.12** Week 10: \(500+9(100)=\boxed{\text{₦}1,400}\). Total: \(10(500+1400)/2=\boxed{\text{₦}9,500}\).

**12.13** \(10000(1.05)^2=\boxed{\text{₦}11,025}\). Two complete growth steps are required.

**12.14** Round 6: \(4\cdot2^5=\boxed{128}\). Total: \(4(1-2^6)/(1-2)=\boxed{252\text{ units}}\).

**12.15** Solve \(5n-1=74\): \(5n=75\), so \(\boxed{n=15}\), a valid positive integer.

**12.16** Terms: \(\boxed{2,7,12,17}\). Rule: \(a_n=2+5(n-1)=\boxed{5n-3}\).

**12.17** \(a_4=3(-2)^3=\boxed{-24}\).

**12.18** Write them \(2m\) and \(2n\) with integers \(m,n\). Their sum is \(2(m+n)\), twice an integer, hence even.

**12.19** Substitute \(k=1,2,3,4\) and add: \(3+5+7+9=\boxed{24}\).

**12.20** There are \(n\) terms, first 1 and last \(2n-1\), with common difference 2. Thus

\[
S_n=\frac n2[1+(2n-1)]=\frac n2(2n)=\boxed{n^2}.
\]

The arithmetic-sum rule is valid for every positive integer \(n\), and no particular value was assumed, so the argument covers the whole stated domain.
