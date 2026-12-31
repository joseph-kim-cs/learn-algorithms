---
builds_on: recursion, arrays-hashing
questions: mcq-memo-topdown, mcq-kadane, fc-climbing-stairs, fc-house-robber, fc-kadane-card, fill-house-robber, fill-kadane, mcq-dp-properties, mcq-stairs-value, mcq-dp-rolling
---
# Dynamic Programming Basics

Solve each subproblem once, remember the answer, and build bigger answers from it.

## The idea
DP applies when a problem breaks into smaller problems that **repeat**. Work through four questions:

1. What does one state mean, in a sentence?
2. How does it follow from smaller states?
3. What are the smallest states?
4. In what order must they be computed?

## Walkthrough
House Robber: you can't rob two neighbors. Let `best(i)` be the most you can take from the first `i` houses.
```text
houses     2   7   9   3   1
skip it    0   2   7  11  11     (best so far)
rob it     2   7  11  10  12     (house + best from two back)
best       2   7  11  11  12
```

## Template
Start with the recursion and cache it (top-down):
```python
from functools import lru_cache

def climb(n):                     # 1 or 2 steps at a time
    @lru_cache(maxsize=None)
    def ways(i):
        return 1 if i <= 1 else ways(i - 1) + ways(i - 2)
    return ways(n)

assert climb(5) == 8
```

Then, if you only need recent states, keep just those (bottom-up):
```python
def rob(nums):
    two_back = one_back = 0
    for x in nums:
        two_back, one_back = one_back, max(one_back, two_back + x)
    return one_back

assert rob([2, 7, 9, 3, 1]) == 12
assert rob([]) == 0
```

## Cost
(Number of states) x (work per state). Both examples are O(n) time, and the rolling version is O(1) space.

## Spot it when
- "How many ways", "maximum / minimum", where each choice affects later choices.

## Watch out for
- If you can't state what `dp[i]` means in one sentence, don't write code yet.

## Connections
- [[recursion]]: DP is recursion that remembers.
- [[dp-choices]]: several options per state.
- [[greedy]]: when you can skip the table entirely.
