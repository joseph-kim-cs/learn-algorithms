---
builds_on: big-o
questions: mcq-bit-trick, fc-single-number, fc-counting-bits, fill-count-bits, fill-count-bits-2, mcq-and-one, mcq-shift-value, mcq-xor-identities, mcq-power-of-two, mcq-bit-test
---
# Bit Manipulation

Working directly with the 0s and 1s of a number. A few tricks solve a whole family of problems.

## The idea
The operators: `&` (both), `|` (either), `^` (different), `<<` and `>>` (shift left or right).

The key fact about XOR: `a ^ a == 0` and `a ^ 0 == a`. Pairs cancel out, in any order.

## Walkthrough
```text
n          = 12 = 1100
n - 1      = 11 = 1011
n & (n-1)  =  8 = 1000   (lowest 1 bit removed)

single number in [4, 1, 4]:
0 ^ 4 = 4,  4 ^ 1 = 5,  5 ^ 4 = 1
```

## Template
```python
def single_number(nums):
    result = 0
    for x in nums:
        result ^= x
    return result

def count_ones(n):
    count = 0
    while n:
        n &= n - 1          # drop the lowest 1
        count += 1
    return count

assert single_number([4, 1, 4]) == 1
assert count_ones(12) == 2
assert (1 << 3) == 8 and (13 >> 1) == 6 and 13 & 1 == 1
```

## Cost
Each operation is O(1) for fixed-width numbers, and these tricks use O(1) extra space.

## Spot it when
- "Appears twice except one", "without extra space", subsets as bit masks, powers of two.

## Watch out for
- In C, C++ and Java, `==` binds tighter than `&`, `^` and `|`, so `x & 1 == 0` means `x & (1 == 0)`. Add parentheses. (Python groups it the way you'd expect.)
- Python integers have no fixed width, so negative numbers behave differently than in Java or C++.

## Connections
- [[big-o]]: constant space beats a hash set here.
- [[backtracking]]: a bit mask can represent which items are used.
- [[dp-basics]]: counting bits reuses smaller answers.
