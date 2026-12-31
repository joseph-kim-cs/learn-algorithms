---
builds_on: two-pointers
questions: mcq-floyd-cycle, fc-reverse-list, fc-fast-slow, fc-merge-lists, fill-reverse-list, fill-reverse-list-2, fill-cycle, fill-cycle-2, mcq-list-access, mcq-dummy-node
---
# Linked Lists

A chain of nodes where each points to the next. You cannot jump to position `i`, but you can rewire links in O(1).

## The idea
Almost every linked list problem is careful pointer bookkeeping. Before you overwrite `node.next`, save what it pointed to, or the rest of the list is lost.

Two tools cover most questions:

- A **dummy head** so the first node needs no special case.
- **Fast and slow pointers**: one moves two steps while the other moves one.

## Walkthrough
Reversing `1 -> 2 -> 3`:
```text
prev=None cur=1   save 2, point 1 at None
prev=1    cur=2   save 3, point 2 at 1
prev=2    cur=3   save None, point 3 at 2
prev=3    cur=None  done, new head is 3
```

## Template
```python
class Node:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def reverse(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next          # save first
        cur.next = prev         # rewire
        prev, cur = cur, nxt    # advance
    return prev

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False

head = reverse(Node(1, Node(2, Node(3))))
assert (head.val, head.next.val, head.next.next.val) == (3, 2, 1)
loop = Node(1, Node(2))
loop.next.next = loop
assert has_cycle(loop) and not has_cycle(head)
```

## Cost
Traversal is O(n). Reversal and cycle detection use O(1) extra space.

## Spot it when
- Reverse, merge, reorder, find the middle, detect a loop.

## Watch out for
- Test empty and one-node lists.
- `fast.next.next` needs both `fast` and `fast.next` to exist.

## Connections
- [[two-pointers]]: fast and slow are two pointers.
- [[tree-traversal]]: trees are nodes with two links instead of one.
