---
builds_on: arrays-hashing
questions: mcq-monotonic-stack, fc-valid-parens, fc-daily-temps, fill-valid-parens, fill-valid-parens-2, fill-daily-temps, fill-daily-temps-2, mcq-stack-order, mcq-min-stack, mcq-monotonic-cost
---
# Stacks and Monotonic Stacks

A stack returns the most recent item first. Use it when the latest unfinished thing must be dealt with before older ones.

## The idea
Think of a pile of plates: you add and remove only at the top. That matches nesting, such as brackets, function calls and undo history.

A **monotonic stack** keeps its items in sorted order. It holds elements still waiting for something, such as "the next bigger number". When a new element arrives that satisfies some of them, pop them off.

## Walkthrough
Days until a warmer temperature for `[30, 28, 35]`:
```text
day 0 (30): stack []      push 0       stack [0]
day 1 (28): not warmer    push 1       stack [0, 1]
day 2 (35): warmer than 28 -> pop 1, answer[1] = 1
            warmer than 30 -> pop 0, answer[0] = 2
            push 2
```

## Template
```python
def next_warmer(temps):
    res = [0] * len(temps)
    stack = []                        # indices still waiting
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            res[j] = i - j
        stack.append(i)
    return res

def balanced(s):
    pairs, stack = {")": "(", "]": "[", "}": "{"}, []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

assert next_warmer([30, 28, 35]) == [2, 1, 0]
assert balanced("([]{})") and not balanced("(]")
```

## Cost
Push and pop are O(1). In a monotonic stack every element is pushed once and popped at most once, so the whole pass is O(n).

## Spot it when
- Matching or nesting.
- "Next greater" or "previous smaller" element.

## Watch out for
- Check the stack is not empty before reading the top.
- Store indices rather than values when you need distances.

## Connections
- [[recursion]]: the call stack is a stack.
- [[graph-dfs]]: an explicit stack replaces recursion.
