# 16. Algorithm Correctness and Mathematical Problem-Solving

**Starting point:** Implication, induction, invariants, graphs, and algorithm costs.

**Destination:** State preconditions and postconditions, prove a loop's partial correctness and termination separately, and assemble mathematical tools into reliable solutions.

## Readiness check

- **16.R1:** Distinguish an invariant from a decreasing measure.
- **16.R2:** What makes a universal implication false?
- **16.R3:** Evaluate the sum of an empty collection of numbers using the additive identity.

Review Chapters 2 and 7 if needed.

## 16.1 A program needs a specification

A **precondition** states what must hold before execution. A **postcondition** states what must hold when it finishes.

**Partial correctness** means: if the precondition holds and execution terminates, the postcondition holds.

**Total correctness** adds termination for every allowed input.

An infinite loop can satisfy a partial-correctness implication without producing an answer. A terminating program can consistently produce the wrong answer. Both obligations matter.

These proofs concern the stated model. Mathematical integers do not overflow, but fixed-width machine integers can. A proof for exact arithmetic does not silently establish the behaviour of an overflowing implementation.

## 16.2 A complete loop proof: list summation

**Precondition:** A is a finite list of n numbers; additions use exact arithmetic.

**Postcondition:** return the sum of all entries, with empty sum zero.

```text
s = 0
i = 0
while i < n:
    s = s + A[i]
    i = i + 1
return s
```

The list is indexed 0 through n − 1. Assignment replaces the old value; it is not an algebraic equality asserting a number equals itself plus one.

Use this **loop invariant**, evaluated just before the condition is tested:

\[
0\le i\le n,\qquad
s=\sum_{j=0}^{i-1} A[j].
\]

It says s is the sum of the already processed prefix. When i = 0, that prefix is empty.

:::figure prefix-invariant
The shaded prefix has already been accumulated in s. The next iteration adds A[i] and extends that prefix by one entry.
:::

### Initialisation

At i = 0, s = 0 is the empty sum, and \(0\le0\le n\). The invariant holds.

### Maintenance

Assume the invariant and i < n. Then A[i] is a valid entry. Adding it makes s the sum through position i. Incrementing i makes that precisely the new processed prefix. The bound i ≤ n is preserved.

### Exit

When the condition is false, i ≥ n. Combined with i ≤ n, this gives i = n. The invariant then says s is the sum of all entries, establishing the postcondition.

### Termination

The measure n − i is a nonnegative integer, and decreases by one each iteration. Therefore the loop stops.

The proof also covers n = 0: no iteration occurs and zero is returned.

### Guided practice

- **16.G1:** Trace the algorithm on [3, −1, 4]. Record (i,s) before each condition test and check the invariant.

## 16.3 Finding a maximum: change the precondition

An empty list has no largest entry, so require n ≥ 1.

```text
best = A[0]
i = 1
while i < n:
    if A[i] > best:
        best = A[i]
    i = i + 1
return best
```

Assume a total order on entries, excluding problematic values such as unordered NaNs unless handled explicitly.

Invariant: \(1\le i\le n\), and best is the largest entry among positions 0 through i − 1.

Initially the one-entry prefix has maximum A[0]. In each iteration, comparing the next entry either keeps the old maximum or replaces it with the larger new entry. On exit i = n, the entire list is covered. The measure n − i proves termination.

Initialising best to zero would fail on an all-negative list. The initial value must represent an actual processed prefix, not a convenient guess.

### Guided practice

- **16.G2:** Trace this maximum algorithm on [−8, −3, −10]. Explain why initialising best to zero would give a wrong result.

## 16.4 Euclid as an invariant-based algorithm

For nonnegative integers a,b not both zero:

```text
x = a
y = b
while y != 0:
    r = x mod y
    x = y
    y = r
return x
```

The remainder operation is used only with y > 0. The assignments use the saved remainder r.

Invariant: x,y are nonnegative, not both zero, and

\[
\gcd(x,y)=\gcd(a,b).
\]

Chapter 10 proved the preservation step \(\gcd(x,y)=\gcd(y,r)\). At exit y = 0, the invariant implies x > 0 and \(\gcd(x,0)=x\), so the returned value is the requested gcd.

While the loop runs, the next y is a nonnegative remainder strictly smaller than its previous positive value. This proves termination.

An invariant alone would not establish that the loop ever exits; the decreasing remainder does.

## 16.5 Graph exploration: a frontier of unfinished work

To discover vertices reachable from a starting vertex:

1. Mark the start discovered and place it in a work collection.
2. While that collection is nonempty, remove a vertex.
3. For each undiscovered neighbour, mark it immediately and add it.

An unweighted graph explored using a first-in, first-out **queue** gives breadth-first search. A queue removes the oldest pending entry. A stack instead removes the newest.

:::figure graph-frontier
From S, the first layer is A and B, then C and D. A queue explores in nondecreasing distance layers.
:::

Why does the discovery procedure terminate on a finite graph? Marking on insertion adds each vertex at most once, so only finitely many removals and neighbour scans occur.

Why are discovered vertices reachable? Initially the start is reachable; each new discovery has an edge from a reachable vertex.

Why is every reachable vertex eventually discovered? If a reachable vertex were missed, take a path to it and the first undiscovered vertex on that path. Its predecessor was discovered and eventually processed, which would discover it—a contradiction.

The shortest-distance property of breadth-first search needs the queue's layer order. Reachability alone does not prove that an arbitrary exploration returns shortest paths.

## 16.6 Testing supports—but does not replace—the argument

Useful tests include:

- Empty and one-element inputs, when allowed.
- Boundary values and negative numbers.
- Repeated values and ties.
- Inputs satisfying the precondition and deliberately violating it.
- Cases targeting a suspected broken invariant.

Testing a finite sample does not prove an infinite-domain claim. Exhaustive testing can establish a finite specification if all allowed cases are covered and the checking machinery is trustworthy.

Proofs can have mistaken models or gaps; programs can implement a different algorithm from the one proved. Combining proofs, tests, and code review is stronger than treating any one method as infallible.

## 16.7 A reusable problem-solving workflow

1. **Define:** specify the objects, domains, and requested conclusion.
2. **Explore:** calculate small examples and boundary cases.
3. **Conjecture:** state a claim precise enough to refute.
4. **Choose structure:** use cases, induction, a bijection, a graph, or an invariant.
5. **Justify:** establish every needed direction and condition.
6. **Check:** challenge the reasoning and compare against tests.
7. **Communicate:** explain why the result answers the original question.

Exploration and proof are collaborators. Exploration discovers patterns; proof establishes their reach and limits.

## Chapter summary

A specification defines success. Invariants connect intermediate states to that goal; exit conditions yield postconditions; decreasing measures establish termination. Match the proof's arithmetic and data assumptions to the implementation.

## Independent exercises

### A. Fluency

- **16.01:** What value does the sum algorithm return on []?
- **16.02:** What value does it return on [2,5,−3]?
- **16.03:** In a prefix sum loop with n = 8 and i = 3, what is the decreasing measure n − i?
- **16.04:** What maximum is returned for [−5,−2,−9]?
- **16.05:** What precondition is needed by the stated maximum algorithm concerning list length?
- **16.06:** At summation-loop exit, which equality follows from i ≤ n and not i < n?

### B. Understanding

- **16.07:** Distinguish partial and total correctness.
- **16.08:** What are initialisation, maintenance, and exit reasoning used to establish?
- **16.09:** Why must machine overflow be considered separately from an exact-integer proof?

### C. Error analysis

- **16.10:** A maximum algorithm starts best = 0. Give an allowed nonempty list making it wrong.
- **16.11:** A faulty summation loop starts i = 0, s = 0, but its body does nothing. The prefix invariant stays true. Which correctness obligation fails on a nonempty input?

### D. Applications

- **16.12:** State a prefix invariant for counting positive entries in a list.
- **16.13:** For Euclid starting at (48,18), list its successive (x,y) states through termination.
- **16.14:** Why should graph discovery mark a vertex when adding it, rather than allowing unlimited repeated additions?

### E. Transfer and review

- **16.15:** A loop starts i = 0 and increments i by 1 while i < n. Give a termination measure and explain why it works.
- **16.16:** Does a correct reachability exploration automatically establish shortest path lengths? Explain.
- **16.17:** What does a violated precondition mean for the promised postcondition?
- **16.18:** Give three distinct kinds of boundary tests for a maximum-list implementation.
- **16.19:** Explain why an invariant must be strong enough, together with exit, to establish the desired postcondition.

### F. Optional challenge

- **16.20:** Modify summation into a loop returning the number of positive entries. State its precondition, invariant, exit argument, and termination measure.

<!-- SOLUTIONS -->

**16.R1** An invariant stays true; a nonnegative integer measure strictly decreases while the loop continues and proves termination.

**16.R2** A case meeting the premise and failing the conclusion.

**16.R3** \(\boxed0\), so adding an empty collection changes no total.

**16.G1** States are \(\boxed{(0,0),(1,3),(2,2),(3,6)}\). Each s equals the sum of the first i entries. The final result is 6.

**16.G2** Before tests: (i,best) = (1,−8), (2,−3), (3,−3). Result −3. Starting at zero would keep zero, which is not the maximum and is not even a list entry.

**16.01** \(\boxed0\).

**16.02** \(\boxed4\).

**16.03** \(\boxed5\).

**16.04** \(\boxed{-2}\).

**16.05** \(\boxed{n\ge1}\).

**16.06** \(\boxed{i=n}\).

**16.07** Partial correctness guarantees the result if execution stops under the precondition. Total correctness also guarantees stopping.

**16.08** They establish that the invariant starts true, remains true at every loop test, and yields the required result on exit.

**16.09** Fixed-width arithmetic can wrap or fail, invalidating algebraic steps that hold for mathematical integers.

**16.10** For example, \(\boxed{[-4,-2]}\). Zero remains stored but the correct maximum is −2.

**16.11** **Termination** fails: i remains zero and i < n stays true. The preserved empty-prefix invariant does not guarantee progress.

**16.12** \(0\le i\le n\), and count equals the number of j with \(0\le j<i\) and A[j] > 0.

**16.13** \(\boxed{(48,18),(18,12),(12,6),(6,0)}\).

**16.14** Immediate marking prevents multiple paths or cycles from endlessly scheduling the same vertex. It supports the bound of one insertion per vertex.

**16.15** n − i is initially nonnegative and decreases by one each iteration; it cannot decrease strictly forever in the nonnegative integers.

**16.16** **No.** Discovery proves existence of a route. Shortest-distance claims require additional structure, such as the queue-layer property of breadth-first search.

**16.17** The specification makes no guarantee for that input unless behaviour outside the precondition is separately specified.

**16.18** A one-element list; an all-negative list; a list with tied maxima. An empty list should also be tested for the implementation's specified rejection or special handling.

**16.19** Preserving a weak fact such as i ≥ 0 may be true without saying anything about the returned sum. The invariant must relate the computed state to the requested result.

**16.20** For a finite list of ordered numbers, initialise count = 0 and i = 0. While i < n, increment count if A[i] > 0, then increment i. Invariant: \(0\le i\le n\) and count is the number of positive entries in the first i positions. It holds for the empty prefix; processing the next entry updates the count exactly when needed. At exit i = n, the count covers the whole list. The measure n − i proves termination.
