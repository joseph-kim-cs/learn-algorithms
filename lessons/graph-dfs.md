---
builds_on: graph-bfs, recursion
questions: mcq-islands-complexity, mcq-cycle-directed, bigo-graph-traversal, fc-num-islands, fc-clone-graph, fill-num-islands, fill-num-islands-2, mcq-dfs-stack, mcq-dfs-components, mcq-dfs-undirected-cycle
---
# Depth-First Search on Graphs

Follow one path as far as it goes, then back up and try the next. It is the natural tool for connected regions and cycles.

## The idea
DFS is recursion plus a `visited` set. Starting it once reaches everything connected to the start. So the number of times you have to *start* it is the number of separate pieces.

## Walkthrough
Counting islands:
```text
1 1 0        start at (0,0): flood marks the top-left three
1 0 0        next unvisited land is (2,2): a second start
0 0 1        answer: 2 islands
```

## Template
```python
def count_islands(rows):
    land = {(r, c) for r, row in enumerate(rows)
                   for c, ch in enumerate(row) if ch == "1"}
    seen = set()

    def flood(r, c):
        if (r, c) not in land or (r, c) in seen:
            return
        seen.add((r, c))
        for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
            flood(nr, nc)

    count = 0
    for cell in sorted(land):
        if cell not in seen:
            flood(*cell)
            count += 1
    return count

assert count_islands(["110", "100", "001"]) == 2
```

**Cycles in a directed graph** need three states: unvisited, *on the current path*, and finished. Meeting a node that is on the current path means a cycle.

## Cost
O(V + E). For an `m` by `n` grid that is O(m·n). The recursion stack can grow to O(V).

## Spot it when
- Count regions, check connectivity, clone a graph, detect cycles, find any path.

## Watch out for
- Forgetting `visited` loops forever.
- Python's recursion limit is about 1000; use an explicit stack for large inputs.

## Connections
- [[graph-bfs]]: better when you need the shortest path.
- [[topological-sort]]: ordering built on cycle detection.
- [[union-find]]: another way to count connected pieces.
