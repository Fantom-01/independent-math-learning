# 2. Integers: Divisibility, the GCD, Primes, and Modular Arithmetic

**Starting point:** Chapter 1; division with remainder from Volumes 1–2.

**Destination:** Use divisibility, the Euclidean algorithm, Bézout's identity, and modular inverses fluently — the arithmetic engine behind groups, RSA, and finite fields.

## Readiness check

- **2.R1:** Divide \(100\) by \(7\) with remainder.
- **2.R2:** List the positive divisors of \(12\).
- **2.R3:** Solve \(2x\equiv4\pmod6\) for \(x\in\{0,1,2,3,4,5\}\); how many solutions are there?

## 2.1 Divisibility and division with remainder

For integers \(a,b\) with \(b\ne0\), write \(a=bq+r\) with \(0\le r<|b|\): the **division algorithm**. The remainder \(r\) is unique. We say \(b\mid a\) ("\(b\) divides \(a\)") when \(r=0\), i.e. \(a=bq\) for some integer \(q\). Note \(b\mid a\) with \(a\ne0\) forces \(|b|\le|a|\), and every integer divides \(0\).

### Worked example: remainder of a negative number

Divide \(-17\) by \(5\): \(-17=(-4)\cdot5+3\), and \(0\le3<5\), so the remainder is \(\boxed{3}\), not \(-2\). The quotient is \(-4\). Keeping remainders in \(\{0,\ldots,|b|-1\}\) is what makes congruence classes well-defined.

## 2.2 The greatest common divisor and Euclid's algorithm

The **greatest common divisor** \(\gcd(a,b)\) is the largest positive integer dividing both \(a\) and \(b\) (with \(\gcd(a,0)=|a|\)). Euclid's algorithm repeatedly replaces \((a,b)\) by \((b,a\bmod b)\) until a remainder \(0\) appears; the last non-zero remainder is the gcd. It works because any common divisor of \(a\) and \(b\) also divides \(a-bq\).

### Worked example: \(\gcd(252,105)\)

\[
252=2\cdot105+42,\quad 105=2\cdot42+21,\quad 42=2\cdot21+0.
\]

Hence \(\gcd(252,105)=\boxed{21}\). Check: \(252=21\cdot12\) and \(105=21\cdot5\), and \(\gcd(12,5)=1\).

## 2.3 Bézout's identity and linear combinations

**Bézout's identity:** there exist integers \(u,v\) with

\[
ua+vb=\gcd(a,b).
\]

Read the Euclidean algorithm backwards to find \(u,v\) when needed. A direct consequence: \(a\) and \(b\) are **coprime** (\(\gcd=1\)) exactly when \(1\) is an integer linear combination of them.

### Worked example: inverting \(7\) mod \(11\)

We want \(7x\equiv1\pmod{11}\), i.e. integers \(x,y\) with \(7x+11y=1\). Back-substituting: \(11=1\cdot7+4\), \(7=1\cdot4+3\), \(4=1\cdot3+1\), so \(1=4-3=4-(7-4)=2\cdot4-7=2(11-7)-7=2\cdot11-3\cdot7\). Thus \(-3\cdot7\equiv1\pmod{11}\), and \(7^{-1}\equiv\boxed{8}\pmod{11}\) (indeed \(7\cdot8=56=5\cdot11+1\)). Since \(11\) is prime, every non-zero residue has an inverse mod \(11\).

## 2.4 Primes and unique factorisation

A **prime** is an integer \(p>1\) whose only positive divisors are \(1\) and \(p\). Euclid proved infinitely many primes exist. The **fundamental theorem of arithmetic** states that every integer \(>1\) factors into primes uniquely, up to order. Unique factorisation is what makes "the" gcd and "the" prime factorisation well-defined, and Chapter 11 will prove the polynomial analogue over \(\mathbb Q\).

A useful test: if \(p\) is prime and \(p\mid ab\), then \(p\mid a\) or \(p\mid b\) (**Euclid's lemma**). It follows from Bézout: if \(p\nmid a\), then \(\gcd(p,a)=1\), so \(up+va=1\) for some integers \(u,v\); multiplying by \(b\) gives \(b=upb+vab\), and \(p\) divides both terms on the right (the second because \(p\mid ab\)), so \(p\mid b\). Exercise 2.15 asks for the full proof.

## 2.5 Modular arithmetic and \(\mathbb Z_n\)

For \(n\ge1\), \(\mathbb Z_n=\{0,1,\ldots,n-1\}\) with addition and multiplication mod \(n\) is a **ring** (Chapter 9 verifies the axioms): closed, associative, commutative, with \(0\) and \(1\). Congruence is an equivalence relation (Chapter 1), so \(a+b\) and \(ab\) in \(\mathbb Z_n\) never depend on chosen representatives.

:::figure modular-clock
The residues mod \(12\) arranged as a clock. Addition is rotation; multiplication is rotation after scaling.
:::

## 2.6 Units mod \(n\) and Euler's theorem

The **units** of \(\mathbb Z_n\) are the residues coprime to \(n\): \(a\) has an inverse mod \(n\) exactly when \(\gcd(a,n)=1\). Their number is Euler's totient \(\varphi(n)\). **Euler's theorem:** if \(\gcd(a,n)=1\) then \(a^{\varphi(n)}\equiv1\pmod n\). When \(n=p\) is prime, \(\varphi(p)=p-1\), giving **Fermat's little theorem**: \(a^{p-1}\equiv1\pmod p\) for \(p\nmid a\), and \(a^p\equiv a\pmod p\) for all \(a\).

### Worked example: a large power mod \(11\)

Compute \(7^{2026}\bmod 11\). By Fermat, \(7^{10}\equiv1\). Since \(2026=202\cdot10+6\), \(7^{2026}\equiv7^6=117649\). Now \(117649\bmod11\): \(7^2=49\equiv5\), \(7^3\equiv35\equiv2\), \(7^6\equiv2^2=4\). So \(\boxed{4}\). Reducing the exponent first is the whole trick — and the seed of RSA (Chapter 14).

## 2.7 Solving linear congruences

\(ax\equiv b\pmod n\) has a solution exactly when \(\gcd(a,n)\mid b\); then there are exactly \(\gcd(a,n)\) solutions mod \(n\). The case \(b=0\) shows zero divisors (Chapter 9): \(2x\equiv0\pmod6\) has solutions \(x\equiv0,3\), so \(2\) is not cancellable mod \(6\).

## 2.8 Common mistakes

- Giving remainder \(-2\) for \(-17\bmod5\) (remainders are taken in \(\{0,\ldots,4\}\)).
- Claiming every non-zero residue mod \(n\) is invertible; only units are.
- Cancelling \(2\) mod \(6\): \(2\cdot1\equiv2\cdot4\) but \(1\not\equiv4\).
- Forgetting that a prime divisor of a product divides one factor — that is Euclid's lemma, and it needs primality.

## Guided practice

- **2.G1:** Find \(\gcd(1071,462)\) by Euclid's algorithm, with all steps.
- **2.G2:** Find \(5^{-1}\bmod 36\) using Bézout, and verify by multiplication.

## Chapter summary

Divisibility, the Euclidean algorithm, and Bézout's identity turn the integers into a computational playground with exact answers. Units mod \(n\) are the coprime residues; Euler's theorem reduces large powers. \(\mathbb Z_n\) is the first ring of the book and \(\mathbb Z_n^{\times}\) the first non-trivial group — both return in Chapter 3.

## Independent exercises

### A. Fluency

- **2.01:** Divide \(-17\) by \(5\) with remainder in \(\{0,\ldots,4\}\).
- **2.02:** Compute \(\gcd(252,105)\).
- **2.03:** Find integers \(u,v\) with \(7u+11v=1\).
- **2.04:** Compute \(7^{2026}\bmod 11\).
- **2.05:** List the units of \(\mathbb Z_{12}\) and verify there are \(\varphi(12)=4\) of them.
- **2.06:** Solve \(2x\equiv4\pmod6\) in \(\mathbb Z_6\); count the solutions.

### B. Understanding

- **2.07:** Why does Euclid's algorithm terminate?
- **2.08:** Explain why \(a^{\varphi(n)}\equiv1\pmod n\) needs \(\gcd(a,n)=1\), with a counterexample when it fails.
- **2.09:** A learner finds \(3^{-1}\bmod{12}\) by solving \(3x\equiv1\pmod{12}\). Show no solution exists and explain via Bézout.

### C. Error analysis

- **2.10:** A learner cancels \(2\) from \(2\cdot1\equiv2\cdot4\pmod6\) to get \(1\equiv4\). Identify the false step.
- **2.11:** A learner gives the remainder of \(-17\) divided by \(5\) as \(-2\). Correct it and state the convention violated.

### D. Applications

- **2.12:** A clock shows \(9\); what time is it \(100\) hours later? Compute mod \(12\).
- **2.13:** Check digit idea: a code requires \(x\equiv3\pmod{11}\) and \(x\equiv2\pmod5\). Find the smallest positive \(x\) (hint: list \(x=3,14,25,\ldots\) and check each mod \(5\)).
- **2.14:** Using Fermat, prove \(a^{11}\equiv a\pmod{11}\) for every integer \(a\) when \(a\equiv0\) is handled separately.

### E. Transfer and review

- **2.15:** Prove Euclid's lemma: if \(p\) prime, \(p\mid ab\), \(p\nmid a\), then \(p\mid b\).
- **2.16:** Show there are exactly \(\gcd(a,n)\) solutions to \(ax\equiv0\pmod n\).
- **2.17:** Factor \(360\) into primes and compute \(\varphi(360)\) from \(360=2^3\cdot3^2\cdot5\).
- **2.18:** Prove \(100\) has remainder \(1\) mod \(9\) using \(10\equiv1\pmod9\); state the general digit-sum rule it implies.
- **2.19:** Find \(\gcd(1071,462)\) and integers \(u,v\) with \(1071u+462v=\gcd\).

### F. Optional challenge

- **2.20:** Wilson's theorem (no proof required, verify for \(p=5,7\)): \((p-1)!\equiv-1\pmod p\). Check \(p=7\) by computing \(6!\bmod7\) stepwise.

<!-- SOLUTIONS -->

**2.R1** \(100=14\cdot7+2\), so \(\boxed{q=14,r=2}\).

**2.R2** \(\boxed{1,2,3,4,6,12}\).

**2.R3** \(2x\equiv4\): \(x=2\) (\(4\)) and \(x=5\) (\(10\equiv4\)). So \(\boxed{x\equiv2,5}\), two solutions \(=\gcd(2,6)\).

**2.G1** \(1071=2\cdot462+147\); \(462=3\cdot147+21\); \(147=7\cdot21+0\). So \(\gcd=\boxed{21}\).

**2.G2** \(36=7\cdot5+1\), so \(1=36-7\cdot5\), giving \(5^{-1}\equiv\boxed{-7\equiv29}\pmod{36}\). Verify: \(5\cdot29=145=4\cdot36+1\).

**2.01** \(-17=(-4)\cdot5+3\), remainder \(\boxed{3}\).

**2.02** As in the worked example, \(\boxed{21}\).

**2.03** From Section 2.3: \(-3\cdot7+2\cdot11=1\), so \(\boxed{u=-3,v=2}\).

**2.04** \(7^{2026}\equiv7^6\equiv\boxed{4}\pmod{11}\) as computed in the worked example.

**2.05** Units coprime to \(12\): \(\boxed{\{1,5,7,11\}}\), four of them.

**2.06** \(2x\equiv4\pmod6\) for \(x=2\) (\(4\)) and \(x=5\) (\(10\equiv4\)): \(\boxed{x\equiv2,5}\).

**2.07** Remainders form a strictly decreasing sequence of non-negative integers, so it must reach \(0\).

**2.08** Take \(n=6\), \(a=2\): \(\varphi(6)=2\) but \(2^2=4\not\equiv1\pmod6\). Without coprimality, powers need not cycle back to \(1\) — \(2\) never becomes \(1\) mod \(6\).

**2.09** \(3x\equiv1\pmod{12}\) means \(3x-12y=1\), impossible since \(3\) divides the left side (equivalently \(\gcd(3,12)=3\nmid1\)). By Bézout, combinations of \(3\) and \(12\) are exactly the multiples of \(3\).

**2.10** Cancellation of \(2\) mod \(6\) is unjustified because \(\gcd(2,6)=2\ne1\): \(2\) is not a unit mod \(6\). Indeed \(2\cdot1\equiv2\cdot4\pmod6\) (both sides \(\equiv2\)) yet \(1\not\equiv4\pmod6\), so cancelling \(2\) would give a false conclusion.

**2.11** Correct remainder is \(\boxed{3}\) with quotient \(-4\). The learner allowed a negative remainder, violating the convention \(0\le r<|b|\) that makes remainders unique.

**2.12** \(9+100=109=9\cdot12+1\), so \(\boxed{1}\) o'clock.

**2.13** Numbers \(\equiv3\pmod{11}\): \(3,14,25,36,47,\ldots\), with remainders mod \(5\) equal to \(3,4,0,1,2\) respectively. The first with remainder \(2\) mod \(5\) is \(47\) (and \(47\bmod 11=3\)). Smallest positive \(\boxed{47}\).

**2.14** If \(11\mid a\), both sides \(0\). Else Fermat gives \(a^{10}\equiv1\), multiply by \(a\): \(a^{11}\equiv a\).

**2.15** Since \(p\nmid a\) and \(p\) prime, \(\gcd(p,a)=1\). Bézout: \(up+va=1\). Multiply by \(b\): \(b=upb+vab\). Both terms on the right are divisible by \(p\) (second because \(p\mid ab\)), so \(p\mid b\).

**2.16** Write \(d=\gcd(a,n)\), \(a=da'\), \(n=dn'\) with \(\gcd(a',n')=1\). Then \(ax\equiv0\pmod n\iff n'\mid x\), i.e. \(x\equiv0,n',2n',\ldots,(d-1)n'\): exactly \(\boxed{d}\) solutions.

**2.17** \(360=2^3\cdot3^2\cdot5\). \(\varphi(360)=360(1-\tfrac12)(1-\tfrac13)(1-\tfrac15)=360\cdot\tfrac12\cdot\tfrac23\cdot\tfrac45=\boxed{96}\).

**2.18** \(10\equiv1\pmod9\) gives \(10^k\equiv1\), so \(100\equiv1\): a number is congruent to its digit sum mod \(9\).

**2.19** \(\gcd=21\) (G1). Back-substitute: \(21=462-3\cdot147=462-3(1071-2\cdot462)=7\cdot462-3\cdot1071\). So \(\boxed{u=-3,v=7}\).

**2.20** \(6!=720\); \(720=102\cdot7+6\), so \(6!\equiv\boxed{-1}\pmod7\), as Wilson predicts.
