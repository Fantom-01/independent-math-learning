# Quick Reference

## Glossary

| Term | Meaning |
|---|---|
| Coefficient | A numerical factor multiplying a variable part. |
| Completing the square | Rewriting a quadratic using a squared bracket plus a constant. |
| Constant term | A term with no variable in the expression under discussion. |
| Discriminant | \(b^2-4ac\), which determines a quadratic's real-root count. |
| Domain | The allowed inputs or values in a stated problem. |
| Equation | A statement that two expressions are equal. |
| Equivalent expressions | Expressions agreeing throughout the relevant domain. |
| Excluded value | An input disallowed by the original expression or situation. |
| Expansion | Rewriting a product using distribution. |
| Expression | A description of a quantity or calculation, without necessarily imposing equality. |
| Factorisation | Rewriting an expression as a product. |
| Formula | An equation expressing a relationship between quantities. |
| Identity | An equality true for every value in its stated domain. |
| Index / exponent | A power; positive integer indices count repeated factors. |
| Inequality | A comparison using \(<,>,\le,\) or \(\ge\). |
| Like terms | Terms with the same variable part, including exponents. |
| Linear equation | An equation reducible to first degree; its variable coefficient must be nonzero for a unique one-variable solution. |
| Logarithm | The exponent needed to produce a positive argument from a valid base. |
| Polynomial in \(x\) | A finite sum of coefficient multiples of nonnegative integer powers of \(x\). |
| Rationalising | Rewriting a fraction to remove irrational roots from its denominator without changing its value. |
| Quadratic | A degree-two polynomial or an equation reducible to that form with nonzero squared coefficient. |
| Recurrence | A rule describing later sequence terms using earlier ones. |
| Root | A solution of an equation; often used for polynomial equations in zero form. |
| Simultaneous solution | Values satisfying all equations in a system together. |
| Subject | The variable isolated on one side of a formula. |
| Substitution | Replacing a symbol by the quantity it equals. |
| Surd | An irrational root expression retained in exact form. |
| Term | An additive part of an expression, including its sign. |
| Variable | A symbol representing a number with an understood domain or role. |

## Symbols and conventions

| Notation | Meaning |
|---|---|
| \(3x,\ ab,\ 2(x+1)\) | Multiplication without a written times sign |
| \(x\ne2\) | \(x\) is not equal to 2 |
| \(x\le2\) | \(x\) is less than or equal to 2 |
| \(\lvert x\rvert\) | Absolute value, the distance of \(x\) from zero |
| \(x=\pm3\) | \(x=3\) or \(x=-3\) |
| \((x,y)\) | An ordered pair |
| \(\log_b A\) | Base-\(b\) logarithm of \(A\) |
| \(\log A,\ \ln A\) | Base-10 and base-\(e\) logarithms in this book |
| \(a_n\) | Term at position \(n\), not \(a\) raised to \(n\) |
| \(a_{n+1}\) | The term immediately after \(a_n\) |
| \(S_n,\ \sum_{k=1}^{n}a_k\) | Sum of the first \(n\) terms |
| \(\approx\) | Approximately equal to |

Variables are real unless otherwise stated. Counting situations often narrow them to nonnegative or positive integers. Money uses **₦** or **NGN** for Nigerian naira.

## Core identities and conditions

These are a reference, not a substitute for the explanations.

| Relationship | Conditions or reminder |
|---|---|
| \(a(b+c)=ab+ac\) | Distribution |
| \((a+b)^2=a^2+2ab+b^2\) | Include the middle term |
| \((a-b)^2=a^2-2ab+b^2\) | The last term is positive |
| \(a^2-b^2=(a-b)(a+b)\) | Difference, not sum, of squares |
| \(x^mx^n=x^{m+n}\) | Positive integer indices; further extensions need their domains |
| \(x^m/x^n=x^{m-n}\) | \(x\ne0\) for the quotient |
| \(x^{-n}=1/x^n\) | \(x\ne0\) |
| \(\sqrt{x^2}=\lvert x\rvert\) | Real \(x\) |
| \(x=(-b\pm\sqrt{b^2-4ac})/(2a)\) | Solve \(ax^2+bx+c=0\), \(a\ne0\); real roots require \(b^2-4ac\ge0\) |
| \(\log_b A=c\) exactly when \(b^c=A\) | \(b>0,\ b\ne1,\ A>0\) |
| \(\log_b(MN)=\log_bM+\log_bN\) | Valid base; \(M,N>0\) |
| \(\log_b(M/N)=\log_bM-\log_bN\) | Valid base; \(M,N>0\) |
| \(\log_b(M^k)=k\log_bM\) | Valid base; \(M>0\) |
| \(\log_b A=\log A/\log b\) | Valid base and positive argument |

## Sequence formulas

Positions satisfy \(n=1,2,3,\ldots\).

| Sequence | Term or sum |
|---|---|
| Arithmetic, first term \(a_1\), difference \(d\) | \(a_n=a_1+(n-1)d\) |
| Arithmetic sum | \(S_n=n(a_1+a_n)/2\) |
| Geometric, first term \(a_1\), ratio \(r\ne0\) | \(a_n=a_1r^{n-1}\) |
| Geometric sum, \(r\ne1\) | \(S_n=a_1(1-r^n)/(1-r)\) |
| Geometric sum, \(r=1\) | \(S_n=na_1\) |

For \(r=0\), the sequence is \(a_1,0,0,\ldots\), so every positive-length partial sum is \(a_1\).

## The algebra checking routine

1. Define each variable and its domain.
2. Preserve the relationship with valid operations.
3. Keep original exclusions even after simplification.
4. Find every candidate, including zero or a second square-root branch when appropriate.
5. Substitute candidates into the original statement.
6. Apply the situation's units, integer requirements, and sign restrictions.
7. For a general claim, give a general argument—or find an allowed counterexample.
