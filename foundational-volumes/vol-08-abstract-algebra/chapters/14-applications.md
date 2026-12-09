# 14. Applications: RSA, Diffie–Hellman, Symmetry, and Complexity

**Starting point:** Chapters 2, 6, 8, 13.

**Destination:** Run textbook RSA on small numbers and prove why decryption works; sketch Diffie–Hellman; connect symmetry groups to crystallography; state coding and algebraic-complexity themes honestly.

## Readiness check

- **14.R1:** \(n=33=3\cdot11\): \(\varphi(n)=(3-1)(11-1)=20\). Pick \(e=3\): \(\gcd(3,20)=1\). Find \(d\) with \(3d\equiv1\pmod{20}\).
- **14.R2:** Encrypt \(m=4\) with \(e=3,n=33\): \(c=m^e\bmod n\).
- **14.R3:** Decrypt that \(c\) with your \(d\); verify \(c^d\bmod33=4\).

## 14.1 RSA: keys from Euler's theorem

Choose distinct primes \(p,q\); set \(n=pq\), \(\varphi(n)=(p-1)(q-1)\). Choose \(e\) coprime to \(\varphi(n)\); let \(d\) be its inverse mod \(\varphi(n)\): \(ed\equiv1\pmod{\varphi(n)}\). Public key \((n,e)\); private key \(d\) (and \(p,q\) destroyed).

**Encryption:** \(c\equiv m^e\pmod n\) for \(0\le m<n\). **Decryption:** \(m'\equiv c^d\pmod n\).

**Why it works (proved or derived).** \(m^{ed}=(m^{\varphi(n)})^k\cdot m\equiv m\pmod n\) when \(\gcd(m,n)=1\), by Euler (Chapter 2) since \(ed=1+k\varphi(n)\) for some \(k\). When \(\gcd(m,n)\ne1\), the Chinese remainder theorem (stated: \(\mathbb Z_{pq}\cong\mathbb Z_p\times\mathbb Z_q\)) reduces mod \(p\) and mod \(q\) separately; Fermat gives the result in each — details sketched, CRT labelled stated. Security *assumption*: factoring \(n\) (equivalently recovering \(\varphi(n)\)) is infeasible at chosen sizes — a stated computational belief, not a theorem. Textbook (raw) RSA is malleable and not semantically secure; real systems pad optimally (OAEP — named, not developed).

:::figure rsa-flow
Textbook RSA flow. Padding and modern schemes are essential in practice and outside this chapter's proof scope.
:::

### Worked example: \(n=33, e=3, d=7\)

\(ed=21\equiv1\pmod{20}\). \(m=4\): \(c=4^3=64\equiv31\pmod{33}\). Decrypt: \(31^7\bmod33\). Compute: \(31\equiv-2\); \((-2)^7=-128\); \(-128+132=4\). \(\boxed{4}\) recovered. Small numbers are a teaching model only — factoring \(33\) is trivial, which is exactly the security hypothesis failing at small sizes.

## 14.2 Diffie–Hellman (sketched)

Public prime \(p\), generator \(g\). Alice picks secret \(a\), sends \(g^a\bmod p\); Bob picks \(b\), sends \(g^b\). Shared secret \(g^{ab}\): Alice computes \((g^b)^a\), Bob \((g^a)^b\). Equality: associativity of powers. Security: extracting \(a\) from \(g^a\) is the discrete logarithm problem (Chapter 13). No proof of hardness is given; the scheme is sketched, labelled as resting on an unproved computational assumption. Authentication is missing in the basic sketch (man-in-the-middle) — a stated limitation, fixed by signatures in practice (named only).

### Worked example: tiny DH

\(p=23,g=5,a=6,b=15\). \(g^a=5^6\bmod23=8\) (Chapter 13 powers: \(5^6=8\)). \(g^b=5^{15}\bmod23\): \(5^2=2,5^4=4,5^8=16,5^{15}=5^8\cdot5^4\cdot5^2\cdot5=16\cdot4\cdot2\cdot5=640\bmod23=640-621=19\). Shared: \(19^6\bmod23\) vs \(8^{15}\bmod23\) — both equal \(5^{90}\); since \(5^{22}\equiv1\), \(5^{90}=5^{90-88}=5^2=2\). Shared secret \(\boxed{2}\). (Verification by exponents mod \(22\) uses Fermat — check in Exercise 14.09.)

## 14.3 Symmetry and crystallography

Crystal symmetry groups are subgroups of the Euclidean group \(E(2)\) (rotations, reflections, translations, glide reflections) in the plane. **Crystallographic restriction (stated):** a lattice in the plane admits rotational symmetries only of orders \(1,2,3,4,6\) — no \(72^\circ\)-type \(5\)-fold symmetry of a periodic tiling. (Proof omitted; idea: rotation must permute lattice points, forcing trace integrality, hence \(2\cos\theta\) an integer.) Full classification: \(17\) wallpaper groups (stated). This chapter uses the restriction as a labelled stated theorem with its mechanism sketched.

:::figure crystallography
A periodic tiling: symmetry group combines translations with the point group of the tile (here square symmetries).
:::

## 14.4 Coding theory beyond Hamming

Chapter 13's Hamming codes are the first linear codes. Reed–Solomon codes evaluate polynomials over \(\mathbb F_{256}\) (Chapter 13 field) — used in QR codes and CDs (descriptive). General theory (BCH, LDPC, polar codes) is beyond scope; the algebraic core taught here — finite fields, polynomial evaluation, distance — is the same core. State of the art named, not developed.

## 14.5 Algebraic complexity (theme with honest limits)

Cayley tables and multiplication algorithms: Strassen's algorithm (1969) multiplies \(n\times n\) matrices in \(O(n^{2.81})\) operations instead of naive \(O(n^3)\) — stated result; fast matrix multiplication is an active research area with exponents approaching \(2\) known (stated). Polynomial multiplication via FFT achieves \(O(n\log n)\) (stated application of roots of unity in \(\mathbb C\) / finite fields). These are recorded as *stated results with named methods*, not proved — the FFT proof belongs to a numerical-methods volume.

## 14.6 Common mistakes

- Presenting textbook RSA as production-ready secure encryption.
- Claiming factoring-hardness is proved (it is a stated belief/assumption).
- Forgetting \(m<n\) requirement in RSA worked examples.
- Asserting DH needs no authentication (sketch limitation).
- Citing \(5\)-fold lattice symmetry as possible (crystallographic restriction forbids, stated).

## Guided practice

- **14.G1:** RSA with \(p=5,q=11\): \(n=55\), \(\varphi=40\), \(e=3\). Find \(d\); encrypt \(m=9\); decrypt.
- **14.G2:** Verify the DH shared-secret equality in the worked example by direct modular computation of \(19^6\bmod23\) and \(8^{15}\bmod23\) stepwise (squaring method).

## Chapter summary

RSA correctness is Euler's theorem (plus CRT, stated); security is a factoring assumption. Diffie–Hellman correctness is power associativity; security is discrete-log hardness (assumed). Symmetry groups classify crystals (restriction stated). Coding and fast algorithms rest on the same fields and polynomials — existence of fast methods stated, proofs deferred.

## Independent exercises

### A. Fluency

- **14.01:** \(n=33,e=3\): find \(d\) mod \(\varphi(33)=20\).
- **14.02:** Encrypt \(m=4\) (\(c=31\) showed in text) — decrypt directly: \(31^7\bmod33\) via \(31\equiv-2\).
- **14.03:** DH tiny: \(p=23,g=5\): compute \(g^6\bmod23\).
- **14.04:** \(|G|=60\) (Chapter 8): Sylow data for \(5\)-Sylows; connect to \(A_5\) simplicity (stated, Ch. 6): index-\(2\) subgroup of \(A_5\) impossible because normal+simple.
- **14.05:** RSA constraint: why must \(m<n\)? Give failure example \(m=40,n=33\).
- **14.06:** Crystallographic orders allowed in plane lattices (stated list).

### B. Understanding

- **14.07:** Prove \(c^d\equiv m\pmod n\) for RSA when \(\gcd(m,n)=1\) using Euler.
- **14.08:** Explain why textbook RSA is malleable: \((m_1m_2)^e=c_1c_2\) — one sentence.
- **14.09:** Verify DH worked example shared secret \(=2\) by exponent arithmetic mod \(22\) (Fermat): \(ab=90\equiv2\pmod{22}\).

### C. Error analysis

- **14.10:** A learner declares RSA "provably secure because factoring is hard". Correct the epistemic status (assumption vs proof).
- **14.11:** A learner encrypts \(m=40\) with \(n=33\) and expects decryption to return \(40\). Show what actually returns and why.

### D. Applications

- **14.12:** Full RSA cycle: \(p=3,q=11,e=7\): \(\varphi=20\), \(d=3\) (\(21\equiv1\)). Encrypt \(m=2\); decrypt.
- **14.13:** DH with \(p=11,g=2,a=3,b=5\): messages and shared secret.
- **14.14:** Tiles: a hexagonal tiling's symmetry includes \(60^\circ\) rotations (order \(6\), allowed) — name the point-group element; why is a pentagonal periodic tiling impossible (stated restriction)?

### E. Transfer and review

- **14.15:** Prove RSA decryption via CRT for \(\gcd(m,n)>1\) (sketch both primes separately, CRT stated).
- **14.16:** Show DH shared secrets agree: \((g^b)^a=(g^a)^b=g^{ab}\) in \(\mathbb Z_p^{\times}\).
- **14.17:** State the crystallographic restriction precisely (plane lattice, rotation orders \(1,2,3,4,6\)) and its trace idea in two sentences.
- **14.18:** Reed–Solomon idea in one paragraph: encode message as polynomial over \(\mathbb F_{256}\), evaluate at more points than degree; distance \(=n-k+1\) (state; no proof required beyond evaluation-agreement argument sketch).
- **14.19:** Naive vs Strassen matrix multiplication exponents (stated): \(3\) vs \(\approx2.81\); why does this book not prove Strassen? (Scope statement.)

### F. Optional challenge

- **14.20:** Textbook RSA signature idea: sign by \(s=m^d\bmod n\), verify \(s^e\equiv m\). Explain forgery difficulty as factoring assumption (stated) and malleability caveat.

<!-- SOLUTIONS -->

**14.R1** \(3\cdot7=21\equiv1\pmod{20}\): \(d=\boxed{7}\).

**14.R2** \(4^3=64\equiv\boxed{31}\pmod{33}\).

**14.R3** \(31^7\equiv(-2)^7=-128\equiv\boxed{4}\pmod{33}\).

**14.G1** \(3d\equiv1\pmod{40}\): \(d=27\) (\(81\equiv1\)). \(c=9^3=729\bmod55\): \(729-13\cdot55=729-715=14\). Decrypt: \(14^{27}\bmod55\) — verify by Euler: \(9^{81}\equiv9\pmod{55}\) since \(81=2\cdot40+1\) and \(\gcd(9,55)=1\). Recovered \(\boxed{9}\).

**14.G2** \(19\equiv-4\): \(19^2=16\)? Compute directly: \(19^2=361\bmod23=361-345=16\); \(19^4=16^2=256\bmod23=256-253=3\); \(19^6=19^4\cdot19^2=3\cdot16=48\equiv2\). \(8^2=64\equiv18\); \(8^4=18^2=324\equiv324-322=2\); \(8^8=4\); \(8^{15}=8^8\cdot8^4\cdot8^2\cdot8=4\cdot2\cdot18\cdot8=1152\bmod23\): \(1152-50\cdot23=1152-1150=2\). Both \(\boxed{2}\).

**14.01** \(d=\boxed{7}\).

**14.02** \((-2)^7=-128\equiv\boxed{4}\pmod{33}\).

**14.03** \(5^6\bmod23=\boxed{8}\) (powers in Ch. 13.19 pattern).

**14.04** \(n_5\in\{1,6\}\). Index-\(2\) subgroup of \(A_5\) would be normal (index \(2\Rightarrow\) normal) and proper non-trivial, contradicting simplicity (stated). No such subgroup.

**14.05** Decryption can only return a residue in \(\{0,\ldots,n-1\}\): encryption of \(m=40\) uses \(40\bmod33=7\), so decryption returns \(7\), not \(40\). Hence \(m<n\) required.

**14.06** Orders \(\boxed{1,2,3,4,6}\) (60° increments of \(360/6\); no order \(5\)).

**14.07** \(ed=1+k\varphi(n)\). \(c^d=m^{ed}=m\cdot(m^{\varphi(n)})^k\equiv m\cdot1^k=m\pmod n\) by Euler, using \(\gcd(m,n)=1\).

**14.08** \(c_1c_2=(m_1m_2)^e\): multiplying ciphertexts multiplies plaintexts — an attacker can transform ciphertexts meaningfully without the key. Hence padding (OAEP) in real RSA.

**14.09** \(ab=6\cdot15=90\); \(90=4\cdot22+2\); \(\varphi(23)=22\), \(g^{22}\equiv1\), so \(g^{90}=g^2=25\equiv2\).

**14.10** Factoring hardness is an *assumption* (no proof that factoring is hard; quantum factoring exists). RSA correctness is proved; security is conditional on the assumption — label both.

**14.11** \(40\equiv7\pmod{33}\): encrypts as \(7\), decrypts to \(\boxed{7}\ne40\). Information lost mod \(n\); \(m<n\) is a genuine constraint.

**14.12** \(c=2^7=128\bmod33=128-99=29\). Decrypt: \(29^3\bmod33\): \(29\equiv-4\); \((-4)^3=-64\equiv-64+66=2\). \(\boxed{2}\) recovered.

**14.13** \(g^a=2^3=8\); \(g^b=2^5=32\equiv10\). Shared: \(10^3=1000\bmod11=1000-990=10\); \(8^5\bmod11\): \(8^2=9,8^4=4,8^5=32\equiv10\). Shared \(\boxed{10}\) (\(=2^{15}\bmod11\), \(2^{10}\equiv1\), \(2^{15}=2^5=10\) mod \(11\) check).

**14.14** \(60^\circ\) rotation has order \(6\) — allowed. Order \(5\) (72°) is excluded by the crystallographic restriction (stated): no periodic planar lattice has \(5\)-fold rotational symmetry.

**14.15** Mod \(p\): \(m^{ed}\equiv m\) by Fermat (\(ed\equiv1\pmod{p-1}\) since \((p-1)\mid\varphi(n)\)... \(ed=1+k(p-1)(q-1)\) so \(ed\equiv1\pmod{p-1}\)); similarly mod \(q\). CRT (stated) combines to equality mod \(pq=n\).

**14.16** \((g^b)^a=g^{ba}=g^{ab}=(g^a)^b\) by power laws in the abelian group \(\mathbb Z_p^{\times}\).

**14.17** A planar lattice's rotation symmetries have orders only \(1,2,3,4,6\). Idea: rotation matrix over \(\mathbb Z\) (lattice basis) has integer trace \(=2\cos\theta\), forcing \(\cos\theta\in\{0,\pm\tfrac12,\pm1\}\).

**14.18** Message coefficients form polynomial \(f\) of degree \(<k\) over \(\mathbb F_{256}\); codeword is \((f(\alpha_1),\ldots,f(\alpha_n))\) at \(n>k\) distinct points. Two distinct such polynomials agree in at most \(k-1\) points (Chapter 11 root bound on \(f-g\)), so distance \(\ge n-k+1\) (MDS property). Stated as the encoding idea; full theory deferred.

**14.19** Naive \(O(n^3)\); Strassen \(O(n^{2.81})\) (stated, 1969). Not proved here: proof uses block decomposition and induction — belongs to algorithms/numerical methods volume; this book records the stated exponent and its algebraic flavour.

**14.20** Signature \(s=m^d\): verification \(s^e=(m^d)^e=m^{de}\equiv m\). Forging \(s\) for a new \(m\) without \(d\) is the RSA problem (assumed hard, factoring-based, stated). Malleability caveat: products of signatures sign products of messages — padded hashing (named) is required in practice.
