# 15. Algorithms, Growth, and Efficiency

**Starting point:** Functions, logarithms, counting, and recurrences.

**Destination:** Specify input size and an operation model, compare growth rates, and interpret asymptotic bounds without confusing them with stopwatch predictions.

## Readiness check

- **15.R1:** Evaluate \(1+2+\cdots+5\).
- **15.R2:** Solve \(2^k=32\).
- **15.R3:** How many ordered pairs does a set of n elements have, allowing repeated entries?

Review counting, logarithms, or Chapter 14 if needed.

## 15.1 An algorithm is a precise procedure

An **algorithm** gives unambiguous steps for solving a specified class of problems. To evaluate one, ask:

- What inputs are allowed?
- What result must it return?
- Why does it stop and give that result?
- How much work and memory does it need?

This chapter concentrates on resources. Chapter 16 addresses correctness.

The **input size** must be defined. For a list it is often the number n of entries. For an integer it may be its number of binary digits, not its numerical value.

We also need a **cost model**. Counting list comparisons as constant-cost operations is useful when entries are fixed-size numbers. Comparing arbitrarily long strings or multiplying huge integers may require a different model.

## 15.2 Count operations before classifying growth

### Worked example: linear search

To find a target in a list, inspect entries from the beginning until a match appears or the list ends.

For n entries:

- First-entry match: one equality comparison.
- Last-entry match or absent target: n comparisons.
- Empty list: zero comparisons.

The worst-case count is n. An average-case statement needs a probability model for target location and absence. “About half” is not justified without assumptions.

### Worked example: all unordered pairs

To compare every pair of distinct entries once:

```text
for i = 0, ..., n-1:
    for j = i+1, ..., n-1:
        compare entries i and j
```

Here indices start at zero. The comparison count is

\[
(n-1)+(n-2)+\cdots+1=\frac{n(n-1)}2.
\]

The inner loop does not always run n times. Nested loops are not automatically quadratic: their ranges and dependencies determine the count.

### Guided practice

- **15.G1:** One loop runs n times and a second, separate loop runs n times. How many unit-cost actions occur? How would nesting those full loops change the count?

## 15.3 Big O is an eventual upper bound

For nonnegative functions, \(f(n)\in O(g(n))\) means there exist constants C > 0 and \(n_0\) such that

\[
f(n)\le Cg(n)\qquad\text{for every integer }n\ge n_0.
\]

We often write \(f(n)=O(g(n))\), but this is conventional bound notation, not ordinary equality between two numbers.

### Worked example: \(3n+7\in O(n)\)

For n ≥ 1, \(3n+7\le10n\). Choose C = 10 and \(n_0=1\).

Likewise \(n(n-1)/2\in O(n^2)\). Constants and lower-order terms do not change the eventual growth class.

An upper bound need not be tight: n is also O(n²). Therefore “the algorithm is O(n²)” alone does not establish that it genuinely requires quadratic work.

**Big Omega**, \(\Omega(g(n))\), gives an eventual constant-multiple lower bound. **Big Theta**, \(\Theta(g(n))\), gives both upper and lower bounds.

For n ≥ 2,

\[
\frac{n^2}{4}\le\frac{n(n-1)}2\le\frac{n^2}{2},
\]

so the pair-comparison count is \(\Theta(n^2)\).

## 15.4 Halving produces logarithms

**Binary search** requires a sorted list and an order compatible with its comparisons. Inspect the middle entry; if it is not the target, discard the half that cannot contain the target.

After k halvings, a surviving interval has size at most approximately \(n/2^k\). Reaching constant size requires k proportional to \(\log_2 n\). A standard implementation therefore uses O(log n) iterations for n ≥ 2, or O(log(n + 1)) when including tiny inputs.

:::figure search-halving
Each comparison discards a large part of the candidate interval. For an eight-entry list, repeated halving leaves intervals of size at most 4, 2, and 1.
:::

This explains the growth, not an exact comparison count for every implementation. Rounding, equality tests, and boundary handling affect constants.

Sortedness matters. Binary search on an unsorted list can discard the target. If sorting is needed for one search, its cost must be included; if many searches reuse an already sorted structure, the tradeoff changes.

### Guided practice

- **15.G2:** How many exact halvings reduce 1,024 candidates to one? How many sequential inspections might an absent-target linear search need?

## 15.5 Growth families and practical scale

Common bounds include constant, logarithmic, linear, \(n\log n\), quadratic, and exponential growth.

| n | n | n² | \(2^n\) |
|---|---|---|---|
| 5 | 5 | 25 | 32 |
| 10 | 10 | 100 | 1,024 |
| 20 | 20 | 400 | 1,048,576 |

:::figure growth-counts
Doubling n doubles a linear count and quadruples a quadratic count. An exponential count can grow much faster still.
:::

Exponential exhaustive search may still be reasonable for small n. A better growth class may still lose at small sizes because of constants, memory access, or implementation overhead.

Logarithm bases greater than 1 differ by constant factors, so their asymptotic classes agree. This does not permit replacing \(\log n\) with n or ignoring an exponential base.

## 15.6 Space and representation matter

An algorithm may use O(n) extra memory to store results or O(1) extra memory for a fixed number of machine-word variables. These claims must state what is being counted.

Memoised Fibonacci evaluation uses O(n) recurrence additions, but its numbers grow in bit length. Calling the full arbitrary-precision computation “linear time” without naming the unit-cost arithmetic model hides that cost.

Similarly, trial division through \(\sqrt N\) is not polynomial in the bit length of N merely because its bound looks like a square root. A b-bit number can be nearly \(2^b\).

Asymptotic analysis helps compare scalable behaviour. Measurements help assess a concrete implementation. Neither replaces the other.

## Chapter summary

Define input size, counted operation, and case. Derive counts from actual loop ranges. Big O gives upper bounds; Theta identifies tight growth. Correctness prerequisites, data representation, and setup work remain part of a responsible comparison.

## Independent exercises

### A. Fluency

- **15.01:** Count actions in a loop executing n times.
- **15.02:** Count actions in two nested loops each executing n times.
- **15.03:** Count unordered distinct pairs for n = 8.
- **15.04:** How many halvings take 64 to 1?
- **15.05:** Give a tight growth class for \(7n+2\).
- **15.06:** Give a tight growth class for \(n^2+3n\).

### B. Understanding

- **15.07:** Why must an average search cost specify a probability model?
- **15.08:** Why can a linear function also have a quadratic upper bound?
- **15.09:** Why does binary search need sorted input?

### C. Error analysis

- **15.10:** A learner calls two consecutive n-step loops quadratic. Correct the count.
- **15.11:** A learner concludes an O(n) implementation is always faster than an O(n²) implementation. Explain the missing qualifications.

### D. Applications

- **15.12:** A linear search examines an absent target in 500 entries. How many entry-equality tests?
- **15.13:** Compare all unordered pairs of 100 records. How many pairs?
- **15.14:** How many exact halvings reduce 4,096 candidates to one?

### E. Transfer and review

- **15.15:** Prove \(5n+9\in O(n)\) with explicit constants.
- **15.16:** Prove \(n^2+n\in\Theta(n^2)\) for n ≥ 1.
- **15.17:** A loop executes i actions at stage i, for i = 1,…,n. Find its total.
- **15.18:** What setup cost might be hidden when comparing binary search with linear search on an initially unsorted list?
- **15.19:** Why can counting huge-integer additions differ from counting bit operations?

### F. Optional challenge

- **15.20:** Prove \(n^2\notin O(n)\) directly from the definition.

<!-- SOLUTIONS -->

**15.R1** \(\boxed{15}\).

**15.R2** \(\boxed{k=5}\).

**15.R3** \(\boxed{n^2}\).

**15.G1** Separate loops take \(\boxed{2n}\) actions; fully nested loops take \(\boxed{n^2}\).

**15.G2** \(\boxed{10}\) halvings; linear search may require \(\boxed{1,024}\) inspections.

**15.01** \(\boxed n\).

**15.02** \(\boxed{n^2}\).

**15.03** \(8(7)/2=\boxed{28}\).

**15.04** \(\boxed6\).

**15.05** \(\boxed{\Theta(n)}\).

**15.06** \(\boxed{\Theta(n^2)}\).

**15.07** Expected work depends on how often each location or an absent target occurs. Different distributions give different averages.

**15.08** For n ≥ 1, \(n\le n^2\). Big O permits loose upper bounds.

**15.09** The ordering justifies discarding one half. Without it, the discarded half may contain the target.

**15.10** The count is \(n+n=\boxed{2n}\), hence linear.

**15.11** Bounds concern eventual growth, may not be tight, and omit constants. Input size, implementation, and cost model also matter.

**15.12** \(\boxed{500}\).

**15.13** \(100(99)/2=\boxed{4,950}\).

**15.14** \(\boxed{12}\), since \(4,096=2^{12}\).

**15.15** For n ≥ 1, \(5n+9\le14n\). Choose \(\boxed{C=14,n_0=1}\).

**15.16** For n ≥ 1, \(n^2\le n^2+n\le2n^2\). Constants 1 and 2 give both bounds.

**15.17** \(\boxed{n(n+1)/2}\), hence \(\Theta(n^2)\).

**15.18** Sorting, constructing an ordered data structure, or maintaining it after updates.

**15.19** An addition's cost depends on operand bit length; it is not necessarily one fixed-cost machine operation.

**15.20** If \(n^2\le Cn\) for all n ≥ \(n_0\), then n ≤ C for every positive n in that range. Choose an integer \(n>\max(C,n_0)\). This contradicts the inequality, so no such constants exist.
