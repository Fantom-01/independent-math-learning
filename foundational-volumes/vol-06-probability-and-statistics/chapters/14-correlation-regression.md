# 14. Correlation, Regression, and Prediction

**Starting point:** Scatterplots, sample means, variance, and the idea of a residual.

**Destination:** Compute and interpret correlation, fit and explain a least-squares line, use residuals and \(R^2\), distinguish prediction from causation, and recognise extrapolation, leverage, and regression to the mean.

## Readiness check

- **14.R1:** A line has slope 2 and passes through the point \((\bar x,\bar y)=(3,5)\). Find its intercept.
- **14.R2:** For the line \(y=1+2x\), predict \(y\) at \(x=4\).
- **14.R3:** What is the possible range of a correlation coefficient?

Review scatterplots from Chapter 2 and variance from Chapter 3.

## 14.1 Correlation describes linear association

For paired quantitative data \((x_i,y_i)\), the sample correlation is

\[
r=\frac{1}{n-1}\sum_{i=1}^n
\left(\frac{x_i-\bar x}{s_x}\right)
\left(\frac{y_i-\bar y}{s_y}\right).
\]

It is the average product of the standardized values. Equivalently,

\[
r=\frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}},
\]

where

\[
S_{xx}=\sum_i(x_i-\bar x)^2,\quad
S_{yy}=\sum_i(y_i-\bar y)^2,\quad
S_{xy}=\sum_i(x_i-\bar x)(y_i-\bar y).
\]

Properties:

- \(-1\le r\le1\);
- \(r>0\) indicates positive linear association, \(r<0\) negative;
- \(r\) is unitless and unchanged by adding constants or multiplying either variable by a positive constant;
- \(r=\pm1\) only when all points lie exactly on a line;
- \(r\) measures **linear** association. A strong curved relationship can have \(r\) near 0.

:::figure correlation
The least-squares line summarises a linear pattern. Correlation measures the direction and strength of that linear pattern, not the steepness in the variables' units.
:::

Correlation is not causation. It is also not a complete description: Anscombe's quartet shows data sets with the same correlation, means, and regression line but very different shapes. Always plot.

## 14.2 The least-squares line

A simple linear regression models the conditional mean of \(y\) as

\[
\widehat y=b_0+b_1x.
\]

The **least-squares** estimates minimise the sum of squared vertical residuals

\[
\sum_i (y_i-\widehat y_i)^2.
\]

The slope and intercept are

\[
b_1=\frac{S_{xy}}{S_{xx}},\qquad
b_0=\bar y-b_1\bar x.
\]

The line passes through \((\bar x,\bar y)\). The slope is the estimated change in \(y\) associated with a one-unit increase in \(x\), in the model.

For the three points \((1,2),(2,4),(3,5)\):

\[
\bar x=2,\quad \bar y=\frac{11}{3},\quad S_{xx}=2,\quad S_{xy}=3.
\]

Thus

\[
b_1=\frac32=1.5,\qquad
b_0=\frac{11}{3}-1.5(2)=\frac23.
\]

The fitted line is \(\widehat y=2/3+1.5x\). Predictions at \(x=1,2,3\) are \(13/6,11/3,31/6\), and the residuals are \(-1/6,1/3,-1/6\).

## 14.3 Residuals and \(R^2\)

A **residual** is

\[
e_i=y_i-\widehat y_i.
\]

Residuals are the vertical distances from points to the fitted line. The least-squares line makes their sum zero (with an intercept) and minimises their sum of squares.

The **residual sum of squares** is \(\mathrm{SSE}=\sum e_i^2\). The **total sum of squares** is \(\mathrm{SST}=\sum(y_i-\bar y)^2\). The coefficient of determination is

\[
R^2=1-\frac{\mathrm{SSE}}{\mathrm{SST}}.
\]

For simple linear regression with an intercept, \(R^2=r^2\). It is the fraction of the sample variation in \(y\) explained by the linear model—descriptively, not causally.

\(R^2=0.75\) means 75% of the sample variability in \(y\) is accounted for by the fitted line, leaving 25% in residuals. A high \(R^2\) does not prove a good model: a nonlinear pattern, outliers, or omitted variables can still be present.

:::figure residual-plot
A residual plot shows fitted values on the horizontal axis and residuals on the vertical axis. Curvature, changing spread, or clusters indicate model problems.
:::

## 14.4 Prediction, extrapolation, and uncertainty

A prediction \(\widehat y\) is a model-based estimate, not a guarantee. Prediction uncertainty has two sources:

- uncertainty about the fitted line (parameter uncertainty);
- variability of individual observations around the line (residual variation).

A **confidence interval for the mean response** is narrower than a **prediction interval for an individual observation**, because averaging removes some of the individual noise.

**Extrapolation** is prediction outside the observed range of \(x\). It is risky because the linear relationship may change. A line fitted to ages 20–60 should not be used to predict at age 5 without evidence that the same relationship holds.

A regression line also has an intercept that may be meaningless. If \(x=0\) is outside the data range or physically impossible, the intercept is a mathematical artifact, not necessarily a substantive baseline.

## 14.5 Outliers, leverage, and influence

An **outlier** has a large residual. A point with **high leverage** has an extreme \(x\)-value and can pull the line toward itself. **Influence** combines leverage and the size of the effect on the fitted model.

:::figure leverage
A distant point can change the slope substantially even if the rest of the data are consistent. Always inspect points with high leverage.
:::

Do not delete influential points automatically. Check whether they are data errors, members of a different population, or genuine rare observations. Report the fit with and without them when the conclusion is sensitive.

## 14.6 Lurking variables and causation

A **lurking variable** is unobserved and related to both \(x\) and \(y\). It can create or distort an association. Ice-cream sales and drowning rates correlate because both rise in warm weather; temperature is the lurking variable.

Regression adjusts only for variables included in the model. It cannot adjust for unmeasured confounders. A regression coefficient is a conditional association under the model, not automatically a causal effect.

Causal language requires a design or assumptions: random assignment, a credible natural experiment, or an explicit causal model with untestable assumptions. Chapter 15 develops this.

## 14.7 Nonlinearity, transformations, and regression to the mean

If the scatterplot is curved, a line may be the wrong summary. A residual plot with a systematic curve is a warning. A transformation—such as taking logarithms of positive skewed variables—can sometimes linearise a relationship, but it changes the interpretation of coefficients and predictions.

**Regression to the mean** describes a statistical phenomenon: extreme measurements tend to be followed by less extreme measurements when the correlation is imperfect. If students with the lowest scores are retested, their average score often rises even without an intervention. A treatment evaluated only on the most extreme cases can appear effective because of regression to the mean.

## 14.8 Checking a regression

- Plot the data before fitting.
- Check the form: is a line plausible?
- Inspect residuals for curvature, changing spread, and outliers.
- Check leverage and influence.
- State the units of slope and intercept.
- Report \(R^2\) and residual variability, not only p-values.
- Avoid extrapolation without justification.
- Separate prediction from causal explanation.
- Ask what variables are missing.

A regression is a model with assumptions. The arithmetic of least squares always produces a line; it does not guarantee that the line describes the data or that the coefficients mean what a causal reader might assume.

### Guided practice

- **14.G1:** For \((1,2),(2,4),(3,5)\), find the least-squares slope, intercept, predictions, residuals, SSE, and \(R^2\).
- **14.G2:** Interpret a fitted slope of 1.5 in context.

## Chapter summary

Correlation measures linear association and lies in \([-1,1]\). Least squares chooses the line minimising squared vertical residuals; the slope is \(S_{xy}/S_{xx}\), and the line passes through the means. Residuals diagnose fit; \(R^2\) is the explained fraction of sample variation in simple regression. Prediction has uncertainty and extrapolation is risky. Leverage and influence can change the line. Association is not causation; lurking variables and regression to the mean can mislead.

## Independent exercises

### A. Fluency

- **14.01:** A correlation is \(-0.7\). Describe the direction and strength.
- **14.02:** For points \((1,1),(2,2),(3,3)\), find \(r\).
- **14.03:** What are the units of \(r\) if \(x\) is in metres and \(y\) is in kilograms?
- **14.04:** What happens to the correlation if one point far above the line is added?
- **14.05:** If \(S_{xy}=12\) and \(S_{xx}=6\), find the least-squares slope.

### B. Understanding

- **14.06:** If \(\bar x=4\), \(\bar y=10\), and the slope is 2, find the intercept.
- **14.07:** For \(\widehat y=2+3x\), predict \(y\) at \(x=5\).
- **14.08:** If the observed \(y\) is 20 and the prediction is 17, find the residual.
- **14.09:** Residuals are \(1,-2,1\). Find SSE.

### C. Error analysis

- **14.10:** If SSE \(=20\) and SST \(=80\), find \(R^2\).
- **14.11:** Why is predicting far outside the observed \(x\)-range risky?
- **14.12:** A point has an \(x\)-value far beyond the rest of the data. What is the concern?

### D. Applications

- **14.13:** Give an example of a lurking variable that could create a spurious correlation.
- **14.14:** Does a strong regression association prove that \(x\) causes \(y\)? Explain.
- **14.15:** A residual plot shows a clear U-shape. What does this suggest?

### E. Transfer and review

- **14.16:** A fitted line predicts a negative value for a variable that cannot be negative. What should you check?
- **14.17:** Explain regression to the mean using an example of retesting low scorers.

### F. Optional challenge

- **14.18:** An association is positive overall but negative within each of two groups. What phenomenon is this, and what does it warn about?
- **14.19:** If \(y\) is measured in kilograms and \(x\) in centimetres, what are the units of the slope?
- **14.20:** Critique a report that says “\(R^2=0.92\), so the model is correct.”

<!-- SOLUTIONS -->

**14.R1** \(5-2(3)=\boxed{-1}\).

**14.R2** \(1+2(4)=\boxed{9}\).

**14.R3** \(\boxed{[-1,1]}\).

**14.G1** \(S_{xx}=2\), \(S_{xy}=3\), so \(b_1=1.5\) and \(b_0=11/3-3=2/3\). Predictions: \(13/6,11/3,31/6\). Residuals: \(-1/6,1/3,-1/6\). SSE \(=1/36+4/36+1/36=6/36=1/6\). \(R^2=1-(1/6)/(14/3)=1-1/28=27/28\approx0.964\), and \(r\approx0.982\).

**14.G2** A one-unit increase in \(x\) is associated with an estimated 1.5-unit increase in \(y\), under the fitted linear model.

**14.01** Negative direction, moderately strong linear association.

**14.02** The points lie exactly on \(y=x\), so \(r=\boxed{1}\).

**14.03** \(\boxed{\text{None}}\). Correlation is unitless.

**14.04** The correlation generally moves toward 0, or changes sign if the point is extreme enough in the other direction; its magnitude usually decreases. It cannot be predicted without the point's coordinates.

**14.05** \(b_1=S_{xy}/S_{xx}=12/6=\boxed{2}\).

**14.06** \(b_0=\bar y-b_1\bar x=10-2(4)=\boxed{2}\).

**14.07** \(\widehat y=2+3(5)=\boxed{17}\).

**14.08** \(e=20-17=\boxed{3}\).

**14.09** \(1^2+(-2)^2+1^2=1+4+1=\boxed{6}\).

**14.10** \(R^2=1-20/80=1-0.25=\boxed{0.75}\).

**14.11** The linear relationship estimated inside the observed range may not continue outside it. The underlying process can change, become nonlinear, or hit a boundary. Extrapolation is an assumption, not an observed fact.

**14.12** High leverage: the point can pull the fitted line toward itself and change the slope. Whether it is influential also depends on its residual and the rest of the data.

**14.13** Example: temperature affects both ice-cream sales and drowning rates, creating a positive correlation between sales and drownings without either causing the other.

**14.14** No. The association may be confounded, subject to selection bias, or reverse-caused. Regression describes a conditional association under the model; causal conclusions need design or explicit causal assumptions.

**14.15** The linear model is missing curvature. A different functional form, a transformation, or additional variables may be needed.

**14.16** Check whether the prediction is an extrapolation beyond the observed range, and whether a linear model is appropriate. A negative prediction for a positive quantity may signal that the line is being used outside its valid range or that the wrong model was chosen.

**14.17** Low scorers often had unusually bad days or measurement error. On retesting, their scores tend to move toward the group mean even without treatment. Comparing their retest average with their initial extreme average can therefore create an illusion of improvement.

**14.18** Simpson's paradox. The groups differ in composition or baseline, and the aggregate association is confounded by group membership. It warns that pooling can reverse the direction of a relationship.

**14.19** Kilograms per centimetre, \(\boxed{\text{kg/cm}}\).

**14.20** \(R^2=0.92\) means the linear model explains 92% of the sample variation in \(y\); it does not prove the model is correct. Residual patterns, outliers, omitted variables, extrapolation, and the study design can still invalidate interpretation. A high \(R^2\) is not a causal certificate.
