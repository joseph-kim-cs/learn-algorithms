---
builds_on: graph-bfs, graph-dfs
questions: mcq-toposort-dag, fc-course-schedule, fill-course-schedule, fill-course-schedule-3, fill-course-schedule-2, mcq-topo-start, mcq-topo-cycle, mcq-topo-valid, mcq-topo-unique, mcq-topo-cost
---
# Topological Sort

Ordering tasks so that every task comes after the things it depends on.

## The idea
Draw an arrow from each prerequisite to what it unlocks. Any task with no arrows pointing into it is ready now. Do it, erase its arrows, and see what became ready. This is **Kahn's algorithm**.

The count of arrows pointing into a node is its **in-degree**. If tasks remain but none has in-degree 0, they are waiting on each other: there is a cycle and no valid order exists.

## Walkthrough
```text
A -> B -> D
A -> C -> D
in-degree: A=0 B=1 C=1 D=2
take A  -> B=0 C=0
take B  -> D=1
take C  -> D=0
take D      order: A B C D
```

## Template
```python
from collections import deque

def topo_order(n, edges):              # edge (a, b): a before b
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in edges:
        adj[a].append(b)
        indeg[b] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else None   # None: cycle

assert topo_order(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) == [0, 1, 2, 3]
assert topo_order(2, [(0, 1), (1, 0)]) is None
```

## Cost
O(V + E) time and space.

## Spot it when
- Prerequisites, build order, dependency resolution, "can all of these be finished?"

## Watch out for
- Get the arrow direction right: prerequisite points to dependent.
- Several valid orders may exist.

## Connections
- [[graph-bfs]]: Kahn's algorithm is a BFS over ready tasks.
- [[graph-dfs]]: the alternative uses post-order and cycle states.
- [[dp-basics]]: DP evaluates subproblems in a topological order.
