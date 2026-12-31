---
builds_on: big-o
questions: bigo-fib-naive, bigo-fib-memo, bigo-merge-sort, bigo-binary-recurrence, bigo-tree-recurrence, bigo-linear-recurrence, bigo-dfs-space, fc-recursion, fill-fast-power, mcq-recursion-no-base
---
# Recursion

A recursive function solves a problem by solving smaller copies of it. Trees, backtracking, DFS and dynamic programming are all built on this.

## The idea
Write two things and trust the rest:

1. **Base case**: the input small enough to answer directly.
2. **Recursive step**: how the answer for `n` follows from the answer for something smaller.

The trick is the *leap of faith*: assume the recursive call already works, and only ask how to use its result.

## Walkthrough
Computing 3 to the power 5 by halving the exponent:
```text
power(3, 5) = 3 * power(3, 2)^2
power(3, 2) =     power(3, 1)^2
power(3, 1) = 3 * power(3, 0)^2
power(3, 0) = 1                 <- base case
unwind: 1 -> 3 -> 9 -> 243
```

## Template
```python
def power(x, n):
    if n == 0:                    # base case
        return 1
    half = power(x, n // 2)       # trust the smaller call
    return half * half if n % 2 == 0 else half * half * x

assert power(3, 5) == 243
assert power(2, 10) == 1024
```

## Cost
Draw the call tree. Time is (number of calls) x (work per call). Space is the deepest chain of calls, because each waits on the stack.

- `T(n) = T(n/2) + O(1)` gives O(log n), like `power` above.
- `T(n) = 2T(n/2) + O(n)` gives O(n log n), like merge sort.
- `T(n) = T(n-1) + T(n-2)` is exponential.

## Watch out for
- A missing or unreachable base case means a stack overflow.
- Calling `power(x, n // 2)` twice instead of storing `half` turns O(log n) into O(n).
- If the same subproblem is solved again and again, cache it. That is dynamic programming.

## Connections
- [[big-o]]: the yardstick used to size the call tree.
- [[tree-traversal]]: recursion on a structure that is itself recursive.
- [[dp-basics]]: recursion plus a memory.
