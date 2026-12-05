# 13. Trees, Hierarchies, and Spanning Connections

**Starting point:** Graphs, paths, cycles, counting, and induction.

**Destination:** Prove basic tree properties, read rooted and binary trees, and distinguish hierarchy, spanning connectivity, and minimum cost.

## Readiness check

- **13.R1:** What makes an undirected graph connected?
- **13.R2:** What is a cycle?
- **13.R3:** How many edges has a path on four vertices?

Review Chapter 12 as needed.

## 13.1 A tree has no redundant route

A **tree** is a nonempty connected simple undirected graph with no cycle. A **forest** is an acyclic graph that may have multiple components.

In a tree, every two vertices have exactly one path between them:

- Connectivity gives at least one.
- If there were two distinct simple paths, follow their first divergence until they rejoin; those sections would form a cycle.

Conversely, a graph with exactly one path between every two vertices is connected and cannot contain a cycle, because a cycle would supply two routes.

This uniqueness is why trees model branching rather than general networks with alternative routes.

:::figure rooted-tree
The seven-vertex tree has six edges. Choosing R as the root creates parent–child roles without changing its undirected connections.
:::

## 13.2 Leaves support induction

A **leaf** in a tree with at least two vertices has degree 1.

Every such finite tree has a leaf. Take a longest path. An endpoint cannot have another neighbour outside the path, or it could be extended. It cannot have another neighbour on the path, or there would be a cycle. Thus the endpoint has degree 1.

The same argument applies to both endpoints, so there are at least two leaves.

### Worked example: a tree with n vertices has n − 1 edges

Base n = 1: there are zero edges.

For a larger tree, remove a leaf and its one edge. The remaining graph is connected—paths between remaining vertices never need a leaf as an internal point—and acyclic. It is a tree on n − 1 vertices.

By induction it has n − 2 edges. Restore the removed edge to obtain n − 1.

The single-vertex tree is a useful boundary case. In rooted terminology its root has no children and is a leaf, though its undirected degree is 0.

### Guided practice

- **13.G1:** A tree has 12 vertices. How many edges? If it has 7 leaves, how many vertices are not leaves?

## 13.3 Spanning trees retain connectivity

A **spanning tree** of a connected graph includes every vertex and some of its edges, forming a tree.

To obtain one, remove an edge from any cycle. The alternate route around the cycle preserves connectivity. Repeating stops because the graph has finitely many edges, leaving a connected acyclic graph.

An edge whose removal disconnects a graph is a **bridge**. Every tree edge is a bridge, because there is no alternate path.

For a connected simple graph on n vertices, n − 1 edges are therefore the minimum needed for connectivity. A graph with n − 1 edges is not necessarily a tree if connectivity is not given: a triangle and an isolated vertex have 4 vertices, 3 edges, and are disconnected.

### Worked example: a square with one diagonal

The graph has 4 vertices and 5 edges. A spanning tree keeps 3 appropriate edges, such as AB, BC, CD. Keeping the triangle AB, BC, AC would leave D disconnected and would not be a spanning tree.

## 13.4 Roots create hierarchy

Choose one vertex as a **root**. Each other vertex's **parent** is its neighbour on the unique path towards the root. Its other farther neighbours are its **children**.

An **ancestor** lies on the route to the root. **Depth** is the number of edges from the root. The tree's **height** is the greatest depth.

The root has depth 0. A root-to-leaf path of three edges has depth 3 at that leaf, not 4.

A **binary tree** is a rooted tree in which each vertex has at most two children. A **full binary tree** has exactly two children at every internal, non-leaf vertex.

These are not the same as “every undirected degree is at most 2”: a non-root internal binary-tree vertex may have two children plus a parent, giving degree 3.

### Guided practice

- **13.G2:** In the diagram's tree, R has children A,B; A has C,D; B has E,F. Find height, leaf count, internal count, and degree of A.

## 13.5 Count a full binary tree two ways

Let I be the number of internal vertices and L the leaves. Each internal vertex has two child edges, so total edges = 2I.

The tree has I + L vertices, so it also has I + L − 1 edges. Equate:

\[
2I=I+L-1,\qquad L=I+1.
\]

Thus a full binary tree has \(2I+1\) vertices. “Full” does not imply equal leaf depths or minimum height.

At depth d, an arbitrary binary tree has at most \(2^d\) vertices, so height h gives at most:

\[
1+2+\cdots+2^h=2^{h+1}-1.
\]

Equality requires every level through h to be filled. A long one-child chain can instead have height n − 1.

:::figure binary-levels
The levels of a filled binary tree hold 1, 2, and 4 vertices. Height counts edges from the root, so this tree has height 2.
:::

## 13.6 Weighted connections need an extra objective

A **weighted graph** gives each edge a cost. A **minimum spanning tree** is a spanning tree of least total edge weight.

Any spanning tree has n − 1 edges, but different choices can have different costs.

For a triangle with edge costs AB = 1, BC = 2, AC = 5, keeping AB and BC costs 3, while AB and AC costs 6. Both are spanning trees; only the cheaper is minimum.

A local “pick the cheapest-looking edge” idea needs a proof before becoming a correct general algorithm. Chapter 16 develops the habit of separating a promising procedure from its justification.

## 13.7 Where trees help—and where they do not

Trees represent directory hierarchies, syntax, recursive calls, decisions, and minimal connectivity.

A system with shared subexpressions or multiple parents may need a directed acyclic graph rather than a tree. A network needing redundant routes is deliberately not a tree.

The model's structure should follow the relationships, not the fact that a tree diagram is visually convenient.

## Chapter summary

A tree is connected and acyclic, with unique paths and n − 1 edges. Rooting creates hierarchy; binary conditions constrain children, not all degrees. Spanning connectivity and minimum cost are separate requirements.

## Independent exercises

### A. Fluency

- **13.01:** A tree has 9 vertices. Find its edge count.
- **13.02:** A tree has 14 edges. Find its vertex count.
- **13.03:** A root-to-vertex path contains 4 edges. Find its depth.
- **13.04:** A full binary tree has 6 internal vertices. Find leaves and total vertices.
- **13.05:** Find the maximum vertices of a binary tree of height 3.
- **13.06:** Find the height of a one-child chain with 5 vertices rooted at an endpoint.

### B. Understanding

- **13.07:** Why does a tree have only one path between two vertices?
- **13.08:** Why is every edge of a tree a bridge?
- **13.09:** Why does removing a cycle edge preserve connectivity?

### C. Error analysis

- **13.10:** A learner concludes “n − 1 edges means tree” without connectivity. Give a counterexample.
- **13.11:** A learner says every binary-tree vertex has undirected degree at most 2. Correct it.

### D. Applications

- **13.12:** Connect 20 sites with a tree-shaped network. How many links?
- **13.13:** A decision tree is full binary with 8 leaves. Find internal vertices.
- **13.14:** In a triangle with weights 2,3,10, find a minimum spanning-tree cost.

### E. Transfer and review

- **13.15:** Does a single isolated vertex count as a tree?
- **13.16:** In the tree R–A, R–B, A–C, identify C's parent and depth.
- **13.17:** Prove a forest with n vertices and c components has n − c edges.
- **13.18:** What is the maximum number of vertices at depth 5 in a binary tree?
- **13.19:** Can a full binary tree have 10 total vertices? Explain.

### F. Optional challenge

- **13.20:** Prove that adding one edge between two previously nonadjacent vertices of a tree creates exactly one cycle.

<!-- SOLUTIONS -->

**13.R1** Every pair of vertices is joined by a path.

**13.R2** A closed route with no repeated vertices except its matching first/last vertex, of at least three edges in our simple-graph convention.

**13.R3** \(\boxed3\).

**13.G1** Edges \(\boxed{11}\); non-leaves \(12-7=\boxed5\).

**13.G2** Height \(\boxed2\); leaves \(\boxed4\); internal vertices \(\boxed3\); degree of A \(\boxed3\).

**13.01** \(\boxed8\).

**13.02** \(\boxed{15}\).

**13.03** \(\boxed4\).

**13.04** L = 7; total \(6+7=\boxed{13}\).

**13.05** \(2^4-1=\boxed{15}\).

**13.06** \(\boxed4\).

**13.07** Two distinct paths would contain a cycle between their divergence and rejoining points.

**13.08** Removing it breaks the unique path between its endpoints.

**13.09** The rest of the cycle supplies an alternate route between that edge's endpoints.

**13.10** A triangle plus an isolated vertex has n = 4 and 3 edges but is not connected.

**13.11** A non-root internal vertex may have two children and a parent, giving degree 3.

**13.12** \(20-1=\boxed{19}\).

**13.13** I = L − 1 = \(\boxed7\).

**13.14** Keep the two cheaper edges; any two triangle edges connect all vertices. Cost \(\boxed5\).

**13.15** **Yes**, it is nonempty, connected, and acyclic.

**13.16** Parent **A**, depth \(\boxed2\).

**13.17** Each component is a tree with \(n_i-1\) edges. Summing over c components gives \(\sum n_i-c=n-c\).

**13.18** \(2^5=\boxed{32}\).

**13.19** **No.** A full binary tree has odd total \(2I+1\).

**13.20** The original tree has one path between the chosen endpoints. The new edge closes it into a cycle. Any cycle must use the new edge because the original had none; removing that edge leaves the unique original path, so no second cycle is possible.
