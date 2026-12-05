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

<!-- SOLUTIONS -->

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
