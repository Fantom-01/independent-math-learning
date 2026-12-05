# Algebra Foundations

**Volume 2 · Mathematics for Independent Learners**

## How to use this book

Algebra lets you describe a relationship once instead of repeating a calculation for every possible number. A letter may stand for an unknown price, a changing input, or any number satisfying stated conditions. Learning to distinguish those roles is more important than learning to move symbols quickly.

This book assumes the number skills from **Volume 1: Numbers and Mathematical Thinking**: signed arithmetic, fractions, decimals, powers, ratios, and percentages. It does not assume that you have studied algebra before.

### What you will learn

The first five chapters introduce expressions, equations, formulas, and inequalities. Chapters 6–8 develop the tools of indices, polynomials, and algebraic fractions. Chapters 9–11 use those tools for simultaneous equations, quadratics, and logarithms. Chapter 12 connects sequences with general mathematical reasoning.

These are foundations, not an entire university algebra course. Later volumes will develop functions, graphs, proof, and more abstract structures. Here the emphasis is meaning, dependable technique, and careful use of conditions.

### Study with a pencil

Read a short section, then cover the next line of its worked example and produce that line yourself. Do the guided practice before looking at its solution. Attempt a mixture of fluency, explanation, error-analysis, application, review, and challenge questions.

Each chapter states its prerequisites and includes a readiness check. If a difficulty is really with fraction arithmetic or negative numbers, reviewing the corresponding part of Volume 1 is more useful than memorising a new algebraic shortcut.

Do not measure progress only by speed. You should be able to explain what the symbols describe and why each step preserves the relevant relationship.

### Questions and solutions

Every labelled question has a worked solution at the end of the book. **Click a question label to visit its solution; click the solution label to return.** Labels such as **4.12**, **4.R1**, and **4.G1** identify Chapter 4's independent exercise, readiness question, and guided practice respectively.

Try first. After checking, close the solution and solve the problem again on fresh paper. A familiar-looking explanation is not yet a method you can independently reproduce.

You may find an equally valid route. Compare the reasoning, restrictions, and final answer rather than expecting your sentences to match.

### Our conventions

- Variables represent **real numbers** unless a question states a narrower domain. Real numbers are the numbers represented by points on a number line.
- Multiplication may be written \(3\times x\), \(3x\), or \(3(x+2)\). The surrounding notation determines which is intended.
- A fraction bar groups its entire numerator and denominator.
- “Solve” means find **all** allowed values satisfying the original equation or inequality.
- The symbol \(=\) states equality; it does not mean “now do the next step.”
- Money examples use Nigerian naira. **₦** in prose and **NGN** in calculations denote the same currency.
- Rounding is postponed until the end when practical. Approximate answers use \(\approx\), not \(=\).

### Calculators, models, and checking

Most questions need no calculator. A few logarithm calculations explicitly permit one and state the required precision. Always check an equation's proposed solution by substituting into the **original** statement, especially when a denominator or square is involved.

Applications state assumptions such as constant unit prices, additive volumes, or continuous growth. A mathematically correct result can still be unsuitable if the model's assumptions fail.

Optional programming connections highlight substitution, conditions, invariants, and recursion. They require no coding background. In particular, mathematical variables and equality should not automatically be interpreted as mutable storage or assignment instructions.


---

# 1. Letters, Expressions, and Substitution

**Starting point:** Signed arithmetic, fractions, and order of operations from Volume 1.

**Destination:** Read algebraic notation, translate simple relationships, and evaluate expressions without confusing an expression with an equation.

## Readiness check

- **1.R1:** Calculate \(6+3\times4\).
- **1.R2:** Calculate \(-5+8\).
- **1.R3:** Calculate \(2/3+1/6\).

Review order of operations, negative numbers, or fractions in Volume 1 if needed.

## 1.1 Why introduce a letter?

A notebook costs ₦250. Five notebooks cost \(250\times5=\text{₦}1,250\). Eight cost \(250\times8=\text{₦}2,000\).

Instead of separately describing every possible purchase, let \(n\) be the number of notebooks. The cost in naira is \(250n\).

The letter is a **variable**: a symbol representing a number in the situation. Here its allowed values are the nonnegative integers \(0,1,2,\ldots\), because we are counting complete notebooks. A variable representing a length might instead allow positive fractional values.

The collection of permitted values is the **domain**. A formula is not fully interpreted until you know what its letters represent and which values make sense.

A letter can play several roles:

- **Changing input:** \(n\) varies between different purchases.
- **Unknown:** \(n\) has one value to be found from additional information.
- **General number:** a statement about \(n\) may apply to every allowed value.

These are related uses, not a rule that every letter must be an unknown waiting to be solved.

:::figure input-machine
An expression can describe a repeatable calculation: input a notebook count, multiply by 250, and obtain a cost in naira.
:::

## 1.2 Reading the notation

\(3x\) means \(3\times x\), not the two-digit number “3x.” Write the numerical factor before the letter. The number 3 is its **coefficient**.

\(ab\) means \(a\times b\); \(a+b\) is addition; \(a/b\) or \(\frac ab\) is division. Since division by zero is undefined, \(a/b\) requires \(b\ne0\).

\(x^2\) means \(x\times x\), not \(2x\). In \(3x^2\), square \(x\) first and then multiply by 3.

Parentheses preserve grouping:

\[
3(x+2)\ne3x+2\quad\text{in general}.
\]

For \(x=4\), the first expression is \(3\times6=18\); the second is \(12+2=14\).

We use ordinary letters for quantities, not abbreviations for objects. “Let \(a\) be the number of apples” is clear; treating \(a\) as an apple itself makes arithmetic with it ambiguous.

## 1.3 Expressions are not yet equations

An **expression** describes a calculation or quantity: \(4x+7\). It has a value once the variable values are specified.

An **equation** states that two expressions are equal: \(4x+7=23\). It may be true for some allowed values and false for others.

An **identity** is an equality true for every value in its stated domain. For example, \(x+x=2x\) is true for every real \(x\).

The expression \(4x+7\) alone is not something to “solve.” There is no condition selecting a particular value of \(x\).

### Worked example: evaluate \(4x+7\) at \(x=3\)

**Substitution** means replace the variable by its assigned value:

\[
4x+7=4(3)+7=12+7=19\quad\text{when }x=3.
\]

The qualification matters. We have not claimed that \(4x+7\) is always 19.

### Worked example: substitute a negative value

Evaluate \(2x^2-3x\) when \(x=-2\):

\[
2(-2)^2-3(-2)=2(4)+6=14.
\]

Parentheses protect the substituted number. Writing \(-2^2\) would square only 2 and then take its negative, which is not the substitution for \(x^2\).

:::figure expression-order
For 2x² + 3, square the input before multiplying by 2 and adding 3. For (2x)², double the input first and then square: the operations differ.
:::

### Guided practice

- **1.G1:** Evaluate \(3x^2+2x-1\) when \(x=-2\). Write the substitution with parentheses before calculating.

## 1.4 Turning words into expressions

Choose and define the letter first.

| Description, with number \(x\) | Expression |
|---|---|
| Seven more than the number | \(x+7\) |
| Seven less than the number | \(x-7\) |
| Seven minus the number | \(7-x\) |
| Three times the sum of the number and seven | \(3(x+7)\) |
| The sum of three times the number and seven | \(3x+7\) |
| Half the number | \(x/2\) |

“Less than” reverses the order of the spoken quantities in this construction. Check with a concrete number rather than memorising words without meaning.

### Worked example: fixed fee plus a rate

A delivery costs ₦500 plus ₦120 per kilometre. Let \(d\) be the distance in kilometres. The charge in naira is \(500+120d\).

At \(d=3.5\), the charge is \(500+420=\text{₦}920\). At \(d=0\), the formula still charges ₦500. Whether the service actually accepts a zero-distance job is a modelling question, not an arithmetic one.

### Guided practice

- **1.G2:** A hire service charges ₦800 plus ₦300 per hour. Define a variable, write the charge, and evaluate it for 4 hours. Assume partial hours would be charged proportionally.

## 1.5 Reading more than one variable

For a rectangle, let \(l\) be length and \(w\) be width, both in metres. Its area in square metres is \(lw\), and its perimeter in metres is \(2l+2w\).

At \(l=5,\ w=3\), area is 15 and perimeter is 16. The same letters can produce different quantities depending on the expression. Units distinguish those quantities.

If \(l\) is in metres and \(w\) in centimetres, convert to matching units before using the numerical area formula in square metres.

**Computing connection:** Evaluating an expression resembles evaluating it for a program input. Mathematical \(x=3\) states a value or condition; it is not an instruction to repeatedly change \(x\). The equation \(x=x+1\) has no real solution, even though some programming languages use similar-looking assignment syntax to increment a stored value.

## Chapter summary

Define letters and their domains. Read multiplication, powers, and grouping precisely. Substitute complete signed values with parentheses. Expressions describe quantities; equations impose conditions; identities hold throughout a stated domain.

## Independent exercises

### A. Fluency

- **1.01:** Evaluate \(5x+2\) at \(x=4\).
- **1.02:** Evaluate \(x^2-4x\) at \(x=-3\).
- **1.03:** Evaluate \(6a-2b\) at \(a=2,\ b=-1\).
- **1.04:** Evaluate \((p+q)/2\) at \(p=3,\ q=8\).
- **1.05:** Write an expression for five less than three times \(n\).
- **1.06:** Write an expression for twice the sum of \(x\) and 4.

### B. Understanding

- **1.07:** Explain the difference between \(3x\) and \(x^3\), using \(x=2\).
- **1.08:** Is \(7x-1\) an equation? Explain.
- **1.09:** Give a suitable domain for a variable counting passengers on one bus with 40 seats, assuming no standing passengers.

### C. Error analysis

- **1.10:** A learner substitutes \(x=-2\) into \(x^2\) and gets \(-4\). Correct the substitution.
- **1.11:** A learner translates “four less than \(x\)” as \(4-x\). Check with \(x=10\) and correct it.

### D. Applications

- **1.12:** Tickets cost ₦1,500 each with a single booking fee of ₦200. Write the cost for \(n\) tickets and evaluate it for 6 tickets.
- **1.13:** A rectangle has \(l=7.5\) m and \(w=2\) m. Evaluate its area and perimeter.
- **1.14:** A temperature \(t\) rises by 8 degrees. Write the new temperature and evaluate it when \(t=-5\).

### E. Transfer and review

- **1.15:** Evaluate \(3x+1\) at \(x=1/2\).
- **1.16:** Evaluate \(2(a+b)\) and \(2a+2b\) at \(a=-1,\ b=4\). Do matching results at this one input alone prove an identity?
- **1.17:** Give a value of \(x\) showing that \(2x+3\) and \(2(x+3)\) are not identical.
- **1.18:** The expression \(10/(x-2)\) is not defined for one real value of \(x\). Find it and explain.
- **1.19:** A price \(p\) increases by 15%. Write the new price as a single multiple of \(p\).

### F. Optional challenge

- **1.20:** Is \(x+x^2=2x^2\) an identity? Give a counterexample, then find two values at which it nevertheless happens to be true.



---

# 2. Simplifying and Expanding Expressions

**Starting point:** Variables, substitution, and grouping (Chapter 1).

**Destination:** Collect like terms, distribute multiplication correctly, and distinguish a shorter expression from a different expression.

## Readiness check

- **2.R1:** Evaluate \(3x+4\) at \(x=-2\).
- **2.R2:** Calculate \(-7+3\).
- **2.R3:** Evaluate \(2(5+3)\).

Revisit substitution in Chapter 1 or signed arithmetic in Volume 1 as needed.

## 2.1 Terms include their signs

In \(4x+7-2x\), the **terms** are \(4x,\ 7,\ -2x\). They are the parts separated by addition or subtraction at the outermost level. The minus belongs with the term it introduces.

The coefficients of \(4x\) and \(-2x\) are 4 and \(-2\). A term without a variable, such as 7, is a **constant term**.

In \(x\), the understood coefficient is 1. In \(-x\), it is \(-1\).

Expressions such as \(3(x+2)\) have a grouped factor. The plus sign inside the parentheses does not split the whole expression into \(3x\) and 2: multiplication still applies to the entire group.

## 2.2 Like terms name the same algebraic unit

Three lengths of size \(x\), added to two more lengths of the same size, give five lengths of size \(x\):

\[
3x+2x=(3+2)x=5x.
\]

This works for negative and fractional values too; it follows from distribution, not only a picture of positive lengths.

Terms are **like terms** when their variable parts are identical, including exponents. Thus:

- \(3x\) and \(-7x\) are like.
- \(2ab\) and \(5ba\) are like because \(ab=ba\).
- \(x\) and \(x^2\) are not like.
- \(3x\) and \(3y\) are not like unless an extra condition identifies \(x\) with \(y\).

### Worked example: simplify \(5x+3-2x+8\)

Group like terms, carrying their signs:

\[
5x-2x+3+8=3x+11.
\]

We combined coefficients 5 and \(-2\), and constants 3 and 8. We did not turn the expression into a single term because \(3x\) and 11 are different types.

Simplifying means rewriting as an **equivalent expression** on the relevant domain. It does not mean finding a numerical value when \(x\) has not been specified.

### Guided practice

- **2.G1:** Simplify \(7a-3+2a-8\). Then evaluate both the original and simplified expressions at \(a=2\).

## 2.3 Distribution explains expansion

For numbers, \(4(10+3)=40+12\). The same reasoning gives:

\[
a(b+c)=ab+ac.
\]

Multiplication distributes over addition. It also distributes over subtraction:

\[
a(b-c)=ab-ac.
\]

**Expanding** removes a product's brackets by distributing to every term inside.

:::figure distributive-area
An area model for positive lengths: splitting one side into x and 4 splits the area into 3x and 12. The distributive identity extends beyond this geometric illustration.
:::

### Worked example: \(3(2x-5)\)

Multiply 3 by both terms:

\[
3(2x-5)=6x-15.
\]

The area model above illustrates distribution with a different, positive-length example. The algebraic rule used here is valid for every real \(x\), including values that do not represent positive lengths.

## 2.4 A minus sign outside a bracket

Subtracting a group means adding the opposite of **every** term in it:

\[
-(x+4)=-x-4,\qquad -(x-4)=-x+4.
\]

Think of the outside minus as multiplication by \(-1\).

:::figure opposite-terms
Taking the opposite of a sum takes the opposite of each term. The sign belongs to the whole term, not just its variable.
:::

### Worked example: \(5x-(2x-7)\)

\[
5x-(2x-7)=5x-2x+7=3x+7.
\]

Why does the 7 become positive? We are subtracting \(-7\), which adds 7. Removing the bracket without changing that sign would change the expression.

### Worked example: \(-2(3x-4)+5(x+1)\)

Expand each group:

\[
-6x+8+5x+5=-x+13.
\]

Pause between expansion and collection. Combining both stages mentally can hide a missed sign.

### Guided practice

- **2.G2:** Expand and simplify \(4(x-2)-3(x+1)\). Check by substituting \(x=0\).

## 2.5 Products, powers, and unlike operations

\(3x+2x=5x\), but \(3x\times2x=6x^2\). Addition counts copies; multiplication multiplies coefficients and variable factors.

\(x+x=2x\), whereas \(x\times x=x^2\).

Likewise, \(2x^2+3x^2=5x^2\), not \(5x^4\). We have five copies of \(x^2\), not a product containing four factors of \(x\).

There is no general identity \(x+y=xy\). At \(x=2,\ y=3\), the values are 5 and 6.

### Worked example: fractional coefficients

\[
\frac12x+\frac34x=\left(\frac12+\frac34\right)x=\frac54x.
\]

The fraction arithmetic is unchanged. A fractional coefficient is simply a numerical multiplier.

**Computing connection:** Two expressions that agree for all permitted inputs are interchangeable for exact arithmetic. Checking a few inputs can expose an error, but does not itself prove equivalence. Floating-point software may also round differently for algebraically equivalent forms.

## Chapter summary

Carry signs with terms. Collect only matching variable parts. Expand by distributing to every term, and treat subtraction of a bracket as multiplication by \(-1\). Do not confuse addition with multiplication.

## Independent exercises

### A. Fluency

- **2.01:** Simplify \(8x-3x+6\).
- **2.02:** Simplify \(4a+3b-7a+2b\).
- **2.03:** Simplify \(6x^2+2x-4x^2+9x\).
- **2.04:** Expand \(5(2x-3)\).
- **2.05:** Expand and simplify \(3(x+4)+2(x-1)\).
- **2.06:** Simplify \(7-(2x-5)\).

### B. Understanding

- **2.07:** Explain why \(2x\) and \(2x^2\) are not like terms.
- **2.08:** Explain why \(-x\) has coefficient \(-1\).
- **2.09:** Does “simplify” always mean “turn into one term”? Explain with an example.

### C. Error analysis

- **2.10:** A learner writes \(4(x+3)=4x+3\). Correct the expansion.
- **2.11:** A learner writes \(6x-(2x-5)=4x-5\). Identify the sign error.

### D. Applications

- **2.12:** Two subscriptions cost \(200+30n\) and \(100+20n\) naira respectively for \(n\) units. Write their combined cost in simplified form.
- **2.13:** A rectangle has length \(x+3\) and width \(x\), in metres. Write and simplify its perimeter. Assume \(x>0\).
- **2.14:** A shopper buys 3 items costing \(p+50\) naira each and pays a fixed ₦100 fee. Write the total and expand it.

### E. Transfer and review

- **2.15:** Simplify \((2/3)x+(1/6)x\).
- **2.16:** Expand and simplify \(-3(2y+1)+4(y-2)\).
- **2.17:** Simplify \(2ab+3ba-ab\).
- **2.18:** Evaluate both \(3(x+2)-x\) and its simplified form at \(x=-4\).
- **2.19:** Give a counterexample to \(x+x=x^2\).

### F. Optional challenge

- **2.20:** Simplify \(2[3(x-1)+4]-5(x+2)\). Explain why the result is equivalent to the original for every real \(x\).



---

# 3. Solving Linear Equations

**Starting point:** Equivalent expressions and distribution (Chapter 2).

**Destination:** Solve one-variable linear equations, check solutions in the original equation, and recognise equations with no solution or infinitely many solutions.

## Readiness check

- **3.R1:** Simplify \(4x+2x-5\).
- **3.R2:** Expand \(3(x-2)\).
- **3.R3:** Calculate \(7/2-3/2\).

Review Chapter 2 or fraction arithmetic if needed.

## 3.1 Solving preserves equality

An equation is a condition, not a command to calculate one side. A **solution** is an allowed value making its two sides equal.

In \(x+4=11\), the value \(x=7\) is a solution because \(7+4=11\). Eight is not: \(8+4\ne11\).

Think of equal sides as a balanced scale. Adding or removing the same amount on both sides preserves balance. Multiplying or dividing both sides by the same **nonzero** number also preserves equality in both directions.

:::figure balance
The two sides start equal. Removing the same three units from each leaves x equal to four units.
:::

The aim is to rewrite the equation until the variable is isolated, while preserving exactly the same solutions.

### Worked example: \(3x+5=20\)

Subtract 5 from both sides:

\[
3x=15.
\]

Divide both sides by 3:

\[
x=5.
\]

Check in the original: \(3(5)+5=20\). Both sides are 20.

The phrase “move 5 across and change its sign” is only shorthand for subtracting 5 from **both** sides. Thinking in balanced operations is more reliable when the equation becomes unfamiliar.

## 3.2 Why “nonzero” matters

Dividing by zero is undefined. Multiplying an equation by zero is allowed arithmetically, but loses information: \(x=5\) becomes \(0=0\), which every real \(x\) satisfies.

Likewise, dividing by an expression containing the variable can discard a case where that expression is zero. Until those cases are examined, do not treat such division as automatically reversible.

For the linear equations here, dividing by a known nonzero numerical coefficient is safe.

## 3.3 Variables on both sides

### Worked example: \(5x-7=2x+8\)

Subtract \(2x\) from both sides:

\[
3x-7=8.
\]

Add 7 to both sides, then divide by 3:

\[
3x=15,\qquad x=5.
\]

Check: left side \(25-7=18\); right side \(10+8=18\).

Subtracting \(5x\) instead would also work, producing \(-7=-3x+8\). There is no requirement to keep the variable on a particular side.

### Guided practice

- **3.G1:** Solve \(7x+4=3x+20\), stating the operation applied to both sides.

## 3.4 Brackets and fractions

### Worked example: \(2(x-3)+5=x+8\)

First expand and collect:

\[
2x-6+5=x+8,\qquad2x-1=x+8.
\]

Subtract \(x\) and add 1:

\[
x=9.
\]

Original check: \(2(9-3)+5=17\) and \(9+8=17\).

### Worked example: \(\frac{x}{3}+\frac12=\frac52\)

The denominators are known nonzero constants. Multiply every term on both sides by their LCM, 6:

\[
2x+3=15.
\]

Subtract 3 and divide by 2: \(x=6\).

Why does the fraction disappear? \(6(x/3)=2x\), while \(6(1/2)=3\). Multiplication applies to the **whole side**, not only to the term that looks inconvenient.

For \((x+1)/4=3\), multiplying by 4 gives \(x+1=12\), not \(x+4=12\). The bar groups the numerator.

### Guided practice

- **3.G2:** Solve \((x-2)/3+1=5\). Check in the original.

## 3.5 No solution and every value

### Worked example: \(2(x+3)=2x+6\)

Expand and subtract \(2x\):

\[
6=6.
\]

This is true regardless of \(x\). Every real value is a solution. The equation is an identity.

### Worked example: \(2(x+3)=2x+7\)

The same steps give \(6=7\), a contradiction. No real value satisfies the original equation.

When the variable disappears, **read the remaining statement**. Do not automatically report zero. A true numerical statement means every allowed value; a false one means none.

A usual linear equation can be written \(ax+b=0\), where \(a\) and \(b\) are fixed numbers and \(a\ne0\). It then has one solution, \(x=-b/a\). When \(a=0\), the special cases above explain what happens instead.

## 3.6 From a sentence to an equation

### Worked example: an unknown price

Three identical notebooks and a ₦200 fee cost ₦1,700 altogether. Let \(p\) be one notebook's price in naira:

\[
3p+200=1700.
\]

Subtract 200: \(3p=1500\). Divide by 3: \(p=500\).

Answer in context: **one notebook costs ₦500**. Checking \(3\times500+200=1,700\) verifies the original purchase, not merely the last algebraic line.

## Chapter summary

Use reversible operations on both sides, expand carefully, and multiply every term when clearing constant denominators. Check the original equation. If the variable disappears, distinguish a true statement from a contradiction.

## Independent exercises

### A. Fluency

- **3.01:** Solve \(x+9=14\).
- **3.02:** Solve \(4x-7=21\).
- **3.03:** Solve \(5-2x=17\).
- **3.04:** Solve \(7x+3=4x+18\).
- **3.05:** Solve \(3(x-2)=2x+5\).
- **3.06:** Solve \(x/4+1/2=3\).

### B. Understanding

- **3.07:** Why does subtracting the same expression from both sides preserve the solutions?
- **3.08:** Explain why multiplying an equation by zero may lose information.
- **3.09:** What does it mean if valid simplification gives \(0=0\)? What if it gives \(0=5\)?

### C. Error analysis

- **3.10:** A learner multiplies \(x/2+3=7\) by 2 and writes \(x+3=14\). Correct the step and solve.
- **3.11:** A learner simplifies \(4x+1=4x+6\) and reports \(x=0\). Explain the correct conclusion.

### D. Applications

- **3.12:** Four identical items and a ₦300 delivery fee cost ₦3,100. Find the price per item.
- **3.13:** A rectangle has width \(x\) cm and length \(x+5\) cm. Its perimeter is 34 cm. Find both dimensions.
- **3.14:** A number is tripled and then reduced by 8, giving 19. Form and solve an equation.

### E. Transfer and review

- **3.15:** Solve \(2(x+4)=2x+8\).
- **3.16:** Solve \(3(x+1)=3x+4\).
- **3.17:** Solve \((2x-1)/5=3\).
- **3.18:** Solve \(0.4x+1.2=3.6\).
- **3.19:** Solve \(2x/3-1/4=5/12\).

### F. Optional challenge

- **3.20:** Solve \(4-2[3-(x-1)]=3x-7\). Check your result by evaluating each original side.



---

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



---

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



---

# 6. Indices, Roots, and Exact Values

**Starting point:** Powers and square roots from Volume 1; algebraic notation and signed arithmetic.

**Destination:** Use index laws with their conditions, simplify square-root expressions, and distinguish exact forms from decimal approximations.

## Readiness check

- **6.R1:** Calculate \(2^4\) and \(2^3\).
- **6.R2:** Evaluate \(\sqrt{49}\).
- **6.R3:** Evaluate \((-3)^2\) and \(-3^2\).

Review powers, principal square roots, and grouping in Volume 1 if needed.

## 6.1 Indices count repeated factors

An **index** is another name for an exponent. For positive integers \(m,n\):

\[
x^m x^n=x^{m+n}.
\]

For example, \(x^3x^2\) contains five factors of \(x\).

Raising a power to a positive integer power repeats the entire group:

\[
(x^m)^n=x^{mn}.
\]

Thus \((x^2)^3=(xx)(xx)(xx)=x^6\). It is not \(x^5\).

For a product, \((xy)^n=x^ny^n\). All factors are repeated. There is no corresponding rule \((x+y)^n=x^n+y^n\) in general.

### Worked example: \((3x^2)^3\)

Cube the coefficient as well as the variable part:

\[
(3x^2)^3=3^3x^6=27x^6.
\]

## 6.2 Division, zero, and negative indices

When \(x\ne0\), cancelling repeated factors gives:

\[
\frac{x^m}{x^n}=x^{m-n}.
\]

The nonzero condition matters because the original denominator must exist.

For nonzero \(x\), consistency gives:

\[
x^0=1,\qquad x^{-n}=\frac1{x^n}.
\]

A negative index gives a reciprocal, not the negative of a power. Thus \(2^{-3}=1/8\), while \(-2^3=-8\).

### Worked example: simplify \(\frac{6x^5}{3x^2}\)

The original requires \(x\ne0\). Divide coefficients and subtract exponents:

\[
\frac{6x^5}{3x^2}=2x^3,\qquad x\ne0.
\]

The simplified expression alone could be evaluated at zero, but it would not give a value to the original fraction there. Keep the restriction.

### Guided practice

- **6.G1:** Simplify \((2a^3)^2/a^2\), stating the original restriction.

## 6.3 Square roots and positive lengths

For \(a\ge0\), \(\sqrt a\) is the nonnegative number whose square is \(a\).

For nonnegative \(a,b\):

\[
\sqrt{ab}=\sqrt a\,\sqrt b.
\]

For \(a\ge0,\ b>0\), \(\sqrt{a/b}=\sqrt a/\sqrt b\).

These real-number conditions prevent misleading calculations with roots of negative numbers.

### Worked example: simplify \(\sqrt{72}\)

Find a perfect-square factor:

\[
\sqrt{72}=\sqrt{36\times2}=6\sqrt2.
\]

The exact answer is \(6\sqrt2\). A calculator gives approximately 8.485, but that rounded number is not an identical replacement.

An irrational square root left in exact form is often called a **surd**. A number is **rational** if it can be written as an integer divided by a nonzero integer; otherwise it is irrational. Numbers such as \(\sqrt2\) are irrational, although proving that fact is beyond what we need here.

:::figure root-squares
A square of area 72 has side √72. Factoring the area as 36 × 2 explains the exact scale factor 6 in 6√2.
:::

## 6.4 Combining root terms

Root terms can be like terms:

\[
3\sqrt2+5\sqrt2=8\sqrt2.
\]

But \(3\sqrt2+5\sqrt3\) cannot be combined by adding coefficients. Their root parts differ.

### Worked example: \(\sqrt{50}+\sqrt8\)

Simplify each first:

\[
\sqrt{50}=5\sqrt2,\qquad\sqrt8=2\sqrt2,
\]

so the sum is \(7\sqrt2\).

Do not write \(\sqrt{50}+\sqrt8=\sqrt{58}\). Root notation does not distribute over addition. The easy test \(\sqrt9+\sqrt{16}=7\), whereas \(\sqrt{25}=5\), disproves that proposed rule.

### Guided practice

- **6.G2:** Simplify \(\sqrt{75}-\sqrt{12}\) exactly.

## 6.5 The square root of a square

It is tempting to say \(\sqrt{x^2}=x\). That fails at \(x=-4\):

\[
\sqrt{(-4)^2}=\sqrt{16}=4,\quad\text{not }-4.
\]

The correct identity for real \(x\) is:

\[
\sqrt{x^2}=\lvert x\rvert.
\]

Absolute value selects the nonnegative distance from zero. If a problem states \(x\ge0\), the simpler answer \(x\) is then valid.

Similarly, \(\sqrt{9x^2}=3\lvert x\rvert\). A diagram of a positive length alone would not justify silently assuming all algebraic variables are positive.

## 6.6 Fractional indices: a controlled introduction

For \(x\ge0\), define \(x^{1/2}=\sqrt x\). For nonnegative \(x\):

\[
x^{3/2}=(\sqrt x)^3.
\]

Thus \(16^{3/2}=4^3=64\).

A cube root is a number whose cube gives the original. Since \(2^3=8\), \(\sqrt[3]8=2\); since \((-2)^3=-8\), \(\sqrt[3]{-8}=-2\).

For positive \(x\), a rational exponent \(m/n\), with integer \(m\) and positive integer \(n\), means take the \(n\)th root and then the \(m\)th power. Negative \(m\) adds the reciprocal. Positive bases keep these laws unambiguous in this chapter.

Do not extend every rule for positive bases carelessly to negative bases and arbitrary fractional exponents. For example, the real square root of \(-4\) does not exist. We will state positive-base assumptions when using general fractional powers.

### Worked example: \(27^{2/3}\)

The cube root of 27 is 3; squaring it gives 9:

\[
27^{2/3}=3^2=9.
\]

## 6.7 Dividing by a root without rounding

An exact answer may contain a root in its denominator. Multiplying numerator and denominator by the same nonzero root can give an equivalent form with a rational denominator, called **rationalising the denominator**.

### Worked example: \(\frac3{\sqrt2}\)

Since \(\sqrt2\ne0\), multiplying by \(\sqrt2/\sqrt2=1\) preserves the value:

\[
\frac3{\sqrt2}
=\frac{3\sqrt2}{\sqrt2\,\sqrt2}
=\frac{3\sqrt2}{2}.
\]

Both the first and final forms are exact. Rationalising is a useful rewriting convention, not a claim that the original form is invalid. A denominator containing a sum needs a different factor; do not cancel a root across an addition sign.

## Chapter summary

Index laws describe repeated products and quotients, with nonzero restrictions for division and reciprocals. Extract perfect-square factors from roots, combine matching root parts, and remember \(\sqrt{x^2}=\lvert x\rvert\), not automatically \(x\).

## Independent exercises

### A. Fluency

- **6.01:** Simplify \(x^4x^3\).
- **6.02:** Simplify \((2a^2)^3\).
- **6.03:** Simplify \(12y^5/(3y^2)\), giving its restriction.
- **6.04:** Write \(x^{-3}\) without a negative index, giving its restriction.
- **6.05:** Simplify \(\sqrt{48}\).
- **6.06:** (a) Simplify \(\sqrt{18}+\sqrt8\). (b) Rationalise the denominator of \(2/\sqrt5\).

### B. Understanding

- **6.07:** Why does multiplying same-base powers add indices, whereas raising a power to a power multiplies indices?
- **6.08:** Explain why the restriction \(x\ne0\) remains when \(x^2/x\) simplifies to \(x\).
- **6.09:** Explain why \(\sqrt{x^2}\) may differ from \(x\).

### C. Error analysis

- **6.10:** A learner writes \((3x)^2=3x^2\). Correct it.
- **6.11:** A learner writes \(\sqrt9+\sqrt{16}=\sqrt{25}=5\). Correct the computation and the proposed rule.

### D. Applications

- **6.12:** A square has area \(50\text{ cm}^2\). Give its side length exactly.
- **6.13:** A positive length is multiplied by 3. By what factor is the square of that length multiplied?
- **6.14:** A population doubles each round from 5 units. Give an expression for its count after \(n\) rounds and find the count after 4 rounds, assuming \(n\) is a nonnegative integer.

### E. Transfer and review

- **6.15:** Evaluate \(25^{3/2}\).
- **6.16:** Evaluate \(32^{2/5}\).
- **6.17:** Simplify \(2\sqrt{27}-\sqrt{12}\).
- **6.18:** Simplify \(\sqrt{16x^2}\) for real \(x\).
- **6.19:** Simplify \((a^3b^2)^2/(ab)\), stating all original restrictions.

### F. Optional challenge

- **6.20:** Is \((x+y)^2=x^2+y^2\) an identity? Give a counterexample and find an expression for the difference between its two sides by expanding the product \((x+y)(x+y)\) using distribution.



---

# 7. Polynomials, Products, and Factorisation

**Starting point:** Like terms, distribution, and indices (Chapters 2 and 6).

**Destination:** Expand products, recognise polynomial structure, and reverse distribution to factor common algebraic forms.

## Readiness check

- **7.R1:** Expand \(3(x+4)\).
- **7.R2:** Simplify \(x^2x^3\).
- **7.R3:** Find two integers whose product is 12 and whose sum is 7.

Review distribution, index laws, or integer factors as needed.

## 7.1 What makes an expression a polynomial?

A **polynomial in \(x\)** is a finite sum of terms consisting of a numerical coefficient times a nonnegative integer power of \(x\).

Examples include \(3x^2-2x+7,\ x^5+1,\) and 8.

Expressions \(1/x,\ x^{-2},\) and \(\sqrt x\) are not polynomials in \(x\), because their variable powers do not meet that definition.

For a nonzero polynomial, the **degree** is the highest power with a nonzero coefficient after simplification. Thus \(4x^3-x+2\) has degree 3. A nonzero constant has degree 0. We do not assign a degree to the zero polynomial in this book.

Degree 1 is **linear**, degree 2 **quadratic**, and degree 3 **cubic**. A one-term polynomial is a monomial; two terms make a binomial; three make a trinomial.

These names describe structure. They do not tell you that an equation has already been formed or solved.

## 7.2 Multiply every term in one bracket by every term in the other

### Worked example: \((x+3)(x+2)\)

Distribute the first bracket over the second:

\[
(x+3)(x+2)=x(x+2)+3(x+2).
\]

Expand each product and collect:

\[
x^2+2x+3x+6=x^2+5x+6.
\]

There are four pairwise products. A grid helps prevent missed terms:

| × | \(x\) | \(2\) |
|---|---|---|
| \(x\) | \(x^2\) | \(2x\) |
| \(3\) | \(3x\) | \(6\) |

:::figure product-grid
For positive x, a rectangle with sides x + 3 and x + 2 splits into four regions with areas x², 2x, 3x, and 6.
:::

### Worked example: \((2x-1)(x+4)\)

\[
2x^2+8x-x-4=2x^2+7x-4.
\]

Carry each term's sign. A grid or distribution works regardless of whether factors are written in increasing or decreasing order.

### Guided practice

- **7.G1:** Expand \((x-5)(x+2)\). Check the result at \(x=0\).

## 7.3 Factorising reverses expansion

To **factorise** is to rewrite as a product of factors. The sum \(6x+12\) becomes:

\[
6x+12=6(x+2).
\]

The common factor is 6. Divide each term by 6 to find what remains inside the bracket. Multiplying back checks the result.

### Worked example: \(12x^3-8x^2\)

The numerical GCF is 4. Every term contains at least two factors of \(x\), so the greatest common monomial factor is \(4x^2\):

\[
12x^3-8x^2=4x^2(3x-2).
\]

Unlike simplifying a fraction, writing this identity does not divide the entire expression by \(x^2\). It remains valid at \(x=0\), where both sides are zero.

Always look for a common factor before attempting a more specialised pattern.

## 7.4 Recognise three important product patterns

Expanding gives:

\[
(a+b)^2=a^2+2ab+b^2,
\]

\[
(a-b)^2=a^2-2ab+b^2,
\]

\[
(a+b)(a-b)=a^2-b^2.
\]

The last is the **difference of two squares**. Its middle terms cancel. In a squared sum or difference, they combine instead.

Examples:

\[
x^2-25=(x-5)(x+5),
\qquad x^2+6x+9=(x+3)^2.
\]

The sum \(x^2+25\) does not factor as \((x+5)(x-5)\); that product gives \(x^2-25\). Over real coefficients it has no factorisation into two nonconstant linear factors.

## 7.5 Factor quadratics by matching products and sums

### Worked example: \(x^2+5x+6\)

In \((x+r)(x+s)\), expansion gives:

\[
x^2+(r+s)x+rs.
\]

We need \(r+s=5\) and \(rs=6\). The pair is 2 and 3:

\[
x^2+5x+6=(x+2)(x+3).
\]

For \(x^2-x-6\), the product is \(-6\) and sum is \(-1\). Choose \(-3\) and 2:

\[
x^2-x-6=(x-3)(x+2).
\]

The signs come from both conditions, not from guessing based on the constant term alone.

### Worked example: \(6x^2+11x+3\)

The product of leading and constant coefficients is \(6\times3=18\). Find two numbers with product 18 and sum 11: 9 and 2.

Split the middle term, then factor by grouping:

\[
6x^2+9x+2x+3
=3x(2x+3)+(2x+3)
=(3x+1)(2x+3).
\]

The shared factor is now the whole bracket \(2x+3\). Check by re-expanding.

If no integer pair works, the polynomial may not factor over integers. Do not conclude that every quadratic has two integer factors. Chapter 10 develops methods that do not depend on finding them.

### Guided practice

- **7.G2:** Factorise \(x^2-7x+12\) and check by expansion.

## 7.6 A sensible factorisation strategy

1. Collect like terms if necessary.
2. Take out a common factor.
3. Check for a difference of squares or perfect square.
4. For a quadratic, test product-and-sum pairs or grouping.
5. Expand the proposed result to verify it.

For \(2x^2-18\), take out 2 before using squares:

\[
2x^2-18=2(x^2-9)=2(x-3)(x+3).
\]

The equality is a statement about expressions. Finding factors is not the same as solving an equation; the zero-product connection comes in Chapter 10.

## Chapter summary

Polynomials use nonnegative integer powers. Expand by distributing all term pairs. Factor by reversing distribution, starting with common factors. Special patterns and product-and-sum matching help, but every proposed factorisation should expand back correctly.

## Independent exercises

### A. Fluency

- **7.01:** Expand \((x+4)(x+3)\).
- **7.02:** Expand \((2x-3)(x+5)\).
- **7.03:** Factorise \(8x+12\).
- **7.04:** Factorise \(15x^3-10x^2\).
- **7.05:** Factorise \(x^2-49\).
- **7.06:** Factorise \(x^2+7x+12\).

### B. Understanding

- **7.07:** Why is \(x^2+1/x\) not a polynomial in \(x\)?
- **7.08:** Explain why factorising \(x^2+3x\) as \(x(x+3)\) remains valid at zero.
- **7.09:** Why is checking only the constant term insufficient when proposing factors of a quadratic?

### C. Error analysis

- **7.10:** A learner writes \((x+5)^2=x^2+25\). Correct the expansion.
- **7.11:** A learner writes \(x^2+16=(x-4)(x+4)\). Check and correct the claim.

### D. Applications

- **7.12:** A rectangle has sides \(x+2\) and \(x+5\) metres, with \(x>0\). Express its area as an expanded polynomial.
- **7.13:** A square's side increases from \(x\) to \(x+3\) metres, with \(x>0\). Express the increase in area in simplified form.
- **7.14:** A cost expression is \(6n+9\) naira. Factor it to show a common numerical unit.

### E. Transfer and review

- **7.15:** Factorise \(x^2-2x-15\).
- **7.16:** Factorise \(2x^2+7x+3\).
- **7.17:** Factorise \(3x^2-27\) fully over integers.
- **7.18:** Simplify \(2x^3+4x-x^3+5\), then state its degree.
- **7.19:** Factorise \(ax+ay+bx+by\) by grouping.

### F. Optional challenge

- **7.20:** Show that the difference between the squares of two consecutive integers \(n+1\) and \(n\) is odd. Use expansion and explain what the resulting form tells you.



---

# 8. Algebraic Fractions and Their Restrictions

**Starting point:** Factorisation, fraction arithmetic, and linear equations (Chapters 3 and 7).

**Destination:** Simplify and combine rational expressions, retain excluded values, and solve simple equations with variable denominators.

## Readiness check

- **8.R1:** Simplify \(12/18\).
- **8.R2:** Factorise \(x^2-9\).
- **8.R3:** Solve \(3x-2=7\).

Review Volume 1's fractions or Chapters 3 and 7 if needed.

## 8.1 The denominator still cannot be zero

An **algebraic fraction**, or rational expression when its numerator and denominator are polynomials, follows the same arithmetic rules as ordinary fractions.

\[
\frac{3x+1}{x-2}
\]

is defined for real \(x\ne2\). The numerator may be zero; the denominator may not.

Write exclusions **before** simplifying. Factorising a denominator makes its zeros visible. For \(1/[x(x-3)]\), the exclusions are \(x\ne0\) and \(x\ne3\).

:::figure excluded-values
Excluded values are holes in the original domain. A simpler formula does not fill them in for the original expression.
:::

## 8.2 Cancel common factors, not terms

### Worked example: \(\frac{6x}{9x}\)

The original requires \(x\ne0\). Factor numerator and denominator:

\[
\frac{6x}{9x}=\frac{3x\cdot2}{3x\cdot3}=\frac23,\qquad x\ne0.
\]

We divided numerator and denominator by the same nonzero **factor** \(3x\).

### Worked example: \(\frac{x^2-9}{x-3}\)

Original restriction: \(x\ne3\). Factor:

\[
\frac{(x-3)(x+3)}{x-3}=x+3,\qquad x\ne3.
\]

At \(x=3\), the original is \(0/0\), undefined. The fact that the simpler expression gives 6 there does not assign a value to the original.

By contrast:

\[
\frac{x+3}{x}\ne1+3\quad\text{in general}.
\]

The \(x\) in the numerator is a term of a sum, not a factor of the complete numerator. You may split correctly as \(1+3/x\), for \(x\ne0\).

### Guided practice

- **8.G1:** Simplify \((x^2-4)/(x+2)\), stating the original exclusion.

## 8.3 Multiplication and division

For multiplication, factor, cancel common nonzero factors, and multiply what remains.

### Worked example: \(\frac{x^2-1}{x}\cdot\frac{x}{x+1}\)

The original restrictions are \(x\ne0,-1\). Factor \(x^2-1=(x-1)(x+1)\), then cancel:

\[
\frac{(x-1)(x+1)}x\cdot\frac{x}{x+1}=x-1,\qquad x\ne0,-1.
\]

Division adds a condition: **the divisor itself must not be zero**, as well as having valid denominators.

### Worked example: \(\frac{x}{x-1}\div\frac{x}{x+2}\)

Original denominator exclusions: \(x\ne1,-2\). The second fraction is zero at \(x=0\), so exclude zero too.

Now invert the divisor:

\[
\frac{x}{x-1}\cdot\frac{x+2}{x}
=\frac{x+2}{x-1},\qquad x\ne1,-2,0.
\]

The simplified expression hides two original restrictions. List restrictions from the original operation, not just its final appearance.

## 8.4 Addition needs a common denominator

### Worked example: \(\frac1x+\frac1{x+1}\)

Original domain: \(x\ne0,-1\). Use \(x(x+1)\) as a common denominator.

- The first denominator needs factor \(x+1\), so multiply its numerator by \(x+1\) too.
- The second needs factor \(x\), so multiply its numerator by \(x\).

\[
\frac1x+\frac1{x+1}
=\frac{x+1}{x(x+1)}+\frac{x}{x(x+1)}
=\frac{2x+1}{x(x+1)}.
\]

Do not simply replace both denominators and leave the numerators unchanged; that changes each fraction's value.

### Worked example: subtraction and a grouped numerator

\[
\frac2x-\frac3{x+1}
=\frac{2(x+1)-3x}{x(x+1)}
=\frac{2-x}{x(x+1)},\qquad x\ne0,-1.
\]

Keep the subtracted numerator in parentheses until its signs are handled.

When denominators share a factor, their product is a valid common denominator but may not be the simplest choice. For \(1/x+1/(2x)\), use \(2x\), giving \(3/(2x)\), for \(x\ne0\).

### Guided practice

- **8.G2:** Combine \(2/(x-1)+1/(x+1)\) into one fraction and state the restrictions.

## 8.5 Equations with variable denominators

### Worked example: \(\frac2{x-1}=3\)

First exclude \(x=1\). On the remaining domain, multiply by nonzero \(x-1\):

\[
2=3(x-1),\qquad2=3x-3,\qquad x=\frac53.
\]

Check in the original: denominator \(5/3-1=2/3\), so \(2/(2/3)=3\). The value is allowed.

### Worked example: \(\frac1{x-1}=\frac{x}{x-1}\)

First \(x\ne1\). Multiplying by \(x-1\) gives \(1=x\). But the candidate \(x=1\) is excluded, so there is **no solution**.

The issue is not that multiplying by a known nonzero denominator is invalid. The issue is forgetting the domain when interpreting the transformed equation.

Always finish in two stages: find candidates, then test their restrictions and the original equation.

## 8.6 Equal on a domain is not identical everywhere

The expression \((x^2-1)/(x-1)\) and the expression \(x+1\) agree wherever the first is defined. They do not have the same natural domain.

When algebra is used in software, an “optimised” formula may accidentally accept an input that the original specification excluded. Retaining conditions is part of preserving meaning, not an optional footnote.

## Chapter summary

Record original exclusions. Cancel whole factors only. Division requires a nonzero divisor. Addition and subtraction need equivalent fractions with a common denominator. Check all equation candidates in the original domain.

## Independent exercises

### A. Fluency

- **8.01:** Simplify \(8x/(12x)\), including its restriction.
- **8.02:** Simplify \((x^2-16)/(x-4)\), including its restriction.
- **8.03:** Simplify \((x^2+5x+6)/(x+2)\), including its restriction.
- **8.04:** Multiply \((3/x)(x^2/6)\), including its restriction.
- **8.05:** Combine \(1/x+2/x\), including its restriction.
- **8.06:** Combine \(1/x+1/(x+2)\), including its restrictions.

### B. Understanding

- **8.07:** Why is zero allowed as a numerator but not as a denominator?
- **8.08:** Explain why \(x/x=1\) must retain \(x\ne0\).
- **8.09:** What additional condition is needed when dividing by a rational expression?

### C. Error analysis

- **8.10:** A learner simplifies \((x+5)/x\) to 6. Correct the reasoning.
- **8.11:** A learner solves \(1/(x-2)=x/(x-2)\) and gives \(x=1\). Is this answer valid? Check rather than assuming every denominator equation creates an excluded answer.

### D. Applications

- **8.12:** A rectangle has area \(x^2+3x\) square metres and width \(x\) metres, with \(x>0\). Find its length in simplified form.
- **8.13:** A fixed job takes \(120/r\) hours at rate \(r\) units per hour. Evaluate the time at \(r=15\) and state the physically suitable domain of \(r\).
- **8.14:** A group shares a ₦6,000 fee equally among \(n\) members. If the fee per member is ₦750, form and solve an equation for \(n\).

### E. Transfer and review

- **8.15:** Solve \(3/(x+1)=2\).
- **8.16:** Solve \(2/(x-3)=x/(x-3)\).
- **8.17:** Solve \(4/(x-2)=2/(x-2)\).
- **8.18:** Simplify \([x/(x+1)]\div[x/(x-2)]\), recording every restriction.
- **8.19:** Combine \(3/(x-1)-2/(x+1)\).

### F. Optional challenge

- **8.20:** Simplify \((x^2-4)/(x^2+x-6)\) and state every original exclusion. Explain why finding exclusions only from the simplified expression would miss a value.



---

# 9. Simultaneous Linear Equations

**Starting point:** One-variable linear equations, distribution, and substitution (Chapters 1–3).

**Destination:** Solve two linear conditions together, interpret their common solution, and recognise inconsistent or dependent systems.

## Readiness check

- **9.R1:** Solve \(3x+2=14\).
- **9.R2:** Expand \(2(5-y)\).
- **9.R3:** Evaluate \(2x+y\) at \(x=3,\ y=-1\).

Review Chapters 1–3 as needed.

## 9.1 One equation may leave many possibilities

If two ticket types cost ₦500 and ₦800, knowing that 10 tickets were sold does not tell you how many of each. Let their counts be \(x\) and \(y\). Then:

\[
x+y=10.
\]

Possible nonnegative integer pairs include \((0,10),(1,9),(2,8)\), and so on. An **ordered pair** \((x,y)\) records the first quantity first; \((2,8)\) is not interchangeable with \((8,2)\) when the ticket types differ.

Suppose the revenue was ₦6,200. A second condition is:

\[
500x+800y=6200.
\]

A **simultaneous solution** must satisfy both original equations at once. Solving one condition while ignoring the other is not enough.

## 9.2 Substitution replaces an equal quantity

### Worked example: \(x+y=10\), \(500x+800y=6200\)

From the first equation, \(x=10-y\). Replace \(x\) in the second:

\[
500(10-y)+800y=6200.
\]

Expand and collect:

\[
5000+300y=6200,\qquad y=4.
\]

Then \(x=10-4=6\).

Check both conditions: \(6+4=10\), and \(500(6)+800(4)=3000+3200=6200\).

Answer: **6 tickets of the first type and 4 of the second**.

Substitution works because the first equation says the two replaced quantities are equal. It is especially convenient when a variable is already isolated or has coefficient 1.

### Guided practice

- **9.G1:** Solve \(y=2x+1\) and \(x+y=10\). Check both equations.

## 9.3 Elimination combines equations to remove a variable

### Worked example: \(2x+y=11\), \(x-y=1\)

Add the complete left sides and complete right sides:

\[
(2x+y)+(x-y)=11+1.
\]

The \(y\)-terms cancel, leaving \(3x=12\), so \(x=4\). Substitute into \(x-y=1\): \(4-y=1\), giving \(y=3\).

Check: \(2(4)+3=11\), and \(4-3=1\).

The sum equation alone has many solutions, so it cannot replace the whole system by itself. Retain one original equation to recover and check the second variable.

### Worked example: make coefficients match

Solve:

\[
2x+3y=13,\qquad3x-2y=0.
\]

Multiply the first equation by 2 and the second by 3:

\[
4x+6y=26,\qquad9x-6y=0.
\]

Add: \(13x=26\), so \(x=2\). Substitute into \(3x-2y=0\): \(6-2y=0\), so \(y=3\).

Multiplying an equation means multiplying **every term on both sides**, including its constant.

### Guided practice

- **9.G2:** Solve \(3x+2y=16\) and \(x-2y=0\) by elimination.

## 9.4 Zero, one, or infinitely many common solutions

Consider:

\[
x+y=4,\qquad2x+2y=10.
\]

Doubling the first would give \(2x+2y=8\), not 10. Subtracting produces \(0=2\), so there is **no simultaneous solution**.

Now compare:

\[
x+y=4,\qquad2x+2y=8.
\]

The second simply repeats the first in scaled form. Elimination gives \(0=0\). Every pair satisfying \(x+y=4\) satisfies both. There are infinitely many real pairs.

The domain still matters. If \(x,y\) must be nonnegative integers, there are only five such pairs: \((0,4),(1,3),(2,2),(3,1),(4,0)\).

Do not say that any two equations in two unknowns necessarily have one solution. Independence and consistency matter.

## 9.5 A geometric preview

On a coordinate plane, the horizontal axis records \(x\) and the vertical axis \(y\). The point \((3,2)\) is reached by moving 3 units right and 2 up from the origin \((0,0)\).

A linear equation in two variables, with at least one nonzero variable coefficient, describes a straight line of solution points. A simultaneous solution is a point shared by the lines.

:::figure crossing-lines
The lines meet at (3, 2). That point satisfies both x + y = 5 and x − y = 1.
:::

Distinct nonparallel lines meet once; distinct parallel lines never meet; coincident lines share every point. These pictures match the algebraic possibilities above.

:::figure parallel-coincident
Distinct parallel lines have no common point. When two equations describe the same line, every point of that line is shared.
:::

Graphs can illustrate a result, but reading a small diagram gives limited precision. Algebra gives an exact pair. Volume 3 develops graphing systematically.

## 9.6 Translate two independent pieces of information

### Worked example: counts and totals

A class buys 12 notebooks, some at ₦300 and some at ₦500. The total is ₦4,800. Let \(x\) be the cheaper count and \(y\) the dearer count.

\[
x+y=12,\qquad300x+500y=4800.
\]

Multiply the first by 300 and subtract:

\[
200y=1200,\qquad y=6,\quad x=6.
\]

The result must be a pair of nonnegative integers. A negative or fractional notebook count would signal incompatible data or a model that needs reconsideration.

## Chapter summary

A simultaneous solution satisfies every condition. Substitute equal expressions or eliminate a variable by combining complete equations. Retain enough information to recover both unknowns, and interpret contradiction, dependence, and domain restrictions correctly.

## Independent exercises

### A. Fluency

- **9.01:** Solve \(x+y=9,\ x-y=3\).
- **9.02:** Solve \(y=3x-2,\ x+y=10\).
- **9.03:** Solve \(2x+y=8,\ x-y=1\).
- **9.04:** Solve \(3x+2y=12,\ x+2y=8\).
- **9.05:** Solve \(2x+3y=7,\ 3x-2y=4\).
- **9.06:** Solve \(x+y=1,\ x-y=4\).

### B. Understanding

- **9.07:** Why must a proposed pair be checked in both original equations?
- **9.08:** Explain why adding two equations alone does not usually determine a unique pair.
- **9.09:** What does a contradiction after valid elimination tell you about the original system?

### C. Error analysis

- **9.10:** A learner doubles \(2x+3y=7\) and writes \(4x+6y=7\). Correct the operation.
- **9.11:** A learner finds \(x=4\) and stops when solving \(2x+y=11,\ x-y=1\). Complete the answer and checks.

### D. Applications

- **9.12:** Ten tickets cost a total ₦6,800. Some cost ₦500 and others ₦800. Find the count of each.
- **9.13:** Two numbers have sum 25 and difference 7, with the first larger. Find them.
- **9.14:** A rectangle has perimeter 30 cm and its length exceeds its width by 3 cm. Find both dimensions.

### E. Transfer and review

- **9.15:** Solve \(x+y=3,\ 2x+2y=8\).
- **9.16:** Describe all real solutions of \(x-y=2,\ 3x-3y=6\).
- **9.17:** Solve \(x/2+y=5,\ x-y=1\).
- **9.18:** Solve \(0.2x+0.1y=1.1,\ x-y=1\).
- **9.19:** List all nonnegative integer solutions of \(x+y=3,\ 2x+2y=6\).

### F. Optional challenge

- **9.20:** Solve \(2(x+y)=14\) and \(3x-y=9\). Explain why the first equation can be simplified before choosing an elimination method.



---

# 10. Quadratic Equations

**Starting point:** Linear equations, square roots, and factorisation (Chapters 3, 6, and 7).

**Destination:** Solve quadratics by factorisation, square roots, completing the square, or the quadratic formula; count real roots and interpret contextual restrictions.

## Readiness check

- **10.R1:** Factorise \(x^2-5x+6\).
- **10.R2:** Simplify \(\sqrt{20}\).
- **10.R3:** Expand \((x+3)^2\).

Review Chapters 6–7 before continuing if needed.

## 10.1 A squared unknown changes the problem

A **quadratic equation** can be written:

\[
ax^2+bx+c=0,\qquad a\ne0,
\]

where \(a,b,c\) are fixed real numbers. The condition \(a\ne0\) ensures the squared term is really present.

A solution is often called a **root**. A quadratic can have two distinct real roots, one repeated real root, or no real roots.

Before choosing a method, collect all terms on one side. \(x^2+3=4x\) becomes \(x^2-4x+3=0\). Factorisation for solving depends on having a product equal to **zero**, not an arbitrary number.

:::figure quadratic-roots
A quadratic can meet the horizontal zero level twice, touch it once, or never meet it. The algebra determines which real roots exist.
:::

## 10.2 Factorisation and the zero-product property

For real numbers, if \(AB=0\), at least one of \(A\) and \(B\) is zero. If \(A\ne0\), divide by \(A\) to get \(B=0\); otherwise \(A\) itself is zero.

### Worked example: \(x^2-5x+6=0\)

Factor:

\[
(x-2)(x-3)=0.
\]

Thus \(x-2=0\) **or** \(x-3=0\), giving \(x=2\) or \(x=3\). Check both in the original.

The roots are alternatives, not a claim that one value of \(x\) simultaneously equals both 2 and 3.

### Worked example: \(x^2=5x\)

Bring terms together and factor:

\[
x^2-5x=x(x-5)=0.
\]

The roots are 0 and 5. Dividing the original equation by \(x\) without considering zero would lose the root \(x=0\).

### Guided practice

- **10.G1:** Solve \(x^2+x-12=0\) by factorisation, then check both roots.

## 10.3 Square-root solutions and the meaning of ±

For \(x^2=9\), both \(3^2=9\) and \((-3)^2=9\), so \(x=3\) or \(-3\). Write \(x=\pm3\), where **±** means take either the plus or minus choice.

This does not change the definition \(\sqrt9=3\). The square-root symbol names one nonnegative value; solving an equation asks for every possible input.

### Worked example: \((x-2)^2=7\)

\[
x-2=\pm\sqrt7,\qquad x=2\pm\sqrt7.
\]

There are two real roots. For \((x-2)^2=0\), there is only \(x=2\). For \((x-2)^2=-7\), there are no real roots.

## 10.4 Completing the square

Not every quadratic has convenient integer factors. We can rewrite its variable terms as a square plus or minus a constant.

### Worked example: \(x^2+6x+2=0\)

Half the coefficient of \(x\) is 3, and \((x+3)^2=x^2+6x+9\). Add 9 to complete the square, then subtract 9 to preserve value:

\[
x^2+6x+2=(x+3)^2-9+2=(x+3)^2-7.
\]

Therefore:

\[
(x+3)^2=7,\qquad x=-3\pm\sqrt7.
\]

The method comes from the middle term \(2hx\) in \((x+h)^2\): to match \(6x\), use \(h=3\).

:::figure completing-square
For positive x, two strips of area 3x fit beside an x-by-x square. Adding the missing 3-by-3 corner completes a square of side x + 3. The algebraic identity itself is valid for all real x.
:::

### Worked example: a fractional half-coefficient

\[
x^2+3x=\left(x+\frac32\right)^2-\frac94.
\]

The square adds \(9/4\); subtracting the same amount keeps the expression equivalent. Fractions are normal here, not a sign that the method failed.

### Guided practice

- **10.G2:** Solve \(x^2-4x-1=0\) by completing the square. Give exact roots.

## 10.5 Deriving and using the quadratic formula

Start with \(ax^2+bx+c=0\), \(a\ne0\). Divide by \(a\) and move the constant:

\[
x^2+\frac ba x=-\frac ca.
\]

Half the coefficient of \(x\) is \(b/(2a)\). Add its square to both sides:

\[
\left(x+\frac b{2a}\right)^2=\frac{b^2-4ac}{4a^2}.
\]

Taking the two square-root branches and rearranging gives the familiar root set:

\[
\boxed{x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}}.
\]

In the intermediate square root, \(\sqrt{4a^2}=2\lvert a\rvert\). Replacing the absolute value by \(a\) in the final two-branch formula does not change the root set: if \(a<0\), it simply exchanges which branch is called plus and which minus.

The formula produces real roots only when the quantity inside the square root is nonnegative.

### Worked example: \(2x^2+3x-2=0\)

Identify \(a=2,\ b=3,\ c=-2\), keeping the negative sign in \(c\):

\[
x=\frac{-3\pm\sqrt{3^2-4(2)(-2)}}4
=\frac{-3\pm5}{4}.
\]

Roots: \(x=1/2\) or \(x=-2\). Check the original, or factor as \((2x-1)(x+2)=0\).

## 10.6 The discriminant

The number \(D=b^2-4ac\) is the **discriminant**:

| Value of \(D\) | Real-root behaviour |
|---|---|
| \(D>0\) | Two distinct real roots |
| \(D=0\) | One repeated real root |
| \(D<0\) | No real roots |

For \(x^2+4x+4=0\), \(D=0\) and \(x=-2\) is repeated. For \(x^2+1=0\), \(D=-4\), so there are no **real** roots. A later extension to complex numbers changes the number system, not this real-number conclusion.

## 10.7 Interpret the roots in a model

### Worked example: rectangle dimensions

A rectangle's width is \(x\) metres, its length \(x+3\) metres, and area \(40\text{ m}^2\). Require \(x>0\).

\[
x(x+3)=40,\qquad x^2+3x-40=0.
\]

Factor: \((x+8)(x-5)=0\), giving algebraic candidates \(-8\) and 5. Only 5 satisfies the length domain. The rectangle is **5 m by 8 m**.

Both candidates solve the algebraic equation, but only one solves the physical problem. Distinguish an algebraic root from an admissible model answer.

## Chapter summary

Put a quadratic into zero form. Use factors when convenient, keep both square-root branches, and use completing the square or the formula when needed. The discriminant counts real roots. Check original equations and contextual domains.

## Independent exercises

### A. Fluency

- **10.01:** Solve \(x^2-7x+12=0\).
- **10.02:** Solve \(x^2-9=0\).
- **10.03:** Solve \(x^2+5x=0\).
- **10.04:** Solve \((x-1)^2=5\).
- **10.05:** Solve \(x^2+4x-1=0\) by completing the square.
- **10.06:** Solve \(2x^2-x-3=0\).

### B. Understanding

- **10.07:** Why does dividing \(x^2=4x\) by \(x\) risk losing a solution?
- **10.08:** Explain the difference between \(\sqrt{16}\) and solving \(x^2=16\).
- **10.09:** What does a negative discriminant establish when the domain is real numbers?

### C. Error analysis

- **10.10:** A learner solves \((x-2)(x+3)=6\) by setting the factors equal to zero. Correct the starting step and solve.
- **10.11:** A learner substitutes \(c=5\) into the formula for \(x^2+2x-5=0\). Correct the coefficients and solve exactly.

### D. Applications

- **10.12:** A rectangle has width \(x\), length \(x+2\), and area \(24\text{ m}^2\). Find its positive dimensions.
- **10.13:** Two consecutive positive integers have product 56. Find them using an equation.
- **10.14:** A square's side is \(x\) metres. Increasing it by 2 metres increases area by \(28\text{ m}^2\). Find the original side using algebra.

### E. Transfer and review

- **10.15:** State the real-root count for \(3x^2+2x+1=0\), using the discriminant.
- **10.16:** Solve \(x^2-6x+9=0\).
- **10.17:** Solve \(3x^2=12\).
- **10.18:** Solve \(x^2=2x+8\).
- **10.19:** Solve \(x^2+x-1=0\) exactly.

### F. Optional challenge

- **10.20:** Solve \((x+1)^2=3(x+1)\) without expanding everything first. Explain which factor would be lost by an unsafe division.



---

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



---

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



---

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


---

# Worked Solutions


---

## Chapter 1



**1.R1** Multiplication first: \(6+12=\boxed{18}\).

**1.R2** Five negative units cancel five of the positives, leaving \(\boxed3\).

**1.R3** \(2/3+1/6=4/6+1/6=\boxed{5/6}\).

**1.G1** \(3(-2)^2+2(-2)-1=12-4-1=\boxed7\).

**1.G2** Let \(h\) be the hire duration in hours. Charge in naira: \(800+300h\). At \(h=4\), this is \(800+1,200=\boxed{\text{₦}2,000}\).

**1.01** \(5(4)+2=20+2=\boxed{22}\).

**1.02** \((-3)^2-4(-3)=9+12=\boxed{21}\).

**1.03** \(6(2)-2(-1)=12+2=\boxed{14}\).

**1.04** \((3+8)/2=11/2=\boxed{5.5}\).

**1.05** \(\boxed{3n-5}\). Start with three times the number, then subtract five.

**1.06** \(\boxed{2(x+4)}\). Parentheses make the entire sum the quantity being doubled.

**1.07** At \(x=2\), \(3x=6\) while \(x^3=8\). The first multiplies \(x\) by 3; the second multiplies three copies of \(x\).

**1.08** **No.** It is an expression. An equation needs an equality between expressions.

**1.09** **Integers from 0 to 40 inclusive.** Fractions and negative counts are unsuitable, and the capacity limits the upper end.

**1.10** Substitute the complete signed number: \(x^2=(-2)^2=\boxed4\). The expression \(-2^2=-4\) has a different grouping.

**1.11** At \(x=10\), four less is 6, but \(4-10=-6\). Correct expression: \(\boxed{x-4}\).

**1.12** Cost in naira: \(\boxed{1500n+200}\). Six tickets cost \(9,000+200=\boxed{\text{₦}9,200}\). The fixed fee is added only once.

**1.13** Area \(=7.5\times2=\boxed{15\text{ m}^2}\). Perimeter \(=2(7.5)+2(2)=\boxed{19\text{ m}}\).

**1.14** New temperature: \(\boxed{t+8}\). At \(-5\), it is \(-5+8=\boxed3\) degrees on the stated scale.

**1.15** \(3(1/2)+1=3/2+2/2=\boxed{5/2}\).

**1.16** Both give **6**. One matching input does not prove an identity: it verifies that input only. Chapter 2 explains the general distribution rule.

**1.17** For example, \(x=0\) gives 3 and 6. One counterexample proves they are not identical.

**1.18** \(\boxed{x=2}\), because the denominator becomes zero. Every other real value keeps that denominator nonzero.

**1.19** Keep the original 100% and add 15%: \(\boxed{1.15p}\).

**1.20** **Not an identity.** At \(x=2\), the sides are 6 and 8. They do match at **0 and 1**, as direct substitution shows. Matching in some cases does not mean matching in all cases.


---

## Chapter 2



**2.R1** \(3(-2)+4=-6+4=\boxed{-2}\).

**2.R2** \(-7+3=\boxed{-4}\).

**2.R3** Parentheses first: \(2(8)=\boxed{16}\).

**2.G1** \(7a+2a-3-8=\boxed{9a-11}\). At \(a=2\), both expressions give \(18-11=\boxed7\).

**2.G2** \(4x-8-3x-3=\boxed{x-11}\). At \(x=0\), the original gives \(-8-3=-11\), agreeing with the result.

**2.01** \((8-3)x+6=\boxed{5x+6}\).

**2.02** \((4-7)a+(3+2)b=\boxed{-3a+5b}\).

**2.03** \((6-4)x^2+(2+9)x=\boxed{2x^2+11x}\).

**2.04** Multiply both terms by 5: \(\boxed{10x-15}\).

**2.05** \(3x+12+2x-2=\boxed{5x+10}\).

**2.06** \(7-2x+5=\boxed{12-2x}\).

**2.07** One has variable part \(x\), the other \(x^2\). Their values do not maintain the same unit-like role as \(x\) varies, so their coefficients cannot simply be added.

**2.08** Multiplication by \(-1\) gives the opposite: \(-x=(-1)x\).

**2.09** **No.** For example, \(3x+2\) is already simplified in this sense; the variable and constant terms cannot be collected.

**2.10** The 4 multiplies the entire sum, so \(\boxed{4x+12}\). At \(x=0\), the original is 12, immediately exposing the proposed answer 3.

**2.11** Subtracting \(-5\) adds 5. Correct result: \(6x-2x+5=\boxed{4x+5}\).

**2.12** \(200+30n+100+20n=\boxed{300+50n}\) naira.

**2.13** \(2(x+3)+2x=\boxed{4x+6}\) metres.

**2.14** \(3(p+50)+100=3p+150+100=\boxed{3p+250}\) naira.

**2.15** \((4/6+1/6)x=\boxed{(5/6)x}\).

**2.16** \(-6y-3+4y-8=\boxed{-2y-11}\).

**2.17** Since \(ba=ab\), collect coefficients \(2+3-1\): \(\boxed{4ab}\).

**2.18** Simplify: \(3x+6-x=2x+6\). At \(-4\), both give \(\boxed{-2}\).

**2.19** For example, \(x=3\) gives \(x+x=6\) but \(x^2=9\). The equality does hold at some other inputs, which does not make it an identity.

**2.20** Expand the inner group first: \(3(x-1)+4=3x+1\). Then \(2(3x+1)-5(x+2)=6x+2-5x-10=\boxed{x-8}\). Each step uses distribution or collection of like terms, valid for every real \(x\).


---

## Chapter 3



**3.R1** \(\boxed{6x-5}\), collecting coefficients 4 and 2.

**3.R2** \(\boxed{3x-6}\), multiplying both terms by 3.

**3.R3** \(7/2-3/2=4/2=\boxed2\).

**3.G1** Subtract \(3x\): \(4x+4=20\). Subtract 4: \(4x=16\). Divide by 4: \(\boxed{x=4}\).

**3.G2** Subtract 1: \((x-2)/3=4\). Multiply by 3: \(x-2=12\). Add 2: \(\boxed{x=14}\). Check: \(12/3+1=5\).

**3.01** Subtract 9: \(\boxed{x=5}\).

**3.02** Add 7 to obtain \(4x=28\); divide by 4: \(\boxed{x=7}\).

**3.03** Subtract 5: \(-2x=12\). Divide by \(-2\): \(\boxed{x=-6}\). Check: \(5-2(-6)=17\).

**3.04** Subtract \(4x\) and then 3: \(3x=15\), so \(\boxed{x=5}\).

**3.05** \(3x-6=2x+5\), giving \(\boxed{x=11}\). Check: \(3(9)=22+5=27\).

**3.06** Multiply by 4: \(x+2=12\), so \(\boxed{x=10}\).

**3.07** Equal quantities remain equal after subtracting the same quantity. Adding it back reverses the operation, so no allowed solution is added or removed.

**3.08** Every side becomes zero, regardless of its earlier value. A condition selecting one number can become \(0=0\), which selects none in particular.

**3.09** With valid, reversible steps on the original domain, \(0=0\) means **every allowed value** is a solution. \(0=5\) means **no solution**.

**3.10** Multiplication affects the 3 too: \(x+6=14\). Therefore \(\boxed{x=8}\). Check: \(8/2+3=7\).

**3.11** Subtracting \(4x\) gives \(1=6\), which is false. **No solution.** Substituting zero does not rescue it.

**3.12** Let price be \(p\) naira. \(4p+300=3100\), so \(4p=2800\) and \(\boxed{p=700}\): **₦700 per item**.

**3.13** \(2x+2(x+5)=34\), so \(4x+10=34\), \(x=6\). Width **6 cm**, length **11 cm**. Their perimeter is 34 cm.

**3.14** Let the number be \(n\). \(3n-8=19\), so \(3n=27\) and \(\boxed{n=9}\).

**3.15** Expanding gives \(2x+8=2x+8\). **Every real \(x\)** satisfies it.

**3.16** Expanding gives \(3x+3=3x+4\), hence \(3=4\). **No solution.**

**3.17** Multiply by 5: \(2x-1=15\). Thus \(2x=16\) and \(\boxed{x=8}\).

**3.18** Subtract 1.2: \(0.4x=2.4\). Divide by 0.4: \(\boxed{x=6}\).

**3.19** Multiply by 12: \(8x-3=5\). Then \(8x=8\), so \(\boxed{x=1}\).

**3.20** Inner bracket: \(3-(x-1)=4-x\). Thus \(4-2(4-x)=2x-4=3x-7\), giving \(\boxed{x=3}\). Original left: \(4-2[3-2]=2\). Original right: \(9-7=2\).


---

## Chapter 4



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


---

## Chapter 5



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


---

## Chapter 6



**6.R1** \(2^4=\boxed{16}\), \(2^3=\boxed8\).

**6.R2** \(\boxed7\), the nonnegative number whose square is 49.

**6.R3** \((-3)^2=\boxed9\); \(-3^2=-(3^2)=\boxed{-9}\).

**6.G1** The denominator requires \(a\ne0\). The numerator is \(4a^6\), so the quotient is \(\boxed{4a^4}\), retaining \(\boxed{a\ne0}\).

**6.G2** \(\sqrt{75}=5\sqrt3\) and \(\sqrt{12}=2\sqrt3\). Difference: \(\boxed{3\sqrt3}\).

**6.01** Add indices: \(\boxed{x^7}\).

**6.02** Cube both factors: \(2^3a^6=\boxed{8a^6}\).

**6.03** \(\boxed{4y^3}\), with \(\boxed{y\ne0}\) from the original denominator.

**6.04** \(\boxed{1/x^3}\), requiring \(\boxed{x\ne0}\).

**6.05** \(\sqrt{48}=\sqrt{16\times3}=\boxed{4\sqrt3}\).

**6.06** (a) \(3\sqrt2+2\sqrt2=\boxed{5\sqrt2}\). (b) Multiply by \(\sqrt5/\sqrt5\): \(\boxed{2\sqrt5/5}\).

**6.07** A product concatenates the repeated factors, giving \(m+n\) factors. A power of a power repeats a group of \(m\) factors \(n\) times, giving \(mn\).

**6.08** The original expression is undefined at zero. Simplification gives an equivalent expression on the original domain; it does not create a value for the original at an excluded input.

**6.09** The square-root symbol must return a nonnegative value. At \(x=-3\), it gives 3 rather than \(-3\). The general result is \(\lvert x\rvert\).

**6.10** \((3x)^2=(3x)(3x)=\boxed{9x^2}\). The coefficient is squared too.

**6.11** \(\sqrt9+\sqrt{16}=3+4=\boxed7\). Roots do not generally distribute across addition.

**6.12** Side \(=\sqrt{50}=\boxed{5\sqrt2\text{ cm}}\). Squaring recovers \(50\text{ cm}^2\).

**6.13** \((3l)^2=9l^2\), so the factor is \(\boxed9\).

**6.14** Count \(=\boxed{5\cdot2^n}\). At \(n=4\), it is \(5\times16=\boxed{80}\).

**6.15** \(25^{3/2}=(\sqrt{25})^3=5^3=\boxed{125}\).

**6.16** The fifth root of 32 is 2. Squaring gives \(\boxed4\).

**6.17** \(2(3\sqrt3)-2\sqrt3=\boxed{4\sqrt3}\).

**6.18** \(\boxed{4\lvert x\rvert}\). If \(x\ge0\) were additionally given, this would be \(4x\).

**6.19** Original denominator \(ab\ne0\), so **\(a\ne0\) and \(b\ne0\)**. The numerator is \(a^6b^4\); divide to obtain \(\boxed{a^5b^3}\), retaining both restrictions.

**6.20** Not an identity: at \(x=y=1\), the sides are 4 and 2. Distribution gives

\[
(x+y)(x+y)=x^2+xy+yx+y^2=x^2+2xy+y^2.
\]

The left side of the proposed equality minus its right side is therefore \(\boxed{2xy}\). It vanishes for some pairs, but not for all.


---

## Chapter 7



**7.R1** \(\boxed{3x+12}\).

**7.R2** Add indices: \(\boxed{x^5}\).

**7.R3** **3 and 4**, because \(3\times4=12\) and \(3+4=7\).

**7.G1** \(x^2+2x-5x-10=\boxed{x^2-3x-10}\). At zero, both forms give \(-10\).

**7.G2** Need product 12 and sum \(-7\): \(-3,-4\). Hence \(\boxed{(x-3)(x-4)}\), which expands to \(x^2-7x+12\).

**7.01** \(x^2+3x+4x+12=\boxed{x^2+7x+12}\).

**7.02** \(2x^2+10x-3x-15=\boxed{2x^2+7x-15}\).

**7.03** GCF 4: \(\boxed{4(2x+3)}\).

**7.04** Common factor \(5x^2\): \(\boxed{5x^2(3x-2)}\).

**7.05** Difference of squares: \(\boxed{(x-7)(x+7)}\).

**7.06** Product 12 and sum 7 give 3 and 4: \(\boxed{(x+3)(x+4)}\).

**7.07** \(1/x=x^{-1}\) uses a negative variable exponent and is undefined at zero. It does not meet the polynomial definition.

**7.08** It is distribution in reverse, not division of the entire expression by \(x\). At zero, both sides evaluate to zero.

**7.09** The middle coefficient depends on the cross-products too. For example, \((x+1)(x+6)\) and \((x+2)(x+3)\) both have constant 6 but different middle coefficients.

**7.10** \((x+5)(x+5)=x^2+5x+5x+25=\boxed{x^2+10x+25}\).

**7.11** The proposed product is \(x^2-16\), not \(x^2+16\). The stated sum does not have a factorisation into nonconstant real linear factors.

**7.12** \((x+2)(x+5)=\boxed{x^2+7x+10}\) square metres.

**7.13** \((x+3)^2-x^2=x^2+6x+9-x^2=\boxed{6x+9}\) square metres.

**7.14** \(\boxed{3(2n+3)}\) naira. Both terms are multiples of 3.

**7.15** Product \(-15\), sum \(-2\): \(-5,3\). Thus \(\boxed{(x-5)(x+3)}\).

**7.16** Split \(7x\) into \(6x+x\): \(2x(x+3)+(x+3)=\boxed{(2x+1)(x+3)}\).

**7.17** \(3(x^2-9)=\boxed{3(x-3)(x+3)}\).

**7.18** \(\boxed{x^3+4x+5}\), with degree **3**.

**7.19** \(a(x+y)+b(x+y)=\boxed{(a+b)(x+y)}\).

**7.20** \((n+1)^2-n^2=n^2+2n+1-n^2=\boxed{2n+1}\). For integer \(n\), this is one more than an even integer, so it is odd.


---

## Chapter 8



**8.R1** Divide numerator and denominator by 6: \(\boxed{2/3}\).

**8.R2** \(\boxed{(x-3)(x+3)}\).

**8.R3** \(3x=9\), so \(\boxed{x=3}\).

**8.G1** Factor numerator: \((x-2)(x+2)/(x+2)=\boxed{x-2}\), with \(\boxed{x\ne-2}\).

**8.G2** Exclude \(x=1,-1\). Common denominator \((x-1)(x+1)\); numerator \(2(x+1)+(x-1)=3x+1\). Answer:

\[
\boxed{\frac{3x+1}{(x-1)(x+1)}},\qquad x\ne1,-1.
\]

**8.01** \(\boxed{2/3}\), with \(\boxed{x\ne0}\).

**8.02** \((x-4)(x+4)/(x-4)=\boxed{x+4}\), with \(\boxed{x\ne4}\).

**8.03** \((x+2)(x+3)/(x+2)=\boxed{x+3}\), with \(\boxed{x\ne-2}\).

**8.04** \(3x^2/(6x)=\boxed{x/2}\), with \(\boxed{x\ne0}\).

**8.05** \(\boxed{3/x}\), with \(\boxed{x\ne0}\).

**8.06** Numerator \((x+2)+x=2x+2\), giving \(\boxed{(2x+2)/[x(x+2)]}\), with \(\boxed{x\ne0,-2}\).

**8.07** Zero divided by a nonzero number is zero. A zero denominator would require division by zero, which does not define a number in this arithmetic.

**8.08** The original denominator is zero at \(x=0\). The constant 1 matches the fraction on its original domain, but cannot assign a value to that undefined input.

**8.09** The divisor must itself be **nonzero**, in addition to all original denominators being nonzero.

**8.10** There is no common factor \(x\) in the whole numerator. Correct splitting gives \(\boxed{1+5/x}\), for \(x\ne0\), not 6. At \(x=5\), the original is 2.

**8.11** **Yes, \(x=1\) is valid.** The exclusion is \(x=2\). Substituting 1 gives \(-1=-1\). Multiplying by \(x-2\) correctly gives \(1=x\), and this candidate is allowed.

**8.12** \(x(x+3)/x=\boxed{x+3\text{ metres}}\). The physical condition \(x>0\) permits cancellation.

**8.13** \(120/15=\boxed{8\text{ hours}}\). A physically suitable rate satisfies \(\boxed{r>0}\).

**8.14** \(6000/n=750\), with positive integer \(n\). Multiply by \(n\): \(6000=750n\), giving \(\boxed{n=8}\).

**8.15** \(x\ne-1\). \(3=2(x+1)\), giving \(\boxed{x=1/2}\). Check: \(3/(3/2)=2\).

**8.16** Exclude 3. Multiplication gives \(2=x\), so \(\boxed{x=2}\), allowed. Both original sides are \(-2\).

**8.17** Exclude 2. Multiplication gives \(4=2\), impossible. **No solution.**

**8.18** Original denominators exclude \(-1,2\); the divisor is zero at 0. Invert and cancel:

\[
\frac{x}{x+1}\cdot\frac{x-2}{x}=\boxed{\frac{x-2}{x+1}},\qquad x\ne-1,2,0.
\]

**8.19** Exclude \(1,-1\). The numerator is \(3(x+1)-2(x-1)=x+5\), giving \(\boxed{(x+5)/[(x-1)(x+1)]}\).

**8.20** Numerator \((x-2)(x+2)\); denominator \((x+3)(x-2)\). Thus

\[
\boxed{\frac{x+2}{x+3}},\qquad x\ne-3,2.
\]

The cancelled factor \(x-2\) hid the original exclusion \(x=2\), which must remain.


---

## Chapter 9



**9.R1** \(3x=12\), so \(\boxed{x=4}\).

**9.R2** \(\boxed{10-2y}\).

**9.R3** \(2(3)+(-1)=\boxed5\).

**9.G1** Substitute: \(x+2x+1=10\), so \(x=3,\ y=7\). Check: \(7=2(3)+1\) and \(3+7=10\).

**9.G2** Add: \(4x=16\), so \(x=4\). Then \(4-2y=0\), giving \(y=2\). Check: \(12+4=16\).

**9.01** Add to get \(2x=12\), so \(\boxed{x=6,\ y=3}\).

**9.02** \(x+3x-2=10\), so \(\boxed{x=3,\ y=7}\).

**9.03** Add: \(3x=9\), hence \(\boxed{x=3,\ y=2}\).

**9.04** Subtract the second equation from the first: \(2x=4\), so \(x=2\). Then \(2+2y=8\), giving \(\boxed{y=3}\).

**9.05** Double the first and triple the second: \(4x+6y=14,\ 9x-6y=12\). Add: \(13x=26\), so \(\boxed{x=2,\ y=1}\).

**9.06** Add: \(2x=5\), so \(\boxed{x=5/2,\ y=-3/2}\). Negative and fractional values are allowed because no narrower domain was stated.

**9.07** A pair may satisfy one condition and fail another. “Simultaneous” requires both, and checking both also catches substitution or elimination errors.

**9.08** One combined linear equation usually describes a whole line of pairs. Retaining another independent condition selects its intersection with another line.

**9.09** **No common solution**, provided the transformations were valid and the domain was preserved.

**9.10** Double the right side too: \(\boxed{4x+6y=14}\).

**9.11** From \(x-y=1\), \(4-y=1\), so \(y=3\). The pair is \(\boxed{(4,3)}\); checks are \(8+3=11\) and \(4-3=1\).

**9.12** Let cheap and dear counts be \(x,y\). \(x+y=10\), \(500x+800y=6800\). Subtract \(500(x+y)=5000\): \(300y=1800\), giving **4 cheap and 6 dear tickets**.

**9.13** \(x+y=25,\ x-y=7\). Adding gives \(x=16\), then \(y=9\). **16 and 9**.

**9.14** \(l+w=15,\ l-w=3\). Add: \(l=9\), then \(w=6\). Dimensions: **9 cm by 6 cm**.

**9.15** Double the first: \(2x+2y=6\), inconsistent with 8. **No solution.**

**9.16** The second repeats the first. **All pairs with \(x=y+2\), for any real \(y\)**.

**9.17** From \(x=y+1\), \((y+1)/2+y=5\). Multiply by 2: \(3y+1=10\), so \(\boxed{y=3,\ x=4}\).

**9.18** Multiply the first by 10: \(2x+y=11\). Add \(x-y=1\): \(3x=12\), so \(\boxed{x=4,\ y=3}\).

**9.19** The equations are dependent. Nonnegative integer pairs are \(\boxed{(0,3),(1,2),(2,1),(3,0)}\).

**9.20** Divide the first by nonzero 2 to get \(x+y=7\). Add to \(3x-y=9\): \(4x=16\), so \(\boxed{x=4,\ y=3}\). Both original equations check.


---

## Chapter 10



**10.R1** Product 6, sum \(-5\): \(\boxed{(x-2)(x-3)}\).

**10.R2** \(\sqrt{20}=\sqrt{4\times5}=\boxed{2\sqrt5}\).

**10.R3** \(\boxed{x^2+6x+9}\).

**10.G1** \((x+4)(x-3)=0\), so \(\boxed{x=-4\text{ or }3}\). Checks: \(16-4-12=0\) and \(9+3-12=0\).

**10.G2** \(x^2-4x-1=(x-2)^2-5\). Thus \((x-2)^2=5\), giving \(\boxed{x=2\pm\sqrt5}\).

**10.01** \((x-3)(x-4)=0\), giving \(\boxed{x=3\text{ or }4}\).

**10.02** \((x-3)(x+3)=0\), so \(\boxed{x=\pm3}\).

**10.03** \(x(x+5)=0\), so \(\boxed{x=0\text{ or }-5}\).

**10.04** \(x-1=\pm\sqrt5\), hence \(\boxed{x=1\pm\sqrt5}\).

**10.05** \((x+2)^2-5=0\), hence \(\boxed{x=-2\pm\sqrt5}\).

**10.06** \((2x-3)(x+1)=0\), giving \(\boxed{x=3/2\text{ or }-1}\).

**10.07** Zero solves the original but division by zero is not allowed. Factoring \(x(x-4)=0\) retains both roots, 0 and 4.

**10.08** \(\sqrt{16}\) is the single nonnegative value **4**. The equation asks for every input whose square is 16, so its roots are **4 and \(-4\)**.

**10.09** **No real roots.** It does not claim that no solutions exist in every possible extended number system.

**10.10** The zero-product rule requires zero on the right. Expand and subtract 6:

\[
x^2+x-6=6,\quad x^2+x-12=0=(x+4)(x-3).
\]

Therefore \(\boxed{x=-4\text{ or }3}\). Substituting gives product 6 in each case.

**10.11** \(a=1,\ b=2,\ c=-5\). Then

\[
x=\frac{-2\pm\sqrt{4+20}}2=\boxed{-1\pm\sqrt6}.
\]

**10.12** \(x(x+2)=24\) gives \((x+6)(x-4)=0\). Reject \(-6\) for a width; dimensions are **4 m by 6 m**.

**10.13** Let the smaller positive integer be \(n\). \(n(n+1)=56\), giving \((n+8)(n-7)=0\). The positive choice is \(n=7\), so **7 and 8**.

**10.14** \((x+2)^2-x^2=28\) gives \(4x+4=28\), so \(\boxed{x=6\text{ m}}\). Although squares appear, their cancellation leaves a linear equation.

**10.15** \(D=2^2-4(3)(1)=-8<0\): **no real roots**.

**10.16** \((x-3)^2=0\): \(\boxed{x=3}\), one repeated real root.

**10.17** Divide by 3: \(x^2=4\), so \(\boxed{x=\pm2}\).

**10.18** \(x^2-2x-8=(x-4)(x+2)=0\), so \(\boxed{x=4\text{ or }-2}\).

**10.19** Formula with \(a=1,\ b=1,\ c=-1\):

\[
\boxed{x=\frac{-1\pm\sqrt5}{2}}.
\]

**10.20** Move all terms together and factor:

\[
(x+1)[(x+1)-3]=(x+1)(x-2)=0.
\]

Thus \(\boxed{x=-1\text{ or }2}\). Dividing by \(x+1\) would discard the valid root \(-1\).


---

## Chapter 11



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


---

## Chapter 12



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
