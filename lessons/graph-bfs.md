---
builds_on: tree-traversal, arrays-hashing
questions: mcq-bfs-queue, mcq-shortest-path-unweighted, mcq-multi-source-bfs, mcq-deque, bigo-bfs-space, bigo-list-pop0, fc-rotting-oranges, fill-grid-bfs, mcq-bfs-mark, mcq-bfs-distance
---
# Graphs and Breadth-First Search

A graph is things (nodes) joined by connections (edges). BFS explores it in rings: everything one step away, then two, then three.

## The idea
Keep a **queue** of places to visit, first in, first out, and a **visited** set so cycles don't trap you. Because nearer nodes come out first, the first time BFS reaches a node is by the fewest steps.

A grid is also a graph: each cell is a node and its four neighbors are edges.

## Walkthrough
```text
edges: A-B, A-C, B-D, C-D, D-E
start A
ring 0: A
ring 1: B C
ring 2: D        (reached once, though two paths lead there)
ring 3: E
```

## Template
```python
from collections import deque

def distances(graph, start):
    dist = {start: 0}                  # doubles as visited
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1  # mark when you enqueue
                q.append(v)
    return dist

g = {"A": "BC", "B": "AD", "C": "AD", "D": "BCE", "E": "D"}
assert distances(g, "A") == {"A": 0, "B": 1, "C": 1, "D": 2, "E": 3}
```

**Multi-source BFS** starts the queue with several nodes at distance 0, as when many rotten oranges spread at once.

## Cost
O(V + E) time and O(V) space, for `V` nodes and `E` edges.

## Spot it when
- "Fewest moves", "shortest path" with equal step costs, "minutes until everything spreads".

## Watch out for
- Mark visited when you **add** to the queue, not when you remove, or nodes get queued twice.
- Use `deque.popleft()`; `list.pop(0)` is O(n).

## Connections
- [[tree-traversal]]: level order is BFS on a tree.
- [[graph-dfs]]: the other way to explore.
- [[shortest-paths]]: what to do when steps have different costs.
