---
builds_on: tree-traversal, big-o
questions: mcq-heap-array, mcq-topk-stream, bigo-heapify, bigo-heap-pushes, fc-kth-largest, fc-top-k-frequent, fill-kth-largest, mcq-heap-property, mcq-heap-max-python, mcq-merge-k-cost
---
# Heaps and Priority Queues

A heap always hands you the smallest item quickly, even while new items keep arriving.

## The idea
It is a tree kept in an array with one rule: each parent is no larger than its children. So the minimum sits at the top. The rest is only partly ordered, which is why updates are cheap.

The children of index `i` are at `2i+1` and `2i+2`.

## Walkthrough
Keep the 2 largest of `5, 1, 9, 3` in a min-heap of size 2:
```text
push 5        [5]
push 1        [1,5]
push 9        [1,5,9] -> too big, pop 1 -> [5,9]
push 3        [3,9,5] -> too big, pop 3 -> [5,9]
top = 5 = the 2nd largest
```

## Template
```python
import heapq

def kth_largest(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)       # drop the smallest
    return heap[0]

assert kth_largest([5, 1, 9, 3], 2) == 5

# Python only has a min-heap; negate values for a max-heap
h = [-x for x in [2, 7, 4]]
heapq.heapify(h)
assert -heapq.heappop(h) == 7
```

## Cost
Peek O(1). Push and pop O(log n). `heapify` on a whole list is O(n). Keeping the top `k` of `n` items is O(n log k).

## Spot it when
- "K largest / smallest / closest / most frequent".
- "Repeatedly take the cheapest next thing".

## Watch out for
- For the k **largest**, use a **min**-heap, so the one to evict is on top.
- A heap cannot search for an arbitrary value quickly.

## Connections
- [[tree-traversal]]: a heap is a complete binary tree.
- [[shortest-paths]]: Dijkstra is driven by a heap.
- [[greedy]]: heaps supply the best next choice.
