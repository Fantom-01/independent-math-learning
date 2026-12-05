# Linear Algebra

**Volume 5 · Mathematics for Independent Learners**

## How to use this book

Linear algebra studies vectors, linear combinations, and transformations that preserve those combinations. It connects simultaneous equations with geometry, data, graphics, optimisation, and algorithms.

We begin with things you can calculate and draw. Only after those examples are familiar do we name the more abstract structures. A vector space is not introduced as an unexplained list of rules; it describes operations you have already used.

### Prerequisites

Use the arithmetic and algebra of Volumes 1–2, coordinates and elementary trigonometry from Volume 3, and the function/proof language of Volume 4. Calculus is not needed.

In particular, be comfortable solving a simple equation, multiplying signed numbers, interpreting a function, and distinguishing a general argument from examples. Each chapter's readiness check identifies the immediate prerequisites.

No programming experience is assumed. Computing examples explain their mathematical model before discussing implementation.

### The route through the book

- **Chapters 1–2:** vectors, lengths, angles, and elementary projection.
- **Chapters 3–4:** systems of equations and elimination.
- **Chapters 5–7:** matrices, transformations, invertibility, and rank.
- **Chapters 8–10:** subspaces, bases, coordinates, kernels, and images.
- **Chapters 11–12:** determinants, eigenvectors, and repeated transformations.
- **Chapters 13–14:** orthogonality, QR, projection, and least squares.
- **Chapters 15–16:** symmetric matrices, quadratic forms, singular values, and approximation.

Applications are woven through the foundations rather than postponed to a final catalogue. They include mixing models, geometric transformations, network updates, data fitting, and compression.

### How to study

Read a worked example with a pencil. Before each next step, ask what operation is being performed and why it preserves the problem. Then attempt guided practice before independent exercises.

For a matrix calculation, check dimensions first. For a solution, substitute into the original equations. For a theorem, check its hypotheses. For a geometric picture, identify which features are exact and which are only an illustration.

Keep both interpretations in view:

- **Calculation:** what numbers or formulas result?
- **Structure:** what does the result say about freedom, information, dimension, or geometry?

Neither interpretation replaces the other. You can calculate a determinant correctly while misunderstanding invertibility, or describe a projection convincingly while projecting onto the wrong space.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return.

For example, **4.R1** is a readiness check, **4.G1** is guided practice, and **4.12** is Independent Exercise 12 of Chapter 4. Multipart questions retain one label.

The contents contain actual PDF page numbers. Bookmarks provide further navigation.

Try a problem before reading its solution. Afterwards, reconstruct the reasoning without copying. Different valid methods are welcome, but an unexplained answer is not equivalent to an explanation.

### Conventions

- Scalars and vector entries are real unless explicitly stated otherwise.
- Vectors are columns. We sometimes write \((x,y)\) inline to save space; it denotes the same coordinate vector, not a change of multiplication convention.
- \(\mathbb R^n\) is the set of real n-coordinate vectors. Coordinate order matters.
- \(A^T\) is the transpose. \(I_n\) is the n-by-n identity matrix; a subscript may be omitted when size is clear.
- \(\mathbf0\) denotes a zero vector and 0 a scalar or zero matrix when the context determines its type.
- Lengths and orthogonality use the standard Euclidean dot product unless a different inner product is explicitly introduced.
- Exact fractions remain exact. Decimal rounding is indicated, not silently treated as equality.
- Eigenvectors are nonzero. A basis for the zero subspace is the empty list.

### Exact mathematics and numerical work

Early calculations use exact arithmetic to expose structure. Later chapters explain why floating-point computation needs scaling, stable algorithms, and sensible tolerances.

A tiny nonzero number is not mathematically zero. A computed zero may reflect rounding. An exact rank theorem does not by itself tell you how to decide numerical rank in noisy data.

### What this volume does—and does not—promise

The book gives a substantial first course in finite-dimensional real linear algebra. It introduces the spectral theorem and singular value decomposition with clear statements, examples, and supporting arguments; it does not claim to prove every existence theorem from first principles.

Advanced numerical linear algebra, infinite-dimensional spaces, a full complex theory, and deeper geometry remain later subjects. You do not need them to understand the central ideas here.

The aim is independent reasoning: know what a calculation means, which conditions justify it, and how to check whether its answer solves the actual problem.
