# Abstract Algebra

**Volume 8 · Mathematics for Independent Learners**

## How to use this book

Abstract algebra studies sets equipped with operations and the laws those operations obey. A group has one operation with inverses; a ring has two operations linked by distributivity; a field additionally inverts every non-zero element. The same three questions recur at every level: *is it closed? which axioms hold, with what witnesses when they fail? and which maps respect the structure?*

The book begins with sets, functions, and equivalence relations, builds the arithmetic of \(\mathbb Z\) and \(\mathbb Z_n\), and only then names groups. That order matters: cosets are equivalence classes, \(\mathbb Z_n\) is a quotient, and normal subgroups are kernels — the first two chapters are the vocabulary for everything after.

### Prerequisites

Use sets, functions, relations, and proof technique from Volumes 4–5; matrices and complex numbers from Volume 5; elementary arithmetic and algebra from Volumes 1–3. Be comfortable with function notation, inverse functions, matrix multiplication, and the difference between an example and a general argument.

No prior abstract algebra is assumed. You do **not** need calculus for this volume.

### The route through the book

- **Chapters 1–2:** sets, functions, relations, equivalence classes, operations and closure; divisibility, the Euclidean algorithm, primes, modular arithmetic.
- **Chapters 3–5:** groups and their many examples; subgroups, cyclic groups, cosets, Lagrange's theorem (and its failing converse); homomorphisms, kernels, normal subgroups, quotient groups, the first isomorphism theorem.
- **Chapters 6–8:** permutations, parity, and the alternating group; group actions, orbits, stabilisers, Burnside's lemma, Cayley's theorem; direct products, finite abelian structure and Sylow's theorems (stated).
- **Chapters 9–11:** rings, domains, fields, characteristic, polynomial rings; ideals, quotient rings, maximal and prime ideals; polynomial roots, irreducibility over \(\mathbb Q\) (rational-root, Eisenstein, mod-\(p\) tests), unique factorisation.
- **Chapters 12–14:** field extensions, degree, minimal polynomials, \(\mathbb F_{p^n}\) (existence stated); finite fields \(\mathbb F_4,\mathbb F_8\), discrete logarithms, Hamming codes; applications: RSA, Diffie–Hellman (sketched), symmetry and crystallography, coding, algebraic complexity.
- **Chapters 15–16:** structure and classification themes (mini-classifications, invariants); synthesis: comparison table, proof-strategy guide, common-errors catalogue, labelled bridges to Galois and representation theory (toured, not developed).

### How to study

Read a worked example with a pencil. Before each step, ask: *which axiom, which definition, which stated theorem justifies this?* For a group or ring claim, check closure first, then each axiom with witnesses. For a map, verify operation preservation for all inputs from the formula — a single numeric check never proves a homomorphism.

Keep three discipline questions in view:

- **Equality or isomorphism?** \(G/N\) is a set of cosets; claims about it use \(\cong\), never \(=\) to \(G\) or \(H\).
- **Proved or stated?** Sylow's theorems, simplicity of \(A_n\) (\(n\ge5\)), finite abelian structure, existence/uniqueness of \(\mathbb F_{p^n}\), Gauss's lemma, and the crystallographic restriction are **stated, not proved** in this book and are labelled wherever used.
- **In which ring?** Irreducibility, roots, and inverses depend on the coefficient ring. Name it every time.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return.

For example, **4.R1** is a readiness check, **4.G1** is guided practice, and **4.12** is Independent Exercise 12 of Chapter 4. Multipart questions retain one label. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

Try a problem before reading its solution. Afterwards, reconstruct the reasoning without copying. A correct answer with unjustified steps is not equivalent to an explanation.

### Conventions

- Composition of functions and permutations is **right-to-left**: \((gh)(x)=g(h(x))\). Cycle notation lists images in order: \((1\,2\,3)\) sends \(1\mapsto2\), \(2\mapsto3\), \(3\mapsto1\).
- Additive notation (\(+\) with identity \(0\)) is used for abelian groups such as \(\mathbb Z_n\); multiplicative notation elsewhere. State which you are using.
- \(\mathbb Z_n\) means residues \(\{0,\ldots,n-1\}\) with operations mod \(n\); \(\mathbb Z_n^{\times}\) is its unit group. \(\mathbb F_p=\mathbb Z_p\) for prime \(p\); \(\mathbb F_{p^n}\) is *a* field with \(p^n\) elements (unique up to isomorphism, stated).
- Rings in this book have a unity \(1\ne0\) unless explicitly stated otherwise. Commutativity is stated when assumed; matrix rings are the standing non-commutative example.
- Left cosets are \(gH\); right cosets are \(Hg\). They coincide for all \(g\) exactly when \(H\) is normal — say which side you mean until then.
- Exact fractions, radicals, and finite-field expressions stay exact. Decimal approximations are labelled as such.

### Exact mathematics and computational checks

Finite examples (Cayley tables, \(S_n\) computations, \(\mathbb F_8\) power tables) are verified exactly, by hand steps and by the accompanying scripts. The scripts check group axioms for listed examples, element orders, coset counts, homomorphism properties on the stated finite sets, polynomial factorisations, and finite-field arithmetic. They do not prove general theorems, and they do not check the prose.

Several deep theorems are stated and used without proof, always labelled: Sylow's theorems, simplicity of \(A_n\) for \(n\ge5\), the structure of finite abelian groups, existence/uniqueness of \(\mathbb F_{p^n}\), Gauss's lemma, the shape of the classification of finite simple groups, and the crystallographic restriction. Their hypotheses are stated because applying them without those hypotheses produces false conclusions (for instance, a subgroup of order \(6\) in \(A_4\)).

### What this volume does—and does not—promise

The book gives a substantial first course in groups, rings, and fields: subgroups, quotients, actions, permutations, ideals, polynomial factorisation, field extensions, finite fields, and applications to cryptography and codes. It prepares for Galois theory, representation theory, and commutative algebra.

It does not prove Sylow's theorems, the simplicity of \(A_n\), the structure theorem for finite abelian groups, or the classification of finite simple groups; it does not develop Galois theory, representation theory, or cryptographic security proofs. Those are later subjects. The aim is independent reasoning: know what a calculation means, which axioms justify it, and how to check whether its answer solves the actual problem.
