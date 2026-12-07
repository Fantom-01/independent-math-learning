# Quick Reference · Glossary and Symbols

## Limits and continuity

\[
\lim_{x\to a}f(x)=L
\quad\Longleftrightarrow\quad
\forall\varepsilon>0\ \exists\delta>0:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon.
\]

A two-sided limit exists exactly when both one-sided limits exist and agree. A function is continuous at \(a\) when \(f(a)\) is defined, the limit exists, and the two are equal. Polynomials and rational functions (where defined) are continuous.

**IVT:** continuous on \([a,b]\), with \(N\) between \(f(a)\) and \(f(b)\), implies some \(c\) has \(f(c)=N\).
**EVT:** continuous on a closed bounded interval implies a maximum and minimum are attained.

## Differentiation rules

\[
(f+g)'=f'+g',\qquad (cf)'=cf',
\]

\[
(fg)'=f'g+fg',\qquad
\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}\quad(g\ne0).
\]

\[
\frac{d}{dx}f(g(x))=f'(g(x))g'(x).
\]

The tangent at \(a\) is \(y-f(a)=f'(a)(x-a)\). The normal slope is \(-1/f'(a)\) when nonzero.

## Standard derivatives

\[
\frac{d}{dx}x^n=nx^{n-1},\qquad
\frac{d}{dx}e^x=e^x,\qquad
\frac{d}{dx}\ln x=\frac1x\ (x>0),
\]

\[
\frac{d}{dx}a^x=a^x\ln a,\qquad
\frac{d}{dx}\sin x=\cos x,\qquad
\frac{d}{dx}\cos x=-\sin x,
\]

\[
\frac{d}{dx}\tan x=\sec^2x,\qquad
\frac{d}{dx}\arcsin x=\frac1{\sqrt{1-x^2}},
\qquad
\frac{d}{dx}\arctan x=\frac1{1+x^2}.
\]

All trigonometric derivatives above assume radians. For degrees, multiply by \(\pi/180\).

## Applications of derivatives

Critical points: \(f'=0\) or \(f'\) undefined. On an interval, \(f'>0\) means increasing, \(f'<0\) means decreasing. \(f''>0\) means concave up, \(f''<0\) concave down. The second derivative test is inconclusive when \(f''=0\).

**MVT:** if \(f\) is continuous on \([a,b]\) and differentiable on \((a,b)\), then some \(c\in(a,b)\) has

\[
f'(c)=\frac{f(b)-f(a)}{b-a}.
\]

For optimization: state the domain, eliminate constraints, check critical points and endpoints, and distinguish local from global extrema. For related rates, differentiate the constraint with respect to time and attach units.

## Integration

\[
\int_a^b f(x)\,dx=\lim_{\text{refinements}}\sum_{i=1}^n f(x_i^*)\Delta x.
\]

For continuous \(f\) with antiderivative \(F\),

\[
\int_a^b f(x)\,dx=F(b)-F(a).
\]

\[
\frac{d}{dx}\int_a^x f(t)\,dt=f(x),\qquad
\int_a^b F'(t)\,dt=F(b)-F(a).
\]

Substitution:

\[
\int f(g(x))g'(x)\,dx=\int f(u)\,du,\qquad
\int_a^b f(g(x))g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du.
\]

Parts:

\[
\int u\,dv=uv-\int v\,du.
\]

Average value on \([a,b]\):

\[
\frac1{b-a}\int_a^b f(x)\,dx.
\]

Signed integral versus geometric area: geometric area uses \(|f|\) or adds positive regions separately.

## Numerical integration

With \(h=(b-a)/n\):

\[
T_n=\frac h2\left[f_0+2f_1+\cdots+2f_{n-1}+f_n\right],
\]

\[
M_n=h\sum_{i=1}^n f(m_i),
\]

\[
S_n=\frac h3\left[f_0+4f_1+2f_2+\cdots+4f_{n-1}+f_n\right]
\quad(n\text{ even}).
\]

If \(|f''|\le K\):

\[
|E_T|\le\frac{K(b-a)^3}{12n^2},\qquad
|E_M|\le\frac{K(b-a)^3}{24n^2}.
\]

If \(|f^{(4)}|\le K_4\):

\[
|E_S|\le\frac{K_4(b-a)^5}{180n^4}.
\]

## Improper integrals and series

\[
\int_a^\infty f=\lim_{R\to\infty}\int_a^R f,\qquad
\int_a^b f=\lim_{c\to a^+}\int_c^b f
\]

for a singularity at \(a\), provided the limit is finite.

\[
\int_1^\infty\frac{dx}{x^p}\text{ converges}\iff p>1,\qquad
\int_0^1\frac{dx}{x^p}\text{ converges}\iff p<1.
\]

Geometric series:

\[
\sum_{n=0}^\infty ar^n=\frac a{1-r}\quad(|r|<1).
\]

p-series:

\[
\sum\frac1{n^p}\text{ converges}\iff p>1.
\]

Ratio test: \(L=\lim|a_{n+1}/a_n|\). If \(L<1\), absolute convergence; if \(L>1\), divergence; if \(L=1\), inconclusive. Terms tending to zero is necessary, not sufficient.

## Series and Taylor forms

\[
e^x=\sum_{n=0}^\infty\frac{x^n}{n!},\qquad
\sin x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{(2n+1)!},
\]

\[
\cos x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n}}{(2n)!},\qquad
\frac1{1-x}=\sum_{n=0}^\infty x^n\ (|x|<1).
\]

Taylor polynomial:

\[
T_n(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k.
\]

Lagrange remainder:

\[
R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}
\]

for some \(c\) between \(a\) and \(x\). A Taylor polynomial is an approximation unless the remainder tends to zero or is exactly zero.

## Glossary

- **Average rate of change:** \((f(b)-f(a))/(b-a)\).
- **Derivative:** limit of a difference quotient; instantaneous rate and tangent slope.
- **Differentiable:** the derivative exists as a finite limit.
- **Critical point:** interior point where \(f'=0\) or \(f'\) does not exist.
- **Local extremum:** extremum relative to a neighbourhood.
- **Global extremum:** extremum relative to the whole stated domain.
- **Antiderivative:** a function whose derivative is the integrand.
- **Riemann sum:** finite sum \(f(x_i^*)\Delta x\) approximating an integral.
- **Improper integral:** integral defined by a limit because of an unbounded interval or integrand.
- **Convergence:** a sequence or series has a finite limit; an improper integral has a finite limiting value.
- **Conditional convergence:** a series converges but its absolute-value series diverges.
- **Taylor polynomial:** finite polynomial matching derivatives at a base point.
- **Remainder:** the difference between a function and its Taylor polynomial.

## Proof-status labels used

- **Proved or derived:** an argument is supplied in the chapter.
- **Used without full proof:** a standard theorem is stated with hypotheses and applied; its full proof belongs to real analysis.
- **Numerical check:** a finite computation supports or tests a claim but does not prove a general statement.
- **Model assumption:** a formula describes a situation under conditions that may fail outside the intended range.
