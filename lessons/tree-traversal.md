---
builds_on: recursion, linked-lists
questions: mcq-level-order, fc-max-depth, fc-level-order, fc-lca, fill-level-order, fill-level-order-2, fill-max-depth, mcq-preorder-trace, mcq-postorder-use, mcq-preorder-stack
---
# Binary Tree Traversal

Visiting every node of a tree, either by going deep first (DFS) or level by level (BFS). Most tree problems are one of these plus a little bookkeeping.

## The idea
A binary tree is recursive: each child is the root of a smaller tree. So ask, "if I knew the answer for the left and right subtrees, how would I get the answer here?"

DFS has three orders, named for when you visit the node itself: **pre-order** (before the children), **in-order** (between them), **post-order** (after them).

## Walkthrough
```text
        1
       / \
      2   3
     / \
    4   5
pre-order    1 2 4 5 3
in-order     4 2 5 1 3
post-order   4 5 2 3 1
level order  [1] [2 3] [4 5]
```

## Template
```python
from collections import deque

class T:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def depth(node):                      # DFS
    if not node:
        return 0
    return 1 + max(depth(node.left), depth(node.right))

def levels(root):                     # BFS
    out, q = [], deque([root] if root else [])
    while q:
        row = []
        for _ in range(len(q)):       # exactly one level
            node = q.popleft()
            row.append(node.val)
            q.extend(c for c in (node.left, node.right) if c)
        out.append(row)
    return out

tree = T(1, T(2, T(4), T(5)), T(3))
assert depth(tree) == 3
assert levels(tree) == [[1], [2, 3], [4, 5]]
```

## Cost
O(n) time. DFS uses O(h) stack space, where `h` is the height. BFS uses O(w), where `w` is the widest level.

## Spot it when
- Depth, path, or "is this tree the same/symmetric/balanced": DFS.
- "Per level", "right side view", "closest to the root": BFS.

## Watch out for
- Always handle the empty node first.
- A skewed tree has height `n`, not log n.

## Connections
- [[recursion]]: the pattern behind DFS.
- [[binary-search-trees]]: trees with an ordering rule.
- [[graph-bfs]]: the same traversal once cycles are possible.
