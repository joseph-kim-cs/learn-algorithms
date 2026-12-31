---
builds_on: big-o
questions: mcq-binary-search-precondition, mcq-binary-search-answer, bigo-binary-search, fc-binary-search-template, fc-rotated-search, fc-koko, fc-find-peak, fill-binary-search, fill-koko, mcq-first-true
---
# Binary Search

Check the middle, throw away the half that cannot contain the answer, repeat. A million items take about 20 checks.

## The idea
It works whenever one test splits the search space into two clean regions: all "no" then all "yes". Sorted arrays are the obvious case, but the space can also be a range of possible **answers**, such as speeds or capacities.

## Walkthrough
Find 7 in `[1, 3, 5, 7, 9, 11]`:
```text
lo=0 hi=5  mid=2  value 5 < 7   -> lo=3
lo=3 hi=5  mid=4  value 9 > 7   -> hi=3
lo=3 hi=3  mid=3  value 7       found at index 3
```

## Template
```python
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:                 # range is inclusive
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def first_true(lo, hi, ok):         # smallest value where ok() holds
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid                # mid might be the answer
        else:
            lo = mid + 1
    return lo

assert search([1, 3, 5, 7, 9, 11], 7) == 3
assert search([1, 3], 2) == -1
assert first_true(1, 100, lambda x: x * x >= 50) == 8
```

## Cost
O(log n) checks, O(1) space. For search-on-the-answer, multiply by the cost of one check.

## Spot it when
- Sorted input, or "minimum value such that..." / "maximum value such that..."

## Watch out for
- Pick one template and keep its rules. Mixing `lo <= hi` with `hi = mid` loops forever.

## Connections
- [[big-o]]: why halving gives a logarithm.
- [[binary-search-trees]]: the same halving, built into a data structure.
- [[sorting]]: often the step that makes binary search possible.
