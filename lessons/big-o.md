---
questions: bigo-single-loop, bigo-nested-loops, bigo-triangular, bigo-halving-loop, bigo-n-log-n-loop, bigo-sequential, bigo-sqrt, bigo-two-vars, bigo-halving-sum, fc-big-o
---
# Big-O Notation

Big-O describes how the work your code does grows as the input grows, ignoring constants. It is the yardstick for every other topic.

## The idea
Don't time the code. Count how the number of basic steps scales with `n`. If doubling `n` doubles the work, it is O(n). If doubling `n` quadruples it, it is O(n²). If doubling `n` adds just one step, it is O(log n).

Constants and smaller terms drop: `3n² + 10n + 7` is O(n²), because for large `n` only the n² part matters.

## Walkthrough
```text
n = 8
single loop:        8 steps          O(n)
two nested loops:   8 x 8 = 64       O(n²)
halve until 1:      8 -> 4 -> 2 -> 1 O(log n), 3 halvings
loop of halvings:   8 x 3 = 24       O(n log n)
```

## Three rules that answer most questions
1. Loops one after another **add**: O(n) then O(n) is still O(n).
2. Loops inside each other **multiply**: n times m is O(n·m).
3. A loop that halves or doubles its counter is **logarithmic**.

```python
def count_halvings(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps

assert count_halvings(8) == 3
assert count_halvings(1024) == 10   # 128x more input, only 7 more steps
```

## Cost
Order from fast to slow: O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), O(n!). As a rough guide, for n = 100,000 anything up to O(n log n) is comfortable and O(n²) is usually too slow.

## Watch out for
- Hidden loops: `x in some_list`, slicing, and `list.pop(0)` are each O(n).
- A nested loop is not automatically O(n²). If the inner work shrinks geometrically, it can sum to O(n).
- State **space** complexity too: extra memory you allocate, including the recursion stack.

## Connections
- [[recursion]]: counting work when a function calls itself.
- [[arrays-hashing]]: the first place you trade memory to lower Big-O.
