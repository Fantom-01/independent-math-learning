# 11. Exponential Equations and Logarithms

**Starting point:** Index laws, equations, and quadratics (Chapters 3, 6, and 10).

**Destination:** Solve for an exponent, interpret logarithms as inverse questions, use log laws with their domains, and solve simple growth models.

## Readiness check

- **11.R1:** Evaluate \(2^5\).
- **11.R2:** Evaluate \(10^{-2}\).
- **11.R3:** Solve \(x^2-2x-8=0\).

Review Chapters 6 or 10 if needed. A calculator is permitted only where a question requests a decimal approximation.

## 11.1 When the unknown is an exponent

In \(3x=12\), the unknown is multiplied by 3. In \(3^x=12\), it is an exponent. Dividing 12 by 3 does not solve the second equation.

Some exponential equations can be rewritten with the same base.

### Worked example: \(2^{x+1}=16\)

Since \(16=2^4\), we have \(2^{x+1}=2^4\). Powers of base 2 increase as the real exponent increases, so matching powers require matching exponents:

\[
x+1=4,\qquad x=3.
\]

### Worked example: \(3^{2x}=27\)

Write \(27=3^3\), so \(2x=3\), giving \(x=3/2\).

For a positive base \(b\ne1\), powers are one-to-one: different real exponents give different outputs. If \(b>1\), they increase; if \(0<b<1\), they decrease. This is why equating exponents is valid for those bases.

At base 1, every real exponent gives 1, so it cannot identify an exponent uniquely.

## 11.2 A logarithm names the missing exponent

\[
\log_b A=c\quad\text{means exactly}\quad b^c=A.
\]

The base must satisfy \(b>0,\ b\ne1\); the argument \(A\) must be positive. These conditions make the real logarithm a unique inverse question.

Examples:

\[
\log_2 8=3,\qquad\log_{10}0.01=-2,\qquad\log_5 1=0.
\]

A logarithm can be negative: its **argument** cannot be nonpositive in real arithmetic. Confusing those two statements excludes perfectly valid answers such as \(-2\).

:::figure log-machine
Exponentiation sends 3 to 8 in base 2. The logarithm in base 2 sends 8 back to 3.
:::

### Worked example: solve \(\log_2(x-1)=3\)

First require \(x-1>0\), so \(x>1\). Translate:

\[
x-1=2^3=8,\qquad x=9.
\]

Check: \(\log_2(9-1)=\log_2 8=3\), and the domain is satisfied.

### Guided practice

- **11.G1:** Solve \(\log_3(x+2)=2\). State the domain before solving.

## 11.3 Log laws come from index laws

For \(M,N>0\) and a valid common base:

\[
\log_b(MN)=\log_b M+\log_b N,
\]

\[
\log_b(M/N)=\log_b M-\log_b N.
\]

Why? If \(M=b^u\) and \(N=b^v\), then \(MN=b^{u+v}\) and \(M/N=b^{u-v}\). Taking the base-\(b\) exponent gives the stated sum or difference.

For positive \(M\) and real \(k\):

\[
\log_b(M^k)=k\log_b M.
\]

The base and domain conditions remain part of these statements.

### Worked example: combine \(\log_2 3+\log_2 8\)

The sum is \(\log_2(24)\), not \(\log_2(11)\). The product law combines a sum of logs into the log of a **product**.

There is no general rule \(\log_b(M+N)=\log_b M+\log_b N\).

### A subtle square

\(\log_b(x^2)\) is defined for every real \(x\ne0\), because \(x^2>0\). But \(2\log_b x\) is defined only for \(x>0\).

For the broader domain, the correct identity is:

\[
\log_b(x^2)=2\log_b\lvert x\rvert,\qquad x\ne0.
\]

Simplifying a formula must not silently change its domain.

## 11.4 Common logs, natural logs, and change of base

On many calculators, **log** without a written base means base 10. **ln** means base \(e\), where \(e\approx2.71828\) is a particular positive constant used widely in continuous growth and calculus. We do not need its deeper construction to use it as a logarithm base.

If a convention differs, the base should be stated. This book uses \(\log\) for base 10 and \(\ln\) for base \(e\).

To calculate a logarithm in another base:

\[
\log_b A=\frac{\log A}{\log b}=\frac{\ln A}{\ln b}.
\]

Derivation: if \(b^x=A\), taking common logs gives \(x\log b=\log A\). Divide by \(\log b\), which is nonzero because \(b\ne1\).

### Worked example: \(3^x=7\)

\[
x=\frac{\log7}{\log3}\approx1.771.
\]

The exact quotient is a valid answer. The displayed decimal is rounded to three decimal places, so use \(\approx\).

### Guided practice

- **11.G2:** Solve \(2^x=10\). Give an exact logarithmic form and, using a calculator, a three-decimal approximation.

## 11.5 Solve log equations without losing the original conditions

### Worked example: \(\log_2 x+\log_2(x-2)=3\)

Each original argument must be positive, so \(x>2\).

Combine logs:

\[
\log_2[x(x-2)]=3,\qquad x(x-2)=8.
\]

The quadratic \(x^2-2x-8=0\) factors as \((x-4)(x+2)=0\). Candidates are 4 and \(-2\), but only 4 satisfies \(x>2\).

Check: \(\log_2 4+\log_2 2=2+1=3\).

The combined log expression also happens to be defined at \(x=-2\), because the product is positive there. That does not make the original separate logs defined. Carry the **original** domain.

## 11.6 Growth and decay models

With a constant 5% increase per period, a starting quantity \(P\) becomes \(P(1.05)^t\) after \(t\) complete periods.

### Worked example: when does 1,000 reach 1,500?

Using the model \(1000(1.05)^t=1500\):

\[
1.05^t=1.5,\qquad t=\frac{\log1.5}{\log1.05}\approx8.310.
\]

If the model allows continuous real time, this is its equality time. If growth is applied only at each period's end, the **first complete period reaching or exceeding 1,500 is period 9**. The interpretation cannot be decided by algebra alone.

For decay, a factor between 0 and 1 reduces the quantity. If an amount halves each round, \(80(1/2)^t=10\) gives \(t=3\).

Real growth rates may change. A constant-rate exponential model is an assumption, not a promise that populations or investments grow that way forever.

## Chapter summary

A logarithm answers an exponent question. Keep the base valid and every original argument positive. Product, quotient, and power laws follow from index laws; they do not apply to arbitrary sums. Use change of base for calculations and interpret time domains carefully.

## Independent exercises

### A. Fluency

- **11.01:** Solve \(2^x=32\).
- **11.02:** Solve \(3^{x-1}=9\).
- **11.03:** Evaluate \(\log_4 64\).
- **11.04:** Evaluate \(\log_{10}0.001\).
- **11.05:** Solve \(\log_2(x+3)=4\).
- **11.06:** Combine \(\log_3 5+\log_3 2\) as one logarithm.

### B. Understanding

- **11.07:** Can a real logarithm have a negative value? Give an example.
- **11.08:** Why is base 1 excluded?
- **11.09:** Explain why \(\log_b(M+N)\) cannot generally be replaced by \(\log_b M+\log_b N\).

### C. Error analysis

- **11.10:** A learner solves \(2^x=12\) by giving \(x=6\). Correct the method and give an exact answer.
- **11.11:** A learner says \(\log_2(x^2)=2\log_2x\) for every nonzero real \(x\). Identify the domain problem and correct the broader identity.

### D. Applications

- **11.12:** A quantity starts at 200 and doubles each round. After how many rounds does it reach 1,600?
- **11.13:** An amount starts at 64 and halves each period. When does it reach 4?
- **11.14:** A balance starts at ₦10,000 and grows by 10% at each year-end. Using logarithms and a calculator, find the equality time for ₦15,000 to three decimals, then the first complete year reaching at least that amount.

### E. Transfer and review

- **11.15:** Solve \(\log_3(x-1)=0\).
- **11.16:** Solve \(\log_2x+\log_2(x-2)=3\), stating the original domain.
- **11.17:** Solve \(\log_2(x+1)-\log_2(x-1)=1\).
- **11.18:** Evaluate \(\log_2(1/8)\).
- **11.19:** Use a calculator to find \(\log_5 12\) to three decimal places, and give its exact change-of-base form.

### F. Optional challenge

- **11.20:** Solve \(4^x=2^{x+3}\) by rewriting with a common base. Explain why taking logarithms is optional here.

<!-- SOLUTIONS -->

**11.R1** \(\boxed{32}\).

**11.R2** \(10^{-2}=1/100=\boxed{0.01}\).

**11.R3** \((x-4)(x+2)=0\), giving \(\boxed{x=4\text{ or }-2}\).

**11.G1** Domain \(x+2>0\), so \(x>-2\). Convert: \(x+2=3^2=9\), giving \(\boxed{x=7}\), allowed.

**11.G2** \(\boxed{x=\log10/\log2}\), equivalently \(\log_2 10\). Calculator: \(\boxed{x\approx3.322}\).

**11.01** \(32=2^5\), so \(\boxed{x=5}\).

**11.02** \(9=3^2\), so \(x-1=2\) and \(\boxed{x=3}\).

**11.03** \(4^3=64\), hence \(\boxed3\).

**11.04** \(10^{-3}=0.001\), hence \(\boxed{-3}\).

**11.05** Domain \(x>-3\). \(x+3=16\), so \(\boxed{x=13}\).

**11.06** Product law: \(\boxed{\log_3 10}\).

**11.07** **Yes.** \(\log_2(1/2)=-1\). The positive argument is below 1, and its base-2 exponent is negative.

**11.08** Every real power of 1 equals 1. The inverse question would have no answer for other arguments and no unique answer for argument 1.

**11.09** The sum of the separate logs equals the log of \(MN\), not \(M+N\). At base 2 with \(M=2,N=4\), the separate sum is \(1+2=3=\log_2 8\), whereas \(\log_2(M+N)=\log_2 6\ne3\). The latter cannot be 3 because \(2^3=8\), not 6.

**11.10** The unknown is an exponent, not a multiplier. \(\boxed{x=\log12/\log2}\), or \(\log_2 12\). Substituting 6 would give \(2^6=64\), not 12.

**11.11** At negative \(x\), \(x^2>0\) but \(\log_2x\) is undefined. The broader identity is \(\boxed{\log_2(x^2)=2\log_2\lvert x\rvert}\), for \(x\ne0\).

**11.12** \(200\cdot2^t=1600\) gives \(2^t=8=2^3\). \(\boxed{3\text{ rounds}}\).

**11.13** \(64(1/2)^t=4\) gives \((1/2)^t=1/16=(1/2)^4\). \(\boxed{4\text{ periods}}\).

**11.14** \(1.1^t=1.5\), so

\[
t=\frac{\log1.5}{\log1.1}\approx\boxed{4.254}.
\]

For year-end-only growth, the first whole year is **5**. Four years gives ₦14,641; five gives ₦16,105.10.

**11.15** Domain \(x>1\). \(x-1=3^0=1\), so \(\boxed{x=2}\).

**11.16** Original domain \(x>2\). Combine to \(x(x-2)=8\), giving candidates 4 and \(-2\). Only \(\boxed{x=4}\) is allowed.

**11.17** Both arguments positive require \(x>1\). Combine:

\[
\log_2\frac{x+1}{x-1}=1,\qquad x+1=2(x-1).
\]

Thus \(\boxed{x=3}\), allowed. The original log difference is \(2-1=1\).

**11.18** \(2^{-3}=1/8\), so \(\boxed{-3}\).

**11.19** \(\boxed{\log_5 12=\log12/\log5\approx1.544}\).

**11.20** \(4^x=(2^2)^x=2^{2x}\). Hence \(2x=x+3\), giving \(\boxed{x=3}\). Both sides then equal 64. Common-base index laws already expose a linear equation.
