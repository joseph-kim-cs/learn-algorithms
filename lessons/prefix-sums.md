---
builds_on: arrays-hashing
questions: mcq-prefix-sum, fc-prefix-pivot, fc-subarray-sum-k, fc-product-except-self, fill-product-except-self, fill-product-except-self-2, mcq-prefix-formula, mcq-prefix-seed, mcq-prefix-updates, mcq-prefix-2d
---
# Prefix Sums

Precompute running totals once, and the sum of any range becomes a single subtraction.

## The idea
Let `prefix[i]` be the sum of the first `i` items. Then the sum of items `l` through `r` is `prefix[r+1] - prefix[l]`: everything up to `r`, minus everything before `l`.

It is like a car's odometer. The distance of one leg is the reading at the end minus the reading at the start.

## Walkthrough
```text
nums     =    3   1   4   2
prefix   =  0   3   4   8  10
sum of nums[1..2] = prefix[3] - prefix[1] = 8 - 3 = 5
```

## Template
Counting subarrays that add up to `k`, including with negative numbers:
```python
def subarrays_with_sum(nums, k):
    seen = {0: 1}           # running total -> how often it occurred
    total = count = 0
    for x in nums:
        total += x
        count += seen.get(total - k, 0)   # earlier starts that work
        seen[total] = seen.get(total, 0) + 1
    return count

assert subarrays_with_sum([1, 1, 1], 2) == 2
assert subarrays_with_sum([1, -1, 1], 1) == 3
```

The same idea works with products, or from both directions at once:
```python
def product_except_self(nums):
    res, left = [1] * len(nums), 1
    for i, x in enumerate(nums):
        res[i] = left
        left *= x
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        res[i] *= right
        right *= nums[i]
    return res

assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
```

## Cost
O(n) to build, then O(1) per range query.

## Spot it when
- Many range-sum questions on data that does not change.
- "Count subarrays whose sum equals..."

## Watch out for
- Start with a `0` (or `{0: 1}`) so ranges beginning at index 0 are counted.

## Connections
- [[arrays-hashing]]: the map of earlier totals.
- [[sliding-window]]: simpler, but needs all-positive numbers for sum targets.
- [[dp-basics]]: both reuse earlier results to build later ones.
