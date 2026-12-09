# Numerical Methods and Optimisation

**Volume 9 · Mathematics for Independent Learners**

## How to use this book

Most problems worth solving cannot be solved exactly: the equation has no closed form, the system has a million unknowns, or the function is known only from measurements. Numerical methods turn such problems into finite computations *with error statements*. A number without an error claim is unfinished; this book teaches you to attach the claim, and to know when the claim is justified.

The route is deliberate. Chapters 1–2 build the language of error, floating point, conditioning, and convergence. Chapters 3–9 treat scalar problems: roots, interpolation, differentiation, integration. Chapters 10–13 treat systems: linear equations, iteration, least squares, eigenvalues. Chapters 14–15 treat optimisation, and Chapter 16 synthesises everything into professional practice: verification, validation, scaling, and reproducibility.

### Prerequisites

Use algebra and functions from Volumes 2–3, matrices and eigenpairs from Volume 5, and limits, derivatives, integrals, and Taylor's theorem from Volume 7. Basic programming is assumed at the level of reading short pseudocode and Python excerpts; every excerpt is explained mathematically before it appears. No prior numerical analysis is assumed.

### The route through the book

- **Chapters 1–2:** why approximation is unavoidable; floating point, cancellation, conditioning; algorithms, stopping rules, convergence rates and orders.
- **Chapters 3–4:** root finding by bisection and fixed-point iteration; Newton, secant, false position, hybrids, and their failure modes.
- **Chapters 5–6:** polynomial interpolation (Lagrange, Newton, error term, Runge); splines, monotonicity, and the extrapolation warning.
- **Chapters 7–9:** numerical differentiation (truncation vs roundoff, Richardson); trapezoid/Simpson; Gauss, adaptive, singular, and Monte Carlo integration.
- **Chapters 10–13:** elimination, pivoting, LU, conditioning; Jacobi, Gauss–Seidel, conjugate gradient; least squares; eigenvalues by power, inverse, Rayleigh, QR.
- **Chapters 14–16:** unconstrained optimisation; constrained optimisation and KKT; reliability, verification, validation, and professional reporting.

### How to study

Read a worked example with a pencil, then recompute it. For every method, ask four questions: What are the assumptions? What is the error order? How does it fail? What does the stopping test actually certify? The exercises in each chapter are ordered from fluency to challenge; the error-analysis items (category C) train exactly the scepticism this subject demands.

Two distinctions run through the book. *Truncation* error (from finite steps) fights *rounding* error (from finite precision): more work helps the first and hurts the second. And *residual* (how well the computed answer satisfies the equations) is not *error* (how far it is from the true answer): conditioning is the bridge, and Chapter 10 builds it.

### Questions, solutions, and navigation

Every indexed question has a solution in the final part, after all chapters and the reference. Click a question label to visit its solution; click the solution label to return. For example, **4.R1** is a readiness check, **4.G1** guided practice, and **4.12** Independent Exercise 12 of Chapter 4. The contents contain actual PDF page numbers, and bookmarks provide further navigation.

### Conventions

- Floating point means IEEE double precision (53 binary digits) unless stated otherwise; machine epsilon is \(\varepsilon=2^{-52}\).
- \(O(\cdot)\) hides a constant; orders are stated for smooth functions under the hypotheses given. Observed orders from tables are diagnostics, not proofs.
- Convergence theorems are labelled: *proved/sketched*, *stated without proof*, or *stated without proof — see references*. Where a result is used without proof, its hypotheses are stated in full.
- Finite-precision computation is never presented as proof. Numerical tables evidence behaviour; theorems (labelled) cover generality.
- Code excerpts are pseudocode or short Python with only the standard library; they are tested by the volume's checking scripts where they make numerical claims.

### What finite precision can and cannot do

A program that prints sixteen digits has not established sixteen digits. Conditioning bounds what the *data* allow; stability bounds what the *algorithm* preserves; truncation bounds what the *step count* delivers. This volume computes all three whenever a precision claim is made, and Chapter 16 turns the habit into a reporting checklist.

### What this volume does—and does not—promise

It gives a first course in numerical analysis and optimisation: roots, interpolation, differentiation, integration, linear systems, least squares, eigenvalues, and constrained/unconstrained optimisation, each with assumptions, derivations or labelled statements, error orders, failure cases, and worked numbers. It does not treat differential equations, FFT, sparse-direct internals, global optimisation, or stochastic optimisation beyond Monte Carlo integration. Those are later subjects. The aim is independent reasoning: know what a computation means, when to trust it, and how to check.
