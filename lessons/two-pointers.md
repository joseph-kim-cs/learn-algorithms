---
builds_on: arrays-hashing
questions: mcq-two-pointer-sorted, fc-move-zeroes, fc-is-subsequence, fc-container-water, fc-three-sum, fill-container-water, fill-container-water-2, mcq-palindrome-pointers, mcq-pair-sum-move, mcq-dedupe-sorted
---
# Two Pointers

Two indices that move through data in a coordinated way can rule out many candidates at once, often using no extra memory.

## The idea
There are two common shapes:

- **Opposite ends**: start at both ends of sorted data and walk inward.
- **Same direction**: a *read* pointer scans everything while a *write* pointer marks where the next kept item goes.

The opposite-ends version works because sorting tells you which pointer to move. If the sum is too small, only moving the left pointer can make it bigger.

## Walkthrough
Find two numbers summing to 10 in `[1, 3, 4, 6, 9]`:
```text
l=1 r=9  sum=10  found
Now target 7:
l=1 r=9  sum=10  too big   -> move r left
l=1 r=6  sum=7   found
```

## Template
```python
def pair_in_sorted(nums, target):
    l, r = 0, len(nums) - 1
    while l < r:
        s = nums[l] + nums[r]
        if s == target:
            return (l, r)
        if s < target:
            l += 1          # need something bigger
        else:
            r -= 1          # need something smaller
    return None

def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums

assert pair_in_sorted([1, 3, 4, 6, 9], 7) == (0, 3)
assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
```

## Cost
Each pointer only moves forward, so O(n) time and O(1) extra space. If you must sort first, the total is O(n log n).

## Spot it when
- The input is sorted, or you are asked to work **in place**.
- You need pairs or triples that meet a condition.

## Watch out for
- Use `l < r`, not `l <= r`, when the two must be different elements.
- In 3Sum, skip repeated values or you will return duplicate triples.

## Connections
- [[arrays-hashing]]: the other way to find pairs, when data is unsorted.
- [[sliding-window]]: two same-direction pointers that bound a window.
- [[linked-lists]]: fast and slow pointers.
