from ._helpers import fill

QUESTIONS = [
    fill("fill-binary-search", "Binary Search", "**Binary Search**: complete the iterative search over a sorted array.",
         """
         def search(nums, target):
             lo, hi = 0, len(nums) - 1
             while lo ___1___ hi:
                 mid = (lo + hi) ___2___ 2
                 if nums[mid] == target:
                     return mid
                 if nums[mid] < target:
                     lo = ___3___
                 else:
                     hi = ___4___
             return -1
         """,
         {1: ["<="], 2: ["//"], 3: ["mid + 1", "mid+1"], 4: ["mid - 1", "mid-1"]},
         """
         The search range `[lo, hi]` is *inclusive*, so the loop must continue while `lo <= hi` (a single remaining element still needs checking). `//` is integer division. After comparing with `mid`, `mid` itself is ruled out, so move past it: `mid + 1` / `mid - 1`.

         Using `lo = mid` or `hi = mid` here could loop forever.
         """,
         """
         assert search([1, 3, 5, 7, 9], 7) == 3
         assert search([1, 3, 5, 7, 9], 1) == 0
         assert search([1, 3, 5, 7, 9], 9) == 4
         assert search([1, 3, 5, 7, 9], 4) == -1
         assert search([], 4) == -1
         """),
    fill("fill-two-sum", "Hash Maps", "**Two Sum**: complete the one-pass hash map solution.",
         """
         def two_sum(nums, target):
             seen = {}                       # value -> index
             for i, x in enumerate(nums):
                 need = ___1___
                 if need in seen:
                     return [seen[need], i]
                 seen[x] = ___2___
             return []
         """,
         {1: ["target - x", "target-x"], 2: ["i"]},
         """
         For each `x`, the partner we want is `target - x`. If we've already seen it, we're done; otherwise remember `x` along with its index `i` so a later element can find it. Looking up *before* inserting prevents pairing an element with itself. O(n) time.
         """,
         """
         assert two_sum([2, 7, 11, 15], 9) == [0, 1]
         assert two_sum([3, 2, 4], 6) == [1, 2]
         assert two_sum([3, 3], 6) == [0, 1]
         assert two_sum([1, 2], 10) == []
         """),
    fill("fill-longest-substring", "Sliding Window", "**Longest Substring Without Repeating Characters**: complete the sliding window.",
         """
         def length_of_longest_substring(s):
             last = {}                       # char -> most recent index
             left = best = 0
             for right, ch in enumerate(s):
                 if ch in last and last[ch] ___1___ left:
                     left = ___2___
                 last[ch] = right
                 best = max(best, ___3___)
             return best
         """,
         {1: [">="], 2: ["last[ch] + 1", "last[ch]+1"], 3: ["right - left + 1", "right-left+1"]},
         """
         A repeat only matters if its previous occurrence is *inside* the current window (`last[ch] >= left`). Then the window must start just after that earlier occurrence: `left = last[ch] + 1`. The window `[left, right]` has `right - left + 1` characters.

         `>=` (not `>`) matters: an occurrence exactly at `left` is still in the window.
         """,
         """
         assert length_of_longest_substring("abcabcbb") == 3
         assert length_of_longest_substring("bbbbb") == 1
         assert length_of_longest_substring("pwwkew") == 3
         assert length_of_longest_substring("") == 0
         assert length_of_longest_substring("abba") == 2
         """),
    fill("fill-reverse-list", "Linked List", "**Reverse Linked List**: complete the pointer juggling.",
         """
         def reverse_list(head):
             prev = None
             cur = head
             while cur:
                 nxt = ___1___
                 cur.next = ___2___
                 prev = ___3___
                 cur = ___4___
             return prev
         """,
         {1: ["cur.next"], 2: ["prev"], 3: ["cur"], 4: ["nxt"]},
         """
         Order matters: first save `cur.next` (otherwise you lose the rest of the list), then point `cur` backwards at `prev`, then step both pointers forward: `prev = cur`, `cur = nxt`. When `cur` falls off the end, `prev` is the new head.
         """,
         """
         class ListNode:
             def __init__(self, val=0, nxt=None):
                 self.val, self.next = val, nxt

         head = ListNode(1, ListNode(2, ListNode(3)))
         node = reverse_list(head)
         out = []
         while node:
             out.append(node.val)
             node = node.next
         assert out == [3, 2, 1]
         assert reverse_list(None) is None
         """),
    fill("fill-level-order", "Trees", "**Binary Tree Level Order Traversal**: complete the BFS.",
         """
         from collections import deque

         def level_order(root):
             if not root:
                 return []
             result, q = [], deque([root])
             while q:
                 level = []
                 for _ in range(___1___):
                     node = q.___2___()
                     level.append(node.val)
                     if node.left:
                         q.append(node.left)
                     if node.right:
                         q.append(node.right)
                 result.append(level)
             return result
         """,
         {1: ["len(q)"], 2: ["popleft"]},
         """
         `len(q)` is evaluated once, *before* the loop, so it counts only the nodes in the current level even though children are appended while iterating. `popleft()` takes from the front of the deque in O(1), giving FIFO order.
         """,
         """
         class T:
             def __init__(self, val, left=None, right=None):
                 self.val, self.left, self.right = val, left, right

         root = T(3, T(9), T(20, T(15), T(7)))
         assert level_order(root) == [[3], [9, 20], [15, 7]]
         assert level_order(None) == []
         """),
    fill("fill-max-depth", "Trees", "**Maximum Depth of Binary Tree**: complete the recursion.",
         """
         def max_depth(root):
             if not root:
                 return ___1___
             return 1 + ___2___(max_depth(root.left), max_depth(root.right))
         """,
         {1: ["0"], 2: ["max"]},
         """
         An empty tree has depth 0. Otherwise the depth is this node (1) plus the deeper of its two subtrees.
         """,
         """
         class T:
             def __init__(self, val, left=None, right=None):
                 self.val, self.left, self.right = val, left, right

         assert max_depth(None) == 0
         assert max_depth(T(1)) == 1
         assert max_depth(T(3, T(9), T(20, T(15), T(7)))) == 3
         """),
    fill("fill-num-islands", "Graphs", "**Number of Islands**: complete the DFS flood fill.",
         """
         def num_islands(grid):
             rows, cols = len(grid), len(grid[0])

             def dfs(r, c):
                 if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
                     return
                 grid[r][c] = ___1___          # mark visited
                 dfs(r + 1, c)
                 dfs(r - 1, c)
                 dfs(r, c + 1)
                 dfs(r, c - 1)

             count = 0
             for r in range(rows):
                 for c in range(cols):
                     if grid[r][c] == "1":
                         ___2___
                         count += 1
             return count
         """,
         {1: ['"0"', "'0'"], 2: ["dfs(r, c)", "dfs(r,c)"]},
         """
         Setting a visited land cell to `"0"` makes the same cell fail the `!= "1"` check next time, so each cell is processed once. Every time the outer loop finds a `"1"` that's still unvisited, it's a new island: flood-fill it with `dfs(r, c)` and count it.
         """,
         """
         grid = [list("11000"), list("11000"), list("00100"), list("00011")]
         assert num_islands(grid) == 3
         assert num_islands([list("111"), list("010"), list("111")]) == 1
         assert num_islands([list("000")]) == 0
         """),
    fill("fill-valid-parens", "Stack", "**Valid Parentheses**: complete the stack solution.",
         """
         def is_valid(s):
             pairs = {")": "(", "]": "[", "}": "{"}
             stack = []
             for ch in s:
                 if ch in pairs:
                     if not stack or stack.___1___() != pairs[ch]:
                         return False
                 else:
                     stack.___2___(ch)
             return ___3___
         """,
         {1: ["pop"], 2: ["append"], 3: ["not stack", "len(stack) == 0", "len(stack)==0", "stack == []"]},
         """
         Openers are pushed (`append`). A closer must match the most recent unmatched opener, which is the top of the stack (`pop`). If the stack is empty at that moment, or the top doesn't match, the string is invalid. At the end, leftover openers mean invalid: valid only if `not stack`.
         """,
         """
         assert is_valid("()[]{}") is True
         assert is_valid("([{}])") is True
         assert is_valid("(]") is False
         assert is_valid("(((") is False
         assert is_valid("]") is False
         assert is_valid("") is True
         """),
    fill("fill-daily-temps", "Stack", "**Daily Temperatures**: complete the monotonic stack.",
         """
         def daily_temperatures(temps):
             res = [0] * len(temps)
             stack = []                      # indices with no warmer day found yet
             for i, t in enumerate(temps):
                 while stack and temps[___1___] < t:
                     j = stack.pop()
                     res[j] = ___2___
                 stack.append(___3___)
             return res
         """,
         {1: ["stack[-1]"], 2: ["i - j", "i-j"], 3: ["i"]},
         """
         The stack holds indices in decreasing-temperature order. If today's `t` is warmer than the temperature at the top (`temps[stack[-1]]`), that earlier day has found its answer: `i - j` days. Keep popping while today's beats the top, then push today's index.
         """,
         """
         assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
         assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
         assert daily_temperatures([]) == []
         """),
    fill("fill-kth-largest", "Heaps", "**Kth Largest Element**: complete the min-heap solution.",
         """
         import heapq

         def find_kth_largest(nums, k):
             heap = []
             for x in nums:
                 heapq.___1___(heap, x)
                 if len(heap) > ___2___:
                     heapq.___3___(heap)
             return ___4___
         """,
         {1: ["heappush"], 2: ["k"], 3: ["heappop"], 4: ["heap[0]"]},
         """
         Keep a *min*-heap capped at `k` elements. Whenever it grows past `k`, evict the smallest. What remains are the k largest values, and the smallest of those (the root, `heap[0]`) is the k-th largest.
         """,
         """
         assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
         assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
         assert find_kth_largest([1], 1) == 1
         """),
    fill("fill-coin-change", "Dynamic Programming", "**Coin Change**: complete the bottom-up DP.",
         """
         def coin_change(coins, amount):
             INF = float("inf")
             dp = [0] + [INF] * amount
             for a in range(1, amount + 1):
                 for c in coins:
                     if c <= a:
                         dp[a] = min(dp[a], ___1___)
             return dp[amount] if dp[amount] != INF else ___2___
         """,
         {1: ["dp[a - c] + 1", "dp[a-c]+1", "1 + dp[a - c]", "1+dp[a-c]"], 2: ["-1"]},
         """
         To make amount `a` using coin `c`, you need one coin plus the best way to make `a - c`. Take the minimum over all coins. `dp[0] = 0` (no coins for zero). If the amount stays at infinity it's unreachable, so return `-1`.
         """,
         """
         assert coin_change([1, 2, 5], 11) == 3
         assert coin_change([2], 3) == -1
         assert coin_change([1], 0) == 0
         assert coin_change([1, 3, 4], 6) == 2
         """),
    fill("fill-house-robber", "Dynamic Programming", "**House Robber**: complete the rolling DP.",
         """
         def rob(nums):
             prev, cur = 0, 0                # best up to i-2, best up to i-1
             for x in nums:
                 prev, cur = cur, max(cur, ___1___)
             return ___2___
         """,
         {1: ["prev + x", "x + prev"], 2: ["cur"]},
         """
         For each house choose the better of: skip it (`cur`, the best so far) or rob it (`prev + x`, since the adjacent house is off-limits, take the best from two houses back). The tuple assignment shifts the window forward. `cur` holds the final best.
         """,
         """
         assert rob([1, 2, 3, 1]) == 4
         assert rob([2, 7, 9, 3, 1]) == 12
         assert rob([]) == 0
         assert rob([5]) == 5
         """),
    fill("fill-lcs", "Dynamic Programming", "**Longest Common Subsequence**: complete the 2D DP transition.",
         """
         def lcs(a, b):
             m, n = len(a), len(b)
             dp = [[0] * (n + 1) for _ in range(m + 1)]
             for i in range(1, m + 1):
                 for j in range(1, n + 1):
                     if a[i - 1] == b[j - 1]:
                         dp[i][j] = ___1___
                     else:
                         dp[i][j] = max(___2___, ___3___)
             return dp[m][n]
         """,
         {1: ["dp[i - 1][j - 1] + 1", "dp[i-1][j-1]+1", "1 + dp[i - 1][j - 1]"],
          2: ["dp[i - 1][j]", "dp[i-1][j]"],
          3: ["dp[i][j - 1]", "dp[i][j-1]"]},
         """
         `dp[i][j]` is the LCS length of the first `i` chars of `a` and the first `j` chars of `b`. If the last characters match, that character extends the LCS of both shorter prefixes: `dp[i-1][j-1] + 1`. Otherwise drop one character from either string and take the better result: `max(dp[i-1][j], dp[i][j-1])`.
         """,
         """
         assert lcs("abcde", "ace") == 3
         assert lcs("abc", "abc") == 3
         assert lcs("abc", "def") == 0
         assert lcs("", "abc") == 0
         assert lcs("AGGTAB", "GXTXAYB") == 4
         """),
    fill("fill-subsets", "Backtracking", "**Subsets**: complete the backtracking.",
         """
         def subsets(nums):
             res = []

             def backtrack(start, path):
                 res.append(___1___)
                 for i in range(start, len(nums)):
                     path.append(nums[i])
                     backtrack(___2___, path)
                     path.___3___()

             backtrack(0, [])
             return res
         """,
         {1: ["path[:]", "list(path)", "path.copy()"], 2: ["i + 1", "i+1"], 3: ["pop"]},
         """
         Every partial `path` is itself a subset, so record it at each node of the recursion, as a **copy** (`path[:]`), because `path` keeps mutating. Recursing with `i + 1` ensures each element is used at most once and subsets aren't generated twice in different orders. `pop()` is the un-choose step.
         """,
         """
         out = subsets([1, 2, 3])
         assert sorted(map(sorted, out)) == sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
         assert len(out) == 8
         assert subsets([]) == [[]]
         """),
    fill("fill-merge-intervals", "Intervals", "**Merge Intervals**: complete the sort-and-sweep.",
         """
         def merge(intervals):
             intervals.sort(key=lambda x: ___1___)
             out = [intervals[0]]
             for s, e in intervals[1:]:
                 if s ___2___ out[-1][1]:
                     out[-1][1] = ___3___
                 else:
                     out.append([s, e])
             return out
         """,
         {1: ["x[0]"], 2: ["<="], 3: ["max(out[-1][1], e)", "max(e, out[-1][1])"]},
         """
         Sort by start so overlapping intervals become neighbors. If the next interval starts at or before the last merged end (`<=`, since touching intervals like `[1,4]` and `[4,5]` count as overlapping), extend the end to the larger of the two ends, because the new interval might be completely inside the old one. Otherwise start a new interval.
         """,
         """
         assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
         assert merge([[1, 4], [4, 5]]) == [[1, 5]]
         assert merge([[1, 10], [2, 3]]) == [[1, 10]]
         assert merge([[5, 6], [1, 2]]) == [[1, 2], [5, 6]]
         """),
    fill("fill-union-find", "Union-Find", "**Union-Find** with path compression and union by rank: complete the class.",
         """
         class UnionFind:
             def __init__(self, n):
                 self.parent = list(range(n))
                 self.rank = [0] * n

             def find(self, x):
                 if self.parent[x] != x:
                     self.parent[x] = self.___1___(self.parent[x])   # path compression
                 return self.parent[x]

             def union(self, a, b):
                 ra, rb = self.find(a), self.find(b)
                 if ra == rb:
                     return ___2___
                 if self.rank[ra] < self.rank[rb]:
                     ra, rb = rb, ra
                 self.parent[rb] = ___3___
                 if self.rank[ra] == self.rank[rb]:
                     self.rank[ra] += 1
                 return True
         """,
         {1: ["find"], 2: ["False"], 3: ["ra"]},
         """
         `find` recursively finds the root and re-points every node on the path directly at it (path compression). In `union`, if both have the same root they were already connected, so return `False` (useful for cycle detection, e.g. *Redundant Connection*). Attach the shallower tree (`rb`) under the deeper one (`ra`) and bump the rank only when the two ranks were equal.
         """,
         """
         uf = UnionFind(5)
         assert uf.union(0, 1) is True
         assert uf.union(1, 2) is True
         assert uf.union(0, 2) is False
         assert uf.find(0) == uf.find(2)
         assert uf.find(3) != uf.find(0)
         """),
    fill("fill-dijkstra", "Graphs", "**Dijkstra's shortest paths**: complete the heap-based implementation.",
         """
         import heapq

         def dijkstra(graph, src):            # graph[u] = [(v, weight), ...]
             dist = {src: 0}
             heap = [(0, src)]
             while heap:
                 d, u = heapq.heappop(heap)
                 if d > ___1___:
                     continue                 # stale heap entry
                 for v, w in graph[u]:
                     nd = d + ___2___
                     if nd < dist.get(v, ___3___):
                         dist[v] = nd
                         heapq.heappush(heap, (nd, v))
             return dist
         """,
         {1: ["dist[u]"], 2: ["w"], 3: ['float("inf")', "float('inf')"]},
         """
         Python's `heapq` has no decrease-key, so we push duplicates and skip outdated ones: if the popped distance `d` is bigger than the best known `dist[u]`, ignore it. A neighbor's new candidate distance is `d + w`. Nodes not yet reached count as infinitely far, so the first path always wins.
         """,
         """
         g = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)], "C": [("D", 1)], "D": []}
         assert dijkstra(g, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}
         """),
    fill("fill-course-schedule", "Graphs", "**Course Schedule**: complete Kahn's topological sort.",
         """
         from collections import deque

         def can_finish(n, prereqs):
             adj = [[] for _ in range(n)]
             indeg = [0] * n
             for course, pre in prereqs:
                 adj[pre].append(course)
                 indeg[course] += ___1___
             q = deque(i for i in range(n) if indeg[i] == ___2___)
             done = 0
             while q:
                 u = q.popleft()
                 done += 1
                 for v in adj[u]:
                     indeg[v] -= 1
                     if indeg[v] == 0:
                         q.append(v)
             return done == ___3___
         """,
         {1: ["1"], 2: ["0"], 3: ["n"]},
         """
         Kahn's algorithm: each prerequisite edge adds 1 to the course's in-degree. Start with courses that have in-degree 0 (nothing blocking them). Finishing a course unlocks its dependents by decrementing their in-degrees. If every course (`n`) got processed, there was no cycle; otherwise some courses are stuck waiting on each other.
         """,
         """
         assert can_finish(2, [[1, 0]]) is True
         assert can_finish(2, [[1, 0], [0, 1]]) is False
         assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True
         assert can_finish(3, []) is True
         """),
    fill("fill-trie", "Trie", "**Trie**: complete `insert` and `starts_with`.",
         """
         class Trie:
             def __init__(self):
                 self.root = {}

             def insert(self, word):
                 node = self.root
                 for ch in word:
                     node = node.___1___(ch, {})
                 node["#"] = ___2___

             def starts_with(self, prefix):
                 node = self.root
                 for ch in prefix:
                     if ch not in node:
                         return ___3___
                     node = node[ch]
                 return True
         """,
         {1: ["setdefault"], 2: ["True"], 3: ["False"]},
         """
         `dict.setdefault(ch, {})` returns the existing child or creates an empty one in a single step. The special key `"#"` marks the end of a complete word (so `search` can tell "app" from a mere prefix of "apple"). If a prefix character has no child, no stored word starts with that prefix: `False`.
         """,
         """
         t = Trie()
         t.insert("apple")
         assert t.starts_with("app") is True
         assert t.starts_with("apple") is True
         assert t.starts_with("b") is False
         assert t.starts_with("applesauce") is False
         """),
    fill("fill-kadane", "Dynamic Programming", "**Maximum Subarray**: complete Kadane's algorithm.",
         """
         def max_subarray(nums):
             cur = best = nums[0]
             for x in nums[1:]:
                 cur = max(x, ___1___)
                 best = max(best, ___2___)
             return best
         """,
         {1: ["cur + x", "x + cur"], 2: ["cur"]},
         """
         At each element choose: extend the running subarray (`cur + x`) or start fresh at `x` (better when `cur` is negative). `best` tracks the maximum `cur` ever seen.
         """,
         """
         assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
         assert max_subarray([1]) == 1
         assert max_subarray([-3, -1, -2]) == -1
         assert max_subarray([5, 4, -1, 7, 8]) == 23
         """),
    fill("fill-product-except-self", "Arrays", "**Product of Array Except Self**: complete the prefix/suffix passes.",
         """
         def product_except_self(nums):
             n = len(nums)
             res = [1] * n
             prefix = 1
             for i in range(n):
                 res[i] = prefix
                 prefix *= ___1___
             suffix = 1
             for i in range(n - 1, -1, -1):
                 res[i] *= ___2___
                 suffix *= ___3___
             return res
         """,
         {1: ["nums[i]"], 2: ["suffix"], 3: ["nums[i]"]},
         """
         First pass: `res[i]` becomes the product of everything to the left of `i` (`prefix` is updated *after* being stored, so it excludes `nums[i]`). Second pass, right to left: multiply in the product of everything to the right (`suffix`), again updating after use. No division and O(1) extra space.
         """,
         """
         assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
         assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
         """),
    fill("fill-cycle", "Linked List", "**Linked List Cycle**: complete Floyd's fast/slow pointers.",
         """
         def has_cycle(head):
             slow = fast = head
             while fast and ___1___:
                 slow = slow.next
                 fast = ___2___
                 if slow is ___3___:
                     return True
             return False
         """,
         {1: ["fast.next"], 2: ["fast.next.next"], 3: ["fast"]},
         """
         Fast moves two nodes per step, so both `fast` and `fast.next` must exist before the double step (otherwise `None.next` crashes). If there's a cycle, the faster pointer eventually catches the slower one inside the loop: `slow is fast`. If the list ends, there's no cycle.
         """,
         """
         class N:
             def __init__(self, v):
                 self.val, self.next = v, None

         a, b, c = N(1), N(2), N(3)
         a.next, b.next = b, c
         assert has_cycle(a) is False
         c.next = b
         assert has_cycle(a) is True
         assert has_cycle(None) is False
         """),
    fill("fill-validate-bst", "Trees", "**Validate Binary Search Tree**: complete the bounds-passing recursion.",
         """
         def is_valid_bst(root, lo=float("-inf"), hi=float("inf")):
             if not root:
                 return ___1___
             if not (lo < root.val < ___2___):
                 return False
             return (is_valid_bst(root.left, lo, ___3___) and
                     is_valid_bst(root.right, ___4___, hi))
         """,
         {1: ["True"], 2: ["hi"], 3: ["root.val"], 4: ["root.val"]},
         """
         Every node must fall strictly between `lo` and `hi`, bounds inherited from *all* its ancestors, not just its parent. Going left, the current value becomes the new upper bound; going right, it becomes the new lower bound. An empty tree is trivially valid.
         """,
         """
         class T:
             def __init__(self, val, left=None, right=None):
                 self.val, self.left, self.right = val, left, right

         assert is_valid_bst(T(2, T(1), T(3))) is True
         assert is_valid_bst(T(5, T(1), T(4, T(3), T(6)))) is False
         assert is_valid_bst(T(5, T(4), T(6, T(3), T(7)))) is False
         assert is_valid_bst(None) is True
         """),
    fill("fill-koko", "Binary Search", "**Koko Eating Bananas**: complete the binary search on the answer.",
         """
         def min_eating_speed(piles, h):
             lo, hi = 1, max(piles)
             while lo < hi:
                 mid = (lo + hi) // 2
                 hours = sum((p + mid - 1) // mid for p in piles)   # ceil(p / mid)
                 if hours <= h:
                     hi = ___1___
                 else:
                     lo = ___2___
             return ___3___
         """,
         {1: ["mid"], 2: ["mid + 1", "mid+1"], 3: ["lo"]},
         """
         We're looking for the *smallest* speed that finishes in time. If `mid` works, it might be the answer, so keep it: `hi = mid`. If it's too slow, discard it: `lo = mid + 1`. The loop ends when `lo == hi`, the minimal feasible speed.
         """,
         """
         assert min_eating_speed([3, 6, 7, 11], 8) == 4
         assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
         assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
         """),
    fill("fill-count-bits", "Bit Manipulation", "**Counting Bits**: complete the DP using bit shifts.",
         """
         def count_bits(n):
             dp = [0] * (n + 1)
             for i in range(1, n + 1):
                 dp[i] = dp[i ___1___ 1] + (i & ___2___)
             return dp
         """,
         {1: [">>"], 2: ["1"]},
         """
         `i >> 1` drops the last bit of `i` (same as `i // 2`), and we've already computed its popcount. Then add back the dropped bit: `i & 1` is 1 if `i` is odd, 0 if even.
         """,
         """
         assert count_bits(5) == [0, 1, 1, 2, 1, 2]
         assert count_bits(0) == [0]
         assert count_bits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]
         """),
    fill("fill-fixed-window", "Sliding Window", "**Maximum Average Subarray I**: complete the fixed-size sliding window.",
         """
         def find_max_average(nums, k):
             window = sum(nums[:k])
             best = window
             for i in range(k, len(nums)):
                 window += nums[i] - nums[___1___]
                 best = max(best, window)
             return best / ___2___
         """,
         {1: ["i - k", "i-k"], 2: ["k"]},
         """
         Sliding the window one step right adds `nums[i]` and removes the element that just fell off the left edge, which is `k` positions behind: `nums[i - k]`. That keeps each update O(1). Divide the best *sum* by `k` at the end to get the average.
         """,
         """
         assert find_max_average([1, 12, -5, -6, 50, 3], 4) == 12.75
         assert find_max_average([5], 1) == 5
         """),
    fill("fill-container-water", "Two Pointers", "**Container With Most Water**: complete the two-pointer solution.",
         """
         def max_area(height):
             l, r = 0, len(height) - 1
             best = 0
             while l < r:
                 best = max(best, (r - l) * ___1___)
                 if height[l] ___2___ height[r]:
                     l += 1
                 else:
                     r -= 1
             return best
         """,
         {1: ["min(height[l], height[r])", "min(height[r], height[l])"], 2: ["<", "<="]},
         """
         Water held is limited by the *shorter* wall: `min(height[l], height[r])` times the width `r - l`. Moving the taller wall inward can't increase the area (width shrinks, height is still capped by the short wall), so always move the shorter one.
         """,
         """
         assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
         assert max_area([1, 1]) == 1
         assert max_area([4, 3, 2, 1, 4]) == 16
         """),
    fill("fill-fast-power", "Recursion", "**Fast power**: complete the recursive solution that halves the exponent.",
         """
         def power(x, n):
             if n == ___1___:
                 return 1
             half = power(x, n ___2___ 2)
             if n % 2 == 0:
                 return half * ___3___
             return half * half * x
         """,
         {1: ["0"], 2: ["//"], 3: ["half"]},
         """
         The base case is `n == 0`. Each call solves the problem for half the exponent once, stores it in `half`, and squares it. That makes O(log n) calls. An odd exponent needs one extra factor of `x`.
         """,
         """
         assert power(3, 5) == 243
         assert power(2, 10) == 1024
         assert power(7, 0) == 1
         """),
    fill("fill-merge-sort", "Sorting", "**Merge step**: combine two sorted lists, the heart of merge sort.",
         """
         def merge(left, right):
             out, i, j = [], 0, 0
             while i < len(left) and j < len(right):
                 if left[i] <= right[j]:
                     out.append(left[i])
                     ___1___ += 1
                 else:
                     out.append(right[j])
                     ___2___ += 1
             return out + left[___3___:] + right[___4___:]
         """,
         {1: ["i"], 2: ["j"], 3: ["i"], 4: ["j"]},
         """
         Each step takes the smaller front item and advances that list's index. When one list runs out, whatever is left in the other is already sorted, so append it. `<=` takes the left item on ties, which keeps the sort stable.
         """,
         """
         assert merge([2, 5], [1, 4]) == [1, 2, 4, 5]
         assert merge([], [1]) == [1]
         assert merge([1, 3, 3], [3]) == [1, 3, 3, 3]
         """),
    fill("fill-grid-bfs", "Graphs", "**Shortest path in a grid**: complete the BFS (0 is open, 1 is a wall).",
         """
         from collections import deque

         def shortest_path(grid):
             rows, cols = len(grid), len(grid[0])
             q = deque([(0, 0, 0)])                  # row, col, steps
             seen = {(0, 0)}
             while q:
                 r, c, steps = q.___1___()
                 if (r, c) == (rows - 1, cols - 1):
                     return ___2___
                 for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                     if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in seen:
                         seen.___3___((nr, nc))
                         q.append((nr, nc, steps + ___4___))
             return -1
         """,
         {1: ["popleft"], 2: ["steps"], 3: ["add"], 4: ["1"]},
         """
         BFS takes the oldest entry first (`popleft`), so cells come out in order of distance and the first arrival at the goal is the shortest. Mark a cell as seen when you add it to the queue, and each neighbor is one step further.
         """,
         """
         assert shortest_path([[0, 0], [1, 0]]) == 2
         assert shortest_path([[0, 1], [1, 0]]) == -1
         assert shortest_path([[0]]) == 0
         """),
    fill("fill-jump-game", "Greedy", "**Jump Game**: complete the greedy reachability check.",
         """
         def can_jump(nums):
             farthest = 0
             for i, step in enumerate(nums):
                 if i > ___1___:
                     return ___2___
                 farthest = ___3___(farthest, i + step)
             return True
         """,
         {1: ["farthest"], 2: ["False"], 3: ["max"]},
         """
         `farthest` is the furthest index reachable so far. If the loop arrives at an index beyond it, nothing could have jumped there. Otherwise extend the reach with `i + step`.
         """,
         """
         assert can_jump([2, 3, 1, 1, 4]) is True
         assert can_jump([3, 2, 1, 0, 4]) is False
         assert can_jump([0]) is True
         """),
]
