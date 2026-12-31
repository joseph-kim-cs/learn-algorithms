---
builds_on: tree-traversal, binary-search
questions: mcq-bst-inorder, mcq-avl-balance, fc-validate-bst, fill-validate-bst, fill-validate-bst-2, mcq-bst-search-cost, mcq-bst-sorted-insert, mcq-bst-min, mcq-bst-delete, mcq-bst-lca
---
# Binary Search Trees

A binary tree where everything in the left subtree is smaller than the node and everything on the right is larger. It is binary search as a data structure.

## The idea
At each node you know which side your value must be on, so you follow a single path from the root. Unlike a sorted array, inserting does not require shifting anything.

The rule applies to the **whole subtree**, not just the direct children. That is the most common mistake.

## Walkthrough
```text
        8
       / \
      3   10
     / \    \
    1   6    14
find 6:  8 (go left) -> 3 (go right) -> 6, found
in-order visit: 1 3 6 8 10 14  (sorted!)
```

## Template
```python
class T:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def contains(node, x):
    while node and node.val != x:
        node = node.left if x < node.val else node.right
    return node is not None

def is_bst(node, lo=float("-inf"), hi=float("inf")):
    if not node:
        return True
    if not lo < node.val < hi:          # bounds from all ancestors
        return False
    return is_bst(node.left, lo, node.val) and is_bst(node.right, node.val, hi)

tree = T(8, T(3, T(1), T(6)), T(10, None, T(14)))
assert contains(tree, 6) and not contains(tree, 7)
assert is_bst(tree)
assert not is_bst(T(5, T(4), T(6, T(3), T(7))))   # 3 is right of 5
```

## Cost
Search, insert and delete are O(h). Balanced trees (AVL, red-black) keep `h` near log n. Inserting sorted data into a plain BST makes a chain with `h = n`.

## Spot it when
- "Kth smallest", "range between", "next larger value" in a tree.

## Watch out for
- In-order traversal is your shortcut: it lists values in sorted order.

## Connections
- [[binary-search]]: the same halving idea.
- [[tree-traversal]]: in-order is a DFS.
- [[heaps]]: another tree with an ordering rule, but a weaker one.
