# Quick Reference · Glossary and Symbols

## Logical language

| Symbol | Meaning |
|---|---|
| \(\neg P\) | Not P |
| \(P\land Q\) | Both P and Q |
| \(P\lor Q\) | At least one, including both |
| \(P\oplus Q\) | Exactly one |
| \(P\Rightarrow Q\) | False only when P is true and Q false |
| \(P\Leftrightarrow Q\) | Same truth value |
| \(\forall x\in D\) | For every allowed x |
| \(\exists x\in D\) | For at least one allowed x |

The contrapositive of \(P\Rightarrow Q\) is \(\neg Q\Rightarrow\neg P\). The converse is \(Q\Rightarrow P\), not generally equivalent.

Negating a quantifier swaps universal and existential, then negates its condition. Preserve order.

## Sets and functions

Membership \(x\in A\) differs from inclusion \(A\subseteq B\).

Union \(\cup\) means or; intersection \(\cap\) means and; difference \(A\setminus B\) excludes B. Complements require a universe.

An equivalence relation is reflexive, symmetric, and transitive. A partial order is reflexive, antisymmetric, and transitive.

An injection has no input collisions; a surjection covers its stated codomain; a bijection has both properties.

## Counting

\[
P(n,k)=\frac{n!}{(n-k)!},\qquad
\binom nk=\frac{n!}{k!(n-k)!}\quad(0\le k\le n).
\]

There are \(2^n\) subsets of an n-element set. Add disjoint cases; multiply successive choices with the stated branch counts.

\[
|A\cup B|=|A|+|B|-|A\cap B|.
\]

N objects in k ≥ 1 boxes force a box with at least \(\lceil N/k\rceil\) objects.

## Integers

\(a\mid b\) means b = ak for some integer k.

For positive b, division is \(a=bq+r\), with \(0\le r<b\).

Euclid: \(\gcd(a,b)=\gcd(b,a\bmod b)\) while b > 0.

Bézout: \(\gcd(a,b)=ua+vb\) for integer coefficients, when a,b are nonnegative and not both zero.

\(a\equiv b\pmod m\) means m divides a − b. For m > 1, an inverse of a exists exactly when \(\gcd(a,m)=1\).

## Graphs and trees

Unless specified: finite, simple, undirected graphs.

Total degree is twice the number of edges. The number of odd-degree vertices is even.

A path repeats no vertices; a trail repeats no edges. Euler routes cover edges; Hamilton routes cover vertices.

A tree is nonempty, connected, and acyclic. On n vertices it has n − 1 edges and unique paths.

A full binary tree has L = I + 1 leaves when it has I internal vertices. Height is measured in edges from the root.

## Proof and algorithms

Induction requires a base and a general propagation step. Strong induction permits all earlier cases.

An invariant is preserved; a strictly decreasing nonnegative integer measure proves termination.

Partial correctness: correct result if the allowed execution terminates. Total correctness additionally establishes termination.

Big O gives an eventual upper bound; Omega a lower bound; Theta both. State input size, operation model, and best/worst/average case.

## Before accepting an argument

Check domains, existence, zero cases, strict boundaries, all required directions, and whether the conclusion follows from the premises actually established.

One counterexample can refute a universal claim. Examples do not generally prove an infinite claim. A genuinely exhaustive finite check can be a proof.
