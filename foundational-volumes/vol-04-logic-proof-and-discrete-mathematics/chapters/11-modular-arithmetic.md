# 11. Modular Arithmetic and Finite Encodings

**Starting point:** Remainders, gcd, Bézout, and equivalence relations.

**Destination:** Calculate with congruences, justify cancellation, solve modular equations, and understand the limits of simple encodings.

## Readiness check

- **11.R1:** Find the remainder of 29 on division by 7.
- **11.R2:** Find \(\gcd(5,26)\).
- **11.R3:** Find integers u,v with \(1=3u+7v\).

Review Chapter 10 if needed.

## 11.1 Congruent does not mean equal

For positive modulus m:

\[
a\equiv b\pmod m\quad\text{means}\quad m\mid(a-b).
\]

It is equivalent to a,b having the same remainder upon division by m. Thus \(17\equiv5\pmod{12}\), although 17 ≠ 5.

The standard residues are \(0,1,\ldots,m-1\). Negative values are represented by their nonnegative remainders: \(-1\equiv6\pmod7\).

Congruence is an equivalence relation, just like the remainder classes in Chapter 5. Arithmetic operates on these classes rather than on one specially chosen representative.

:::figure modular-clock
On a seven-position clock, adding 3 to residue 5 reaches residue 1. Passing the last residue wraps to zero.
:::

## 11.2 Reduce after operations

If \(a\equiv b\pmod m\) and \(c\equiv d\pmod m\), then:

\[
a+c\equiv b+d,\qquad ac\equiv bd\pmod m.
\]

For multiplication, \(ac-bd=a(c-d)+d(a-b)\), divisible by m. This proves the rule.

Subtraction and nonnegative integer powers also preserve congruence.

### Worked example: reduce a product

\[
38\cdot47\equiv3\cdot5=15\equiv1\pmod7.
\]

Reducing early keeps the intermediate numbers small without changing the final residue.

### Guided practice

- **11.G1:** Find the residues modulo 9 of \(47+68\) and \(47\cdot68\), reducing before calculating.

## 11.3 Fast powers by repeated squaring

To compute \(3^{13}\pmod7\), note \(13=8+4+1\). Square repeatedly:

\[
3^2\equiv2,\quad3^4\equiv4,\quad3^8\equiv2\pmod7.
\]

Then \(3^{13}\equiv2\cdot4\cdot3=24\equiv3\pmod7\).

The method uses a number of squarings proportional to the number of binary exponent digits, rather than multiplying thirteen copies individually. Chapter 15 makes such efficiency comparisons precise.

The exponent here is nonnegative. Negative powers require an inverse and cannot be assumed to exist for every residue.

## 11.4 Inverses exist exactly for coprime residues

A **multiplicative inverse** of a modulo m is a residue u satisfying:

\[
au\equiv1\pmod m.
\]

Such an inverse exists exactly when \(\gcd(a,m)=1\), for m > 1.

If gcd = 1, Bézout supplies ua + vm = 1, hence au ≡ 1. Conversely, if au − 1 = km, every common divisor of a,m divides 1, so the gcd is 1.

### Worked example: inverse of 5 modulo 26

\[
26=5(5)+1,\qquad1=26-5(5).
\]

Thus −5, or standard residue 21, is an inverse: \(5(21)=105\equiv1\pmod{26}\).

To solve \(5x\equiv7\pmod{26}\), multiply by 21:

\[
x\equiv147\equiv17\pmod{26}.
\]

### Guided practice

- **11.G2:** Find an inverse of 3 modulo 7, then solve \(3x\equiv5\pmod7\).

## 11.5 Cancellation has a condition

From \(ax\equiv ay\pmod m\), cancelling a modulo the same m is valid if a is invertible, equivalently coprime to m.

Without that condition it can fail. Modulo 6:

\[
2(1)\equiv2(4)\pmod6,
\]

but \(1\not\equiv4\pmod6\).

To solve \(2x\equiv2\pmod6\), the integer statement is \(6\mid2(x-1)\), equivalent to \(3\mid(x-1)\). Thus x ≡ 1 modulo 3, giving residues **1 and 4 modulo 6**.

Do not confuse “one class modulo 3” with “one class modulo 6.”

## 11.6 A toy reversible encoding

Encode letters A,…,Z as residues 0,…,25. Define:

\[
c\equiv5p+3\pmod{26}.
\]

Multiplication by 5 is invertible, so decoding is:

\[
p\equiv21(c-3)\pmod{26}.
\]

For H, p = 7. Then c ≡ 38 ≡ 12, the letter M. Decode: \(21(12-3)=189\equiv7\).

:::figure affine-encoding
The forward and inverse calculations return the same message residue. This shows reversibility, not modern cryptographic security.
:::

This **affine cipher** is a teaching example and is easy to break. Reversibility is not security. Real cryptography needs carefully analysed schemes, threat models, and correct implementations—not merely an unfamiliar-looking arithmetic rule.

Modular arithmetic also supports clocks, cyclic arrays, checksums, and remainder-based grouping. A checksum may detect some errors without detecting all of them.

## 11.7 Two simultaneous remainder conditions

Solve \(x\equiv2\pmod3,\ x\equiv3\pmod5\).

Write x = 2 + 3k. Then \(2+3k\equiv3\pmod5\), so \(3k\equiv1\pmod5\). Inverse 2 gives k ≡ 2 modulo 5, hence:

\[
x\equiv8\pmod{15}.
\]

The **Chinese remainder principle** for coprime positive moduli guarantees one class modulo their product. Uniqueness follows because the difference of two solutions is divisible by both moduli, hence by their product when they are coprime.

For existence with moduli m,n > 1 and desired residues a,b, Bézout gives integers u,v with um + vn = 1. Set \(x=b(um)+a(vn)\). Modulo m, the first term vanishes and vn is congruent to 1, so x is congruent to a. Modulo n, the second term vanishes and um is congruent to 1, so x is congruent to b. If either modulus is 1, its condition is automatic.

For non-coprime moduli, compatibility matters: x even and x odd modulo 2 cannot both hold. Do not apply the coprime conclusion unconditionally.

## Chapter summary

Congruence records equal remainders, not ordinary equality. Reduce during arithmetic, use inverses only when gcd permits them, and preserve the modulus when interpreting solution classes. A reversible encoding is not automatically secure.

## Independent exercises

### A. Fluency

- **11.01:** Find the standard residue of −3 modulo 7.
- **11.02:** Find \(29+45\pmod8\).
- **11.03:** Find \(17\cdot23\pmod5\).
- **11.04:** Find \(2^5\pmod7\).
- **11.05:** Find the inverse of 2 modulo 9.
- **11.06:** Solve \(2x\equiv7\pmod9\).

### B. Understanding

- **11.07:** Why does \(17\equiv5\pmod{12}\) not claim ordinary equality?
- **11.08:** Explain why gcd 1 guarantees a modular inverse.
- **11.09:** Does an invertible encoding automatically provide security?

### C. Error analysis

- **11.10:** A learner cancels 2 from \(2x\equiv2\pmod6\) and gives only x ≡ 1 modulo 6. Complete the solution.
- **11.11:** A learner claims 4 has an inverse modulo 10. Explain the obstruction.

### D. Applications

- **11.12:** A cyclic array has length 8. Advancing 5 positions from index 6 gives which index?
- **11.13:** Using \(c\equiv5p+3\pmod{26}\), encode p = 4.
- **11.14:** Decode c = 12 using the inverse affine formula.

### E. Transfer and review

- **11.15:** Find \(3^{13}\pmod7\) by repeated squaring.
- **11.16:** Solve \(3x\equiv1\pmod{10}\).
- **11.17:** Solve x ≡ 1 modulo 2 and x ≡ 2 modulo 3, giving a class modulo 6.
- **11.18:** Are x ≡ 0 modulo 4 and x ≡ 1 modulo 2 compatible?
- **11.19:** Prove that congruence modulo m is transitive.

### F. Optional challenge

- **11.20:** For positive coprime m,n, prove that two simultaneous solutions to the same residue conditions modulo m and n differ by a multiple of mn. Use the coprime cancellation lemma from Chapter 10.

<!-- SOLUTIONS -->

**11.R1** \(29=4(7)+1\), so \(\boxed1\).

**11.R2** \(\boxed1\).

**11.R3** \(\boxed{u=-2,v=1}\): −6 + 7 = 1.

**11.G1** Modulo 9, 47 ≡ 2 and 68 ≡ 5. Sum ≡ \(\boxed7\); product ≡ 10 ≡ \(\boxed1\).

**11.G2** Inverse of 3 is 5, since 15 ≡ 1. Thus \(x\equiv25\equiv\boxed4\pmod7\).

**11.01** \(\boxed4\).

**11.02** \(74\equiv\boxed2\pmod8\).

**11.03** \(2\cdot3=6\equiv\boxed1\pmod5\).

**11.04** \(32\equiv\boxed4\pmod7\).

**11.05** \(\boxed5\), since 2·5 = 10 ≡ 1.

**11.06** Multiply by 5: x ≡ 35 ≡ \(\boxed8\pmod9\).

**11.07** It states their difference is divisible by 12. The integers themselves are different.

**11.08** Bézout writes 1 = ua + vm, so au leaves remainder 1 modulo m.

**11.09** **No.** An adversary may recover the rule or key easily; the affine cipher is an example.

**11.10** x ≡ 1 modulo 3, giving \(\boxed{x\equiv1\text{ or }4\pmod6}\).

**11.11** \(\gcd(4,10)=2\ne1\). Every 4u is even, so it cannot differ from 1 by an even multiple of 10.

**11.12** \((6+5)\bmod8=\boxed3\).

**11.13** \(5(4)+3=\boxed{23}\).

**11.14** \(21(12-3)=189\equiv\boxed7\pmod{26}\).

**11.15** \(3^2\equiv2,\ 3^4\equiv4,\ 3^8\equiv2\). Product for exponent 8 + 4 + 1 is 24 ≡ \(\boxed3\).

**11.16** Inverse of 3 is 7: \(\boxed{x\equiv7\pmod{10}}\).

**11.17** Among residues 0–5, only \(\boxed5\) is odd and congruent to 2 modulo 3. Thus x ≡ 5 modulo 6.

**11.18** **No.** A multiple of 4 is even and cannot be odd.

**11.19** If m divides a − b and b − c, it divides their sum a − c.

**11.20** Let the solution difference be d. Since m divides d, write d = mk. Also n divides mk. Coprimality and Chapter 10's lemma give n divides k, say k = nl. Thus d = mnl.
