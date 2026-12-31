---
builds_on: graph-bfs, heaps
questions: mcq-dijkstra-negative, mcq-prim-structure, bigo-dijkstra, bigo-floyd-warshall, fc-dijkstra, fill-dijkstra, fill-dijkstra-2, mcq-bellman-ford, mcq-dijkstra-stale, mcq-zero-one-bfs
---
# Shortest Paths (Dijkstra)

Finding the cheapest route when edges have different costs.

## The idea
Plain BFS counts steps. When steps have weights, always expand the **closest unfinished node** next, using a min-heap. Because weights are not negative, nothing discovered later can offer a cheaper way to reach it, so its distance is final.

## Walkthrough
```text
A->B 4,  A->C 1,  C->B 2,  B->D 5
pop A (0): B=4, C=1
pop C (1): B improves to 3
pop B (3): D=8
pop B (4): stale entry, skip
pop D (8): done
```

## Template
```python
import heapq

def dijkstra(graph, src):
    dist = {src: 0}
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                        # stale entry
        for v, w in graph[u]:
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist

g = {"A": [("B", 4), ("C", 1)], "B": [("D", 5)], "C": [("B", 2)], "D": []}
assert dijkstra(g, "A") == {"A": 0, "B": 3, "C": 1, "D": 8}
```

## Cost
O((V + E) log V) with a binary heap.

## Picking an algorithm
- All steps cost the same: BFS.
- Non-negative weights: Dijkstra.
- Negative weights: Bellman-Ford, O(V·E).
- Every pair of nodes, small graph: Floyd-Warshall, O(V³).

## Watch out for
- Negative edges silently give wrong answers with Dijkstra.
- Put the distance first in the heap tuple.

## Connections
- [[graph-bfs]]: Dijkstra with all weights equal to 1.
- [[heaps]]: supplies the closest node.
- [[greedy]]: each pop commits to a choice.
