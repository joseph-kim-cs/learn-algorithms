---
builds_on: dp-choices, sorting
questions: fc-jump-game, mcq-greedy-proof, fill-jump-game, fill-jump-game-2, mcq-greedy-meaning, mcq-greedy-meetings, mcq-stock-once, mcq-jump-stuck, mcq-gas-station, mcq-greedy-fails
---
# Greedy Algorithms

Make the best-looking choice now and never revisit it. Fast and simple, but only correct for some problems.

## The idea
A greedy choice is safe when picking it can never make the final result worse. Argue it with an **exchange**: take any optimal solution, swap in the greedy choice, and show it is still just as good. If you can't, look for a counterexample and reach for DP.

## Walkthrough
Jump Game: each value is the furthest you can jump from that spot.
```text
index      0  1  2  3  4
nums       2  3  1  1  4
farthest   2  4  4  4  8    every index is within reach: True

nums       3  2  1  0  4
farthest   3  3  3  3       index 4 > 3: stuck, False
```

## Template
```python
def can_jump(nums):
    farthest = 0
    for i, step in enumerate(nums):
        if i > farthest:                # cannot even get here
            return False
        farthest = max(farthest, i + step)
    return True

assert can_jump([2, 3, 1, 1, 4])
assert not can_jump([3, 2, 1, 0, 4])
```

## Cost
Usually O(n), or O(n log n) when sorting comes first.

## Spot it when
- Scheduling, "minimum number of...", where one obvious ordering exists.

## Watch out for
- Greedy fails for coins `{1, 3, 4}` making 6. A plausible rule is not a proof.
- The hard part is choosing **what** to be greedy about.

## Connections
- [[dp-choices]]: the fallback when greedy is wrong.
- [[intervals]]: the classic greedy setting.
- [[shortest-paths]]: Dijkstra is greedy and provably right for non-negative weights.
