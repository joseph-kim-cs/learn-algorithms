---
builds_on: two-pointers, arrays-hashing
questions: mcq-sliding-window-use, fc-fixed-window, fc-longest-substring, fc-max-ones-k, fill-longest-substring, fill-fixed-window, fill-fixed-window-2, mcq-window-shrink, mcq-window-negatives, mcq-window-cost
---
# Sliding Window

A sliding window looks at a contiguous stretch of an array or string and updates it as it moves, instead of recomputing each stretch from scratch.

## The idea
Neighboring windows overlap almost completely. When the window moves, only one item enters and one leaves, so update your running information by just those two.

- **Fixed size**: add the new item, remove the old one.
- **Variable size**: grow on the right; while the window breaks the rule, shrink from the left.

## Walkthrough
Longest substring without repeats in `"abcab"`:
```text
right=0 a   window "a"    best 1
right=1 b   window "ab"   best 2
right=2 c   window "abc"  best 3
right=3 a   a repeats, left jumps past the first a -> "bca"
right=4 b   b repeats, left jumps again           -> "cab"
```

## Template
```python
def longest_unique(s):
    last = {}                               # char -> last index
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left: # repeat inside window
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

assert longest_unique("abcab") == 3
assert longest_unique("abba") == 2
```

## Cost
`left` and `right` each move at most `n` times, so O(n), even when there is an inner `while` loop.

## Spot it when
- The question says **contiguous** subarray or substring.
- It asks for the longest, shortest or best one that satisfies a condition.

## Watch out for
- The window size is `right - left + 1`.
- Shrinking only works if adding items can only push you further from valid. With negative numbers and a target sum, use prefix sums instead.

## Connections
- [[two-pointers]]: the window edges are the two pointers.
- [[arrays-hashing]]: a map or set tracks what is inside the window.
- [[prefix-sums]]: the tool for when the window rule is not monotonic.
