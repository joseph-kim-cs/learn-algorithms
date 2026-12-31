---
builds_on: big-o
questions: fc-two-sum, fc-group-anagrams, fill-two-sum, mcq-hash-worst, bigo-hash-loop, bigo-dynamic-array, bigo-string-concat, mcq-contains-duplicate, mcq-anagram-check, mcq-list-as-key
---
# Arrays and Hashing

A hash map remembers what you have already seen and finds it again in O(1) on average. It is the most common way to turn an O(n²) solution into O(n).

## The idea
An **array** gives instant access by position, but finding a *value* means scanning. A **hash map** (`dict`) or **hash set** (`set`) gives instant access by value: it computes a number from the key and jumps straight to that slot.

So when you catch yourself writing an inner loop that searches for something, ask: could I have stored it in a map on the way past?

## Walkthrough
Two Sum with `nums = [2, 7, 11, 15]` and `target = 9`:
```text
i=0  x=2  need 7  seen={}        not found, store 2 -> 0
i=1  x=7  need 2  seen={2: 0}    found! answer [0, 1]
```

## Template
```python
def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:      # look before storing
            return [seen[target - x], i]
        seen[x] = i
    return []

assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 3], 6) == [0, 1]
```

Grouping is the other classic use: pick a key that is the same for items that belong together.
```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())

assert group_anagrams(["eat", "tea", "tan"]) == [["eat", "tea"], ["tan"]]
```

## Cost
Lookup, insert and delete are O(1) on average and O(n) in the worst case (many collisions). The price is O(n) extra memory.

## Spot it when
- "Have I seen this before?", "find a pair", "count occurrences", "group by".

## Watch out for
- Lists cannot be keys. Use a tuple or a string.
- Inserting before checking can pair an element with itself.

## Connections
- [[big-o]]: why O(1) lookup changes the total.
- [[two-pointers]]: the O(1)-memory alternative when the data is sorted.
- [[prefix-sums]]: a hash map of running totals solves subarray problems.
