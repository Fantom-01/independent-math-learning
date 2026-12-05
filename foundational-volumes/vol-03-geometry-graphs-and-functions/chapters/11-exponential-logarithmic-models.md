# 11. Exponential and Logarithmic Graphs

**Starting point:** Exponents, logarithms, functions, and graph transformations.

**Destination:** Read domains, ranges, and asymptotes of exponential and logarithmic functions; fit simple models and interpret log-scaled data carefully.

## Readiness check

- **11.R1:** Evaluate \(2^{-2}\).
- **11.R2:** Evaluate \(\log_2 8\).
- **11.R3:** State the real domain of \(\log_2(x-3)\).

Review Volume 2's logarithms or Chapter 8 if needed.

## 11.1 The exponential family

For \(b>0,\ b\ne1\), the exponential function is \(f(x)=b^x\).

- Domain: all real x.
- Range: \(y>0\).
- Passes through \((0,1)\).
- Has no x-intercept.
- Horizontal asymptote: \(y=0\).

For \(b>1\), it increases. As x becomes very negative, outputs approach zero from above. For \(0<b<1\), it decreases and approaches zero as x becomes very positive.

:::figure exponential-pair
The functions 2ˣ and (1/2)ˣ both pass through (0, 1). One grows as x increases; the other decays.
:::

Approaching zero is not the same as becoming zero at a finite real input.

### Worked example: \(f(x)=3\cdot2^x\)

The y-intercept is 3. Each unit increase of x multiplies the output by 2. Values at x = 0,1,2 are 3,6,12; the differences are not constant.

Exponential growth is about a constant multiplicative factor, not simply an increasing graph.

## 11.2 Transform and track the range

### Worked example: \(g(x)=2^{x-1}+3\)

Shift right 1 and up 3. The domain remains all real numbers; the range is \(y>3\); the horizontal asymptote is \(y=3\).

At x = 1, \(g(1)=4\). At x = 0, \(g(0)=3.5\).

For \(h(x)=-2^x+3\), reflect in the x-axis then shift up 3. Its range is \(y<3\), and it decreases.

Parentheses matter: \(-2^x\) is the negative of \(2^x\), not a real-valued exponential with base \(-2\) at every real input.

### Guided practice

- **11.G1:** State the domain, range, horizontal asymptote, and y-intercept of \(y=4(1/2)^x-2\).

## 11.3 Logarithms are reflected exponential graphs

For the valid base b, \(y=\log_b x\) is the inverse of \(y=b^x\). Coordinates swap.

- Domain: \(x>0\).
- Range: all real y.
- Passes through \((1,0)\).
- Vertical asymptote: \(x=0\).
- Increases when \(b>1\), decreases when \(0<b<1\).

:::figure exponential-inverse
The graphs of y = 2ˣ and y = log₂x reflect in y = x. Their domains and ranges swap.
:::

For \(y=\log_2(x-3)+1\), domain \(x>3\), range all real, and vertical asymptote \(x=3\). The point \((4,1)\) replaces \((1,0)\).

### Worked example: inverse after a vertical shift

If \(f(x)=2^x+3\), its range is \(y>3\). Solve \(y-3=2^x\):

\[
x=\log_2(y-3).
\]

Thus \(f^{-1}(x)=\log_2(x-3)\), with domain \(x>3\). A shifted exponential's inverse is not obtained by ignoring its shift.

### Guided practice

- **11.G2:** Find the inverse of \(f(x)=3^x-2\), including its domain.

## 11.4 Fit a model from a factor, not a difference

Assume a model \(y=ab^x\), with \(a>0,b>0,b\ne1\).

### Worked example: \(y=3\) at x = 0, and \(y=12\) at x = 2

The first point gives \(a=3\). The second gives \(12=3b^2\), so \(b^2=4\). The positive-base condition selects \(b=2\).

The model is \(y=3\cdot2^x\). It predicts 6 at x = 1.

Two points fit the model's two parameters but do not prove that an actual process is exponential. Check further data and the mechanism.

For equally spaced x-values, a constant ratio of positive y-values supports an unshifted exponential model. A constant difference supports a straight-line model. Neither finite pattern alone proves a universal law.

## 11.5 Solving intersections and thresholds

### Worked example: \(2^x=8\)

This is the intersection of \(y=2^x\) and \(y=8\). Since \(8=2^3\), x = 3.

For \(2^x=10\), logarithms give \(x=\log10/\log2\approx3.322\).

Because \(2^x\) is increasing:

\[
2^x\ge10\quad\text{exactly when}\quad x\ge\frac{\log10}{\log2}.
\]

If x counts complete rounds, the first permitted count is 4.

For a decreasing exponential such as \((1/2)^x\), inequalities reverse when converting to an x-threshold. The monotonic direction plays the role that a sign check played in linear inequalities.

## 11.6 A logarithmic scale is not a linear scale

On a base-10 log-scaled axis, equal physical steps represent multiplication by 10: 1,10,100,1000. Zero and negative values cannot appear on that axis.

If \(y=ab^x>0\), taking common logs gives:

\[
\log y=\log a+x\log b.
\]

The transformed coordinates \((x,\log y)\) lie on a straight line. Its slope is \(\log b\), not b.

:::figure log-scale
Equal spacing on the upper linear axis represents equal additions. Equal spacing on the lower logarithmic axis represents equal multiplying factors.
:::

This can make large ranges readable, but visual steepness must be interpreted using the scale labels. A straight line on a semilog plot need not be a straight-line relationship in the original variables.

## 11.7 Model units and periods

If time t is in years, \(1000(1.05)^t\) models a 5% factor per year. Expressing t in months changes the exponent to \(t/12\), if the same continuous-time interpolation is assumed.

Year-end-only crediting is different: balances are then specified at integer years, and a fractional threshold time may only guide which full year first reaches a target.

This distinction separates a graph's mathematical domain from the observation or payment schedule in the situation.

## Chapter summary

Exponential and logarithmic functions are inverse families with different domains and asymptotes. Track shifts and monotonicity, use ratios for exponential models, and interpret log axes and time periods explicitly.

## Independent exercises

### A. Fluency

- **11.01:** State domain and range of \(y=5\cdot3^x\).
- **11.02:** State the horizontal asymptote and range of \(y=2^x-4\).
- **11.03:** Find the y-intercept of \(y=3(1/2)^x+1\).
- **11.04:** State domain and vertical asymptote of \(y=\log_3(x+2)\).
- **11.05:** Find the inverse of \(f(x)=2^x-5\), with its domain.
- **11.06:** Solve \(3^x=81\).

### B. Understanding

- **11.07:** Why does \(b^x\), for positive b, have no real x-intercept?
- **11.08:** Does a constant increase in output describe exponential growth? Explain.
- **11.09:** Why can zero not be placed on an ordinary real logarithmic axis?

### C. Error analysis

- **11.10:** A learner gives range all real for \(y=2^x+7\). Correct it.
- **11.11:** A learner says \((1/2)^x\ge1/8\) implies \(x\ge3\). Correct the threshold direction.

### D. Applications

- **11.12:** A positive exponential model has \(y=4\) at x = 0 and \(y=36\) at x = 2. Find the model.
- **11.13:** A quantity starts at 500 and decreases by factor 0.8 each round. Write a model and find its value after 3 rounds.
- **11.14:** A quantity doubles each round. At what first whole round is its factor at least 20?

### E. Transfer and review

- **11.15:** Find the x-intercept of \(y=2^x-8\).
- **11.16:** Find the inverse of \(f(x)=5^x+1\), including the domain.
- **11.17:** Solve \(2^x<16\) for real x.
- **11.18:** For \(y=2\cdot10^{3x}\), write \(\log_{10}y\) as a linear expression in x.
- **11.19:** A process has values 2,6,18 at equally spaced inputs 0,1,2. State an exponential model fitting them and one reason this is not proof of future values.

### F. Optional challenge

- **11.20:** Find domain, range, asymptote, and inverse of \(f(x)=2^{x-1}+4\).

<!-- SOLUTIONS -->

**11.R1** \(1/4=\boxed{0.25}\).

**11.R2** \(\boxed3\).

**11.R3** Require \(x-3>0\): \(\boxed{x>3}\).

**11.G1** Domain all real; range \(\boxed{y>-2}\); horizontal asymptote \(\boxed{y=-2}\); y-intercept \(\boxed2\).

**11.G2** \(y+2=3^x\), so \(\boxed{f^{-1}(x)=\log_3(x+2)}\), domain \(\boxed{x>-2}\).

**11.01** Domain all real; range \(\boxed{y>0}\).

**11.02** Asymptote \(\boxed{y=-4}\); range \(\boxed{y>-4}\).

**11.03** \(3(1)+1=\boxed4\).

**11.04** Domain \(\boxed{x>-2}\); vertical asymptote \(\boxed{x=-2}\).

**11.05** \(\boxed{f^{-1}(x)=\log_2(x+5)}\), domain \(\boxed{x>-5}\).

**11.06** \(\boxed{x=4}\).

**11.07** A positive base to any real power is positive, so the output never equals zero at a finite input.

**11.08** A constant difference describes an arithmetic or linear pattern. Exponential growth uses a constant multiplicative factor over equal input steps.

**11.09** No real power of a valid positive log base produces zero, so its real logarithm is undefined.

**11.10** Since \(2^x>0\), the range is \(\boxed{y>7}\), not all real numbers.

**11.11** The function decreases, so \(\boxed{x\le3}\). At x = 4 its value is \(1/16<1/8\).

**11.12** \(a=4\), \(b^2=36/4=9\), positive \(b=3\). Model \(\boxed{y=4\cdot3^x}\).

**11.13** \(\boxed{Q(n)=500(0.8)^n}\), nonnegative integer n; \(Q(3)=\boxed{256}\).

**11.14** \(2^4=16<20\), \(2^5=32\ge20\). First round \(\boxed5\).

**11.15** \(2^x=8\), so \(\boxed{x=3}\).

**11.16** \(\boxed{f^{-1}(x)=\log_5(x-1)}\), domain \(\boxed{x>1}\).

**11.17** Increasing base 2 gives \(\boxed{x<4}\).

**11.18** \(\boxed{\log_{10}y=\log_{10}2+3x}\).

**11.19** \(\boxed{y=2\cdot3^x}\). Other rules can match a finite data set, and the actual process may change.

**11.20** Domain all real; range \(y>4\); horizontal asymptote \(y=4\). From \(y-4=2^{x-1}\), inverse \(\boxed{f^{-1}(x)=1+\log_2(x-4)}\), domain \(\boxed{x>4}\).
