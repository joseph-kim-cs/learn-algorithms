---
builds_on: dp-basics, dp-choices
questions: bigo-dp-grid, bigo-lcs, fc-lcs, fc-edit-distance, fc-unique-paths, fill-lcs, fill-lcs-2, mcq-grid-paths, mcq-edit-base, mcq-row-rolling
---
# Two-Dimensional DP

When a state needs two numbers, such as a position in two strings or a cell in a grid, the table becomes a grid.

## The idea
For two strings, let `dp[i][j]` describe the first `i` characters of one and the first `j` of the other. Compare the two last characters and the problem shrinks by one in one or both directions.

## Walkthrough
Longest common subsequence of `"ace"` and `"abcde"`:
```text
        ""  a  b  c  d  e
    ""   0  0  0  0  0  0
    a    0  1  1  1  1  1
    c    0  1  1  2  2  2
    e    0  1  1  2  2  3   <- answer
```
A match takes the diagonal plus one. Otherwise take the better of above or left.

## Template
```python
def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a, 1):
        for j, y in enumerate(b, 1):
            if x == y:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[-1][-1]

def unique_paths(m, n):                # moves: right or down
    row = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            row[j] += row[j-1]         # above + left
    return row[-1]

assert lcs("ace", "abcde") == 3
assert unique_paths(3, 7) == 28
```

## Cost
O(m·n) time. If each row only needs the previous one, space drops to O(n).

## Spot it when
- Two sequences (LCS, edit distance), or moving through a grid.

## Watch out for
- `[[0] * n] * m` makes `m` references to one row. Use a list comprehension.
- The extra row and column of zeros represent empty prefixes.

## Connections
- [[dp-basics]]: same method, one more index.
- [[dp-choices]]: each cell picks the best of a few moves.
