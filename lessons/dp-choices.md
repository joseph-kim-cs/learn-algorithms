---
builds_on: dp-basics
questions: mcq-coin-change-greedy, mcq-lis-optimal, fc-coin-change, fill-coin-change, fill-coin-change-2, mcq-knapsack-direction, mcq-coin-impossible, mcq-coin-init, mcq-knapsack-greedy, mcq-knapsack-cost
---
# DP with Choices (Coin Change)

When each state has several possible last moves, try them all and keep the best.

## The idea
Ask: "what was the **last** choice?" For making an amount from coins, the last coin was one of your coins `c`, and before it you had made `amount - c` as cheaply as possible.

## Walkthrough
Coins `{1, 3, 4}`, amount 6:
```text
amount   0  1  2  3  4  5  6
coins    0  1  2  1  1  2  2    <- 6 = 3 + 3
greedy would take 4 + 1 + 1 = 3 coins
```

## Template
```python
def coin_change(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount          # dp[a] = fewest coins for a
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != INF else -1

assert coin_change([1, 3, 4], 6) == 2
assert coin_change([2], 3) == -1
```

**Longest Increasing Subsequence** follows the same shape: the best chain ending at `i` extends the best smaller chain before it.
```python
def lis(nums):
    best = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                best[i] = max(best[i], best[j] + 1)
    return max(best, default=0)

assert lis([10, 9, 2, 5, 3, 7, 18]) == 4
```

## Cost
Coin change: O(amount x coins). The LIS above is O(n²); a binary search version is O(n log n).

## Spot it when
- "Fewest / most items to reach a target", knapsack, partitioning.

## Watch out for
- Represent impossible states with infinity, and convert at the end.
- When counting combinations, loop over coins on the outside.

## Connections
- [[dp-basics]]: the four questions.
- [[binary-search]]: the trick behind fast LIS.
- [[dp-2d]]: when one index is not enough.
