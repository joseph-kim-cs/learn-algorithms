---
builds_on: graph-dfs
questions: mcq-union-find-cost, mcq-kruskal, fc-union-find, fill-union-find, fill-union-find-2, mcq-uf-find, mcq-uf-cycle, mcq-uf-count, mcq-uf-compression, mcq-uf-fit
---
# Union-Find

A structure that answers "are these two connected?" while connections keep being added.

## The idea
Put each group in a little tree whose root is the group's representative. Two items are connected if they reach the same root. Joining two groups just points one root at the other.

Two optimizations keep the trees flat: **path compression** (point nodes straight at the root when you pass through) and **union by size** (hang the smaller tree under the larger).

## Walkthrough
```text
items 0 1 2 3, each its own root
union(0,1)   groups {0,1} {2} {3}
union(2,3)   groups {0,1} {2,3}
union(1,3)   groups {0,1,2,3}
union(0,2)   already connected -> this edge would form a cycle
```

## Template
```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # compress
            x = self.parent[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True

uf = UnionFind(4)
assert uf.union(0, 1) and uf.union(2, 3) and uf.union(1, 3)
assert not uf.union(0, 2)
```

**Kruskal's minimum spanning tree** sorts edges by weight and keeps each one whose `union` succeeds.

## Cost
Nearly O(1) per operation. Kruskal is O(E log E) because of sorting.

## Spot it when
- Connectivity that grows over time, redundant connections, merging accounts.

## Watch out for
- Compare `find(a)` with `find(b)`, never `parent[a]` with `parent[b]`.
- It cannot easily remove connections.

## Connections
- [[graph-dfs]]: answers connectivity for a fixed graph.
- [[greedy]]: Kruskal is a greedy algorithm.
