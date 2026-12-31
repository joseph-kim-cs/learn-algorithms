---
builds_on: recursion, stacks
questions: mcq-backtracking-pattern, bigo-subsets, bigo-permutations, fc-subsets, fc-permutations, fc-word-search, fill-subsets, fill-subsets-2, mcq-prune, mcq-backtrack-copy
---
# Backtracking

A systematic way to try every possibility: make a choice, explore what follows, undo the choice, try the next.

## The idea
Picture a decision tree. Each level decides one more thing. You walk it depth first with one shared `path`, which is why undoing matters: the next branch needs a clean state.

```text
choose -> explore -> un-choose
```

## Walkthrough
All subsets of `[1, 2, 3]`:
```text
[]
├─ [1]
│  ├─ [1,2]
│  │  └─ [1,2,3]
│  └─ [1,3]
├─ [2]
│  └─ [2,3]
└─ [3]
```

## Template
```python
def subsets(nums):
    res, path = [], []

    def explore(start):
        res.append(path[:])              # record a copy
        for i in range(start, len(nums)):
            path.append(nums[i])         # choose
            explore(i + 1)               # explore
            path.pop()                   # un-choose

    explore(0)
    return res

assert subsets([1, 2, 3]) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
```

For permutations order matters, so loop over everything not yet used:
```python
def permutations(nums):
    res = []

    def explore(path, left):
        if not left:
            res.append(path)
        for i, x in enumerate(left):
            explore(path + [x], left[:i] + left[i + 1:])

    explore([], nums)
    return res

assert len(permutations([1, 2, 3])) == 6
```

## Cost
Exponential: there are 2ⁿ subsets and n! permutations. Use it when `n` is small, and **prune** branches that cannot succeed.

## Spot it when
- "Return all...", combinations, puzzles, N-Queens, Sudoku.

## Watch out for
- Appending `path` instead of `path[:]` leaves every result pointing at the same list.

## Connections
- [[recursion]]: the engine.
- [[graph-dfs]]: backtracking is DFS over a tree of choices.
- [[dp-basics]]: if branches repeat the same work, cache instead.
