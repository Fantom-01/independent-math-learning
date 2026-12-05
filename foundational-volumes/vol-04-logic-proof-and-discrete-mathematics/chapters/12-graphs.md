# 12. Graphs, Paths, and Connectivity

**Starting point:** Sets, relations, counting, and proof by cases.

**Destination:** Model networks precisely, distinguish paths from trails, use degree counting, and recognise Euler-route conditions.

## Readiness check

- **12.R1:** Evaluate \(\binom52\).
- **12.R2:** What is an unordered pair of distinct elements?
- **12.R3:** If every edge has two endpoints, how many endpoint incidences do 7 edges contribute?

Review sets and counting if needed.

## 12.1 A graph records connections

A **graph** \(G=(V,E)\) has a set V of **vertices** and a set E of **edges**. In a simple undirected graph, each edge is an unordered pair of distinct vertices, with no duplicate edges.

Unless stated otherwise, this book's graphs are finite, simple, and undirected. A **loop** joins a vertex to itself; **parallel edges** repeat a connection. Those belong to other graph models.

A **directed graph** has ordered edges or arrows. “A sends data to B” need not imply the reverse.

The drawing is not the graph itself. Edge lengths and crossing lines mean nothing unless specified. A crossing creates a vertex only when it is designated as one.

### Worked example: a four-vertex graph

Let \(V=\{A,B,C,D\}\) and edges AB, BC, CD, DA, AC. This is a square boundary with one diagonal.

:::figure graph-degrees
Every edge contributes to the degree of both endpoints. Vertices A and C have degree 3; B and D have degree 2.
:::

Vertices joined by an edge are **adjacent**. The **degree** of a vertex is its number of incident edges. An **isolated** vertex has degree zero.

## 12.2 The handshaking lemma

Every edge contributes 2 to the total degree, so:

\[
\sum_{v\in V}\deg(v)=2\lvert E\rvert.
\]

In the example, \(3+2+3+2=10=2(5)\).

Consequently the number of odd-degree vertices is even. Even-degree contributions have even sum; an odd number of odd contributions would make the total odd, contradicting the formula.

This is a **double-counting proof**: count the same endpoint incidences by vertices and by edges.

### Guided practice

- **12.G1:** A graph has degrees 3,3,2,2,2. How many edges? Could a graph have degrees 3,3,3,2? Explain.

## 12.3 Walk, trail, path, and cycle

A **walk** is a sequence of vertices with an edge between successive entries.

- A **trail** repeats no edge.
- A **path** repeats no vertex.
- A **cycle** is a closed route of at least three edges with no repeated vertices except the matching start/end.

A walk can repeat both vertices and edges. A trail may revisit vertices. These distinctions matter in route problems.

In the worked graph, A–B–C–D–A–C is a trail using every edge once, but is not a path because A and C repeat.

A graph is **connected** if every pair of vertices has a path between them. Its **connected components** are maximal connected vertex groups.

The distance between connected vertices in an unweighted graph is the smallest number of edges in a path, not the geometric length in the drawing.

### Worked example: shortest connection

From B to D in the example, B–A–D and B–C–D each use two edges. There is no direct BD edge, so the distance is 2.

## 12.4 Euler routes use every edge

An **Euler trail** uses every edge exactly once. An **Euler circuit** is an Euler trail returning to its starting vertex.

For a finite undirected graph with at least one edge, all vertices of positive degree must lie in one component for either route to exist.

Under that connectivity condition:

- An Euler circuit exists exactly when every degree is even.
- An open Euler trail exists exactly when exactly two degrees are odd; its endpoints are those vertices.

Why the parity condition? Every intermediate visit pairs an arrival edge with a departure edge. A closed route pairs every used incident edge. An open route leaves one unpaired edge at each of its two ends.

### Why the condition is also sufficient

When all degrees are even, follow unused edges until you cannot continue. You cannot get stuck away from the start: arriving would leave an unused departure whenever the number of used incident edges is odd. Thus you obtain a closed trail.

If edges remain, connectivity gives a vertex on the existing trail from which an unused-edge excursion can begin. Follow another closed trail and splice it into the first. Repeating exhausts the finite edge set.

With two odd vertices, temporarily add an edge between them, allowing a parallel edge if needed. The resulting even-degree multigraph has a circuit by the same argument. Remove the extra edge to obtain the desired open trail.

This is a constructive proof, not merely a degree test observed on examples.

### Guided practice

- **12.G2:** For the square-plus-diagonal graph, identify valid Euler-trail endpoints and give a full trail.

## 12.5 Hamilton routes ask a different question

A **Hamilton path** visits every vertex exactly once. A **Hamilton cycle** visits every vertex once and returns to the start.

Euler questions concern edges; Hamilton questions concern vertices. Their criteria are not interchangeable.

The square-plus-diagonal graph has a Hamilton cycle A–B–C–D–A, although that cycle ignores the diagonal. Its Euler trail must use the diagonal too.

There is no equally simple general degree-parity criterion for Hamilton cycles. Do not turn an Euler theorem into a claim about all route problems.

## 12.6 Representations and model choices

An **adjacency list** stores each vertex's neighbours. An **adjacency matrix** has a 1 at row u, column v when an edge joins them, otherwise 0.

For a simple undirected graph, the matrix is symmetric and its diagonal is zero. A directed graph need not have either property.

A complete graph \(K_n\) joins every pair, with \(\binom n2=n(n-1)/2\) edges.

Computing applications include networks, dependency structures, social links, and state transitions. Choose directed versus undirected edges, weights, and permitted repeated edges according to the actual problem.

## Chapter summary

Specify the graph model. Degrees support double counting; paths explain connectivity; Euler and Hamilton routes solve different problems. A representation records the structure but does not supply unstated distance or direction assumptions.

## Independent exercises

### A. Fluency

- **12.01:** How many edges has \(K_5\)?
- **12.02:** Degrees are 2,2,2,2. How many edges?
- **12.03:** In edges AB, BC, CA, CD, find degree of C.
- **12.04:** In that graph, find distance from A to D.
- **12.05:** Is A–B–C–A a path under our definition? Is it a cycle?
- **12.06:** Can a graph have exactly three odd-degree vertices?

### B. Understanding

- **12.07:** Why does total degree equal twice the edge count?
- **12.08:** Distinguish an Euler trail and a Hamilton path.
- **12.09:** Why does an edge crossing in a drawing not automatically create a vertex?

### C. Error analysis

- **12.10:** A learner says even degrees alone guarantee an Euler circuit, ignoring disconnected edge-containing components. Give a counterexample.
- **12.11:** A learner calls A–B–C–A a path because no edge repeats. Which concept fits that reasoning?

### D. Applications

- **12.12:** A mutual-acquaintance network has 8 people, each knowing 3 others. How many acquaintance pairs?
- **12.13:** A one-way link A→B is modelled as undirected. What false capability could this introduce?
- **12.14:** A connected graph has exactly two odd vertices U,V. Where must an open Euler trail start and end?

### E. Transfer and review

- **12.15:** Give an Euler circuit in a triangle A–B–C–A.
- **12.16:** Does the path graph A–B–C–D have an Euler trail? Give one.
- **12.17:** How many connected components has edge set {AB, CD} on vertices {A,B,C,D,E}?
- **12.18:** State two matrix properties of a simple undirected graph.
- **12.19:** Prove the number of odd-degree vertices is even.

### F. Optional challenge

- **12.20:** Prove that in every simple graph with n ≥ 2 vertices, two vertices have equal degree. Explain why degrees 0 and n − 1 cannot both occur.

<!-- SOLUTIONS -->

**12.R1** \(\boxed{10}\).

**12.R2** A two-element set such as {A,B}, where swapping the written order changes nothing.

**12.R3** \(\boxed{14}\).

**12.G1** Total degree 12 gives \(\boxed6\) edges. The second sequence sums to 11, impossible because total degree must be even.

**12.G2** Endpoints A and C. One trail is \(\boxed{A-B-C-D-A-C}\), using each of the five edges once.

**12.01** \(\binom52=\boxed{10}\).

**12.02** Total 8, so \(\boxed4\) edges.

**12.03** C meets B,A,D, so \(\boxed3\).

**12.04** A–C–D uses two edges, and AD is absent: \(\boxed2\).

**12.05** Not a path because A repeats; it is a cycle.

**12.06** **No**, the odd-degree count must be even.

**12.07** Each edge has two distinct endpoints and is counted once at each.

**12.08** The former uses every edge once; the latter visits every vertex once.

**12.09** Graph vertices are specified objects. A drawing's incidental crossing is not in the vertex set unless declared.

**12.10** Two disjoint triangles have only degree-2 vertices, but no route can cover edges in both components.

**12.11** A **trail** repeats no edges. This example is also a cycle.

**12.12** Total degree \(8(3)=24\); pairs \(24/2=\boxed{12}\).

**12.13** It would allow a B-to-A traversal or transmission not provided by the one-way link.

**12.14** Start at one of U,V and end at the other.

**12.15** \(\boxed{A-B-C-A}\).

**12.16** **Yes**, \(\boxed{A-B-C-D}\).

**12.17** \(\boxed3\): {A,B}, {C,D}, and isolated {E}.

**12.18** The matrix is symmetric and has a zero diagonal.

**12.19** The total degree is even. Even-degree vertices contribute an even sum, so the sum of odd degrees is even. A sum of odd integers is even only when their count is even.

**12.20** Degrees lie from 0 to n − 1, but those two extremes cannot coexist: a degree-(n − 1) vertex would connect to a supposedly isolated vertex. Thus at most n − 1 degree values occur among n vertices, forcing a repetition.
