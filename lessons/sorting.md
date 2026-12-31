---
builds_on: recursion, big-o
questions: mcq-stable-sort, mcq-quicksort-worst, bigo-sort-then-scan, bigo-sort-in-loop, bigo-quickselect, fc-merge-sort, fill-merge-sort, fill-merge-sort-2, mcq-heapsort-space, mcq-insertion-nearly
---
# Sorting

Sorting costs O(n log n) and often makes the rest of a problem easy. Knowing how merge sort and quicksort work also teaches divide and conquer.

## The idea
- **Merge sort**: split in half, sort each half, then merge two sorted lists. All the work is in the merge.
- **Quicksort**: pick a pivot, put smaller items left and larger right, then sort each side. All the work is in the partition.

## Walkthrough
```text
split:   [5,2,4,1] -> [5,2] [4,1] -> [5][2] [4][1]
merge:   [2,5] [1,4] -> [1,2,4,5]
```

## Template
```python
def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:          # <= keeps it stable
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

assert merge_sort([5, 2, 4, 1]) == [1, 2, 4, 5]
assert merge_sort([]) == []
```

In interviews you normally call the built-in `sorted`, with a `key` if needed:
```python
people = [("bo", 30), ("al", 25), ("cy", 30)]
assert sorted(people, key=lambda p: (p[1], p[0])) == [("al", 25), ("bo", 30), ("cy", 30)]
```

## Cost
Merge sort: O(n log n) always, O(n) extra space. Quicksort: O(n log n) on average, O(n²) with bad pivots. No comparison sort can beat O(n log n) in the worst case.

## Spot it when
- Duplicates, pairs, intervals or "k closest": ask whether sorting first helps.

## Watch out for
- Sorting loses original positions. Keep `(value, index)` pairs if you need them.
- A **stable** sort keeps equal items in their original order.

## Connections
- [[recursion]]: divide and conquer.
- [[binary-search]]: needs sorted data.
- [[intervals]]: nearly every solution sorts first.
