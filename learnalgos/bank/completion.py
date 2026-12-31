"""Complete the code: pick the option that fills the blank.

`test` is dev-only. The test suite runs it against every option: the right one must
pass and each wrong one must fail.
"""
from ._helpers import complete

QUESTIONS = [
    complete('fill-binary-search', 'Binary Search',
        '**Binary Search**: complete the iterative search over a sorted array. What goes in the blank?',
        """
        def search(nums, target):
            lo, hi = 0, len(nums) - 1
            while lo ____ hi:
                mid = (lo + hi) // 2
                if nums[mid] == target:
                    return mid
                if nums[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid - 1
            return -1
        """,
        '<=',
        ['<', '>=', '!='],
        """
        The search range `[lo, hi]` is *inclusive*, so the loop must continue while `lo <= hi` (a single remaining element still needs checking). `//` is integer division. After comparing with `mid`, `mid` itself is ruled out, so move past it: `mid + 1` / `mid - 1`.

        Using `lo = mid` or `hi = mid` here could loop forever.
        """,
        test="""
        assert search([1, 3, 5, 7, 9], 7) == 3
        assert search([1, 3, 5, 7, 9], 1) == 0
        assert search([1, 3, 5, 7, 9], 9) == 4
        assert search([1, 3, 5, 7, 9], 4) == -1
        assert search([], 4) == -1
        """),
    complete('fill-two-sum', 'Hash Maps',
        '**Two Sum**: complete the one-pass hash map solution. What goes in the blank?',
        """
        def two_sum(nums, target):
            seen = {}                       # value -> index
            for i, x in enumerate(nums):
                need = ____
                if need in seen:
                    return [seen[need], i]
                seen[x] = i
            return []
        """,
        'target - x',
        ['x - target', 'target + x', 'target // x'],
        """
        For each `x`, the partner we want is `target - x`. If we've already seen it, we're done; otherwise remember `x` along with its index `i` so a later element can find it. Looking up *before* inserting prevents pairing an element with itself. O(n) time.
        """,
        test="""
        assert two_sum([2, 7, 11, 15], 9) == [0, 1]
        assert two_sum([3, 2, 4], 6) == [1, 2]
        assert two_sum([3, 3], 6) == [0, 1]
        assert two_sum([1, 2], 10) == []
        """),
    complete('fill-longest-substring', 'Sliding Window',
        '**Longest Substring Without Repeating Characters**: complete the sliding window. What goes in the blank?',
        """
        def length_of_longest_substring(s):
            last = {}                       # char -> most recent index
            left = best = 0
            for right, ch in enumerate(s):
                if ch in last and last[ch] >= left:
                    left = ____
                last[ch] = right
                best = max(best, right - left + 1)
            return best
        """,
        'last[ch] + 1',
        ['last[ch]', 'left + 1', 'right'],
        """
        A repeat only matters if its previous occurrence is *inside* the current window (`last[ch] >= left`). Then the window must start just after that earlier occurrence: `left = last[ch] + 1`. The window `[left, right]` has `right - left + 1` characters.

        `>=` (not `>`) matters: an occurrence exactly at `left` is still in the window.
        """,
        test="""
        assert length_of_longest_substring("abcabcbb") == 3
        assert length_of_longest_substring("bbbbb") == 1
        assert length_of_longest_substring("pwwkew") == 3
        assert length_of_longest_substring("") == 0
        assert length_of_longest_substring("abba") == 2
        assert length_of_longest_substring("dvdf") == 3
        """),
    complete('fill-reverse-list', 'Linked List',
        '**Reverse Linked List**: complete the pointer juggling. What goes in the blank?',
        """
        def reverse_list(head):
            prev = None
            cur = head
            while cur:
                nxt = ____
                cur.next = prev
                prev = cur
                cur = nxt
            return prev
        """,
        'cur.next',
        ['prev.next', 'cur', 'head.next'],
        """
        Order matters: first save `cur.next` (otherwise you lose the rest of the list), then point `cur` backwards at `prev`, then step both pointers forward: `prev = cur`, `cur = nxt`. When `cur` falls off the end, `prev` is the new head.
        """,
        test="""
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
    complete('fill-reverse-list-2', 'Linked List',
        '**Reverse Linked List**: complete the pointer juggling. What goes in the blank?',
        """
        def reverse_list(head):
            prev = None
            cur = head
            while cur:
                nxt = cur.next
                cur.next = ____
                prev = cur
                cur = nxt
            return prev
        """,
        'prev',
        ['nxt', 'head', 'cur'],
        """
        Order matters: first save `cur.next` (otherwise you lose the rest of the list), then point `cur` backwards at `prev`, then step both pointers forward: `prev = cur`, `cur = nxt`. When `cur` falls off the end, `prev` is the new head.
        """,
        test="""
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
    complete('fill-level-order', 'Trees',
        '**Binary Tree Level Order Traversal**: complete the BFS. What goes in the blank?',
        """
        from collections import deque

        def level_order(root):
            if not root:
                return []
            result, q = [], deque([root])
            while q:
                level = []
                for _ in range(____):
                    node = q.popleft()
                    level.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                result.append(level)
            return result
        """,
        'len(q)',
        ['len(result)', 'len(level) + 1', '2'],
        """
        `len(q)` is evaluated once, *before* the loop, so it counts only the nodes in the current level even though children are appended while iterating. `popleft()` takes from the front of the deque in O(1), giving FIFO order.
        """,
        test="""
        class T:
            def __init__(self, val, left=None, right=None):
                self.val, self.left, self.right = val, left, right

        root = T(3, T(9), T(20, T(15), T(7)))
        assert level_order(root) == [[3], [9, 20], [15, 7]]
        assert level_order(None) == []
        """),
    complete('fill-level-order-2', 'Trees',
        '**Binary Tree Level Order Traversal**: complete the BFS. What goes in the blank?',
        """
        from collections import deque

        def level_order(root):
            if not root:
                return []
            result, q = [], deque([root])
            while q:
                level = []
                for _ in range(len(q)):
                    node = q.____()
                    level.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                result.append(level)
            return result
        """,
        'popleft',
        ['pop', 'popright', 'peek'],
        """
        `len(q)` is evaluated once, *before* the loop, so it counts only the nodes in the current level even though children are appended while iterating. `popleft()` takes from the front of the deque in O(1), giving FIFO order.
        """,
        test="""
        class T:
            def __init__(self, val, left=None, right=None):
                self.val, self.left, self.right = val, left, right

        root = T(3, T(9), T(20, T(15), T(7)))
        assert level_order(root) == [[3], [9, 20], [15, 7]]
        assert level_order(None) == []
        """),
    complete('fill-max-depth', 'Trees',
        '**Maximum Depth of Binary Tree**: complete the recursion. What goes in the blank?',
        """
        def max_depth(root):
            if not root:
                return 0
            return ____
        """,
        '1 + max(max_depth(root.left), max_depth(root.right))',
        ['max(max_depth(root.left), max_depth(root.right))', '1 + max_depth(root.left) + max_depth(root.right)', '1 + min(max_depth(root.left), max_depth(root.right))'],
        """
        An empty tree has depth 0. Otherwise the depth is this node (1) plus the deeper of its two subtrees.
        """,
        test="""
        class T:
            def __init__(self, val, left=None, right=None):
                self.val, self.left, self.right = val, left, right

        assert max_depth(None) == 0
        assert max_depth(T(1)) == 1
        assert max_depth(T(3, T(9), T(20, T(15), T(7)))) == 3
        """),
    complete('fill-num-islands', 'Graphs',
        '**Number of Islands**: complete the DFS flood fill. What goes in the blank?',
        """
        def num_islands(grid):
            rows, cols = len(grid), len(grid[0])

            def dfs(r, c):
                if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
                    return
                ____          # mark visited
                dfs(r + 1, c)
                dfs(r - 1, c)
                dfs(r, c + 1)
                dfs(r, c - 1)

            count = 0
            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] == "1":
                        dfs(r, c)
                        count += 1
            return count
        """,
        'grid[r][c] = "0"',
        ['grid[r][c] = "1"', 'grid[r][c] = grid[r][c]', 'return'],
        """
        Setting a visited land cell to `"0"` makes the same cell fail the `!= "1"` check next time, so each cell is processed once. Every time the outer loop finds a `"1"` that's still unvisited, it's a new island: flood-fill it with `dfs(r, c)` and count it.
        """,
        test="""
        grid = [list("11000"), list("11000"), list("00100"), list("00011")]
        assert num_islands(grid) == 3
        assert num_islands([list("111"), list("010"), list("111")]) == 1
        assert num_islands([list("000")]) == 0
        """),
    complete('fill-num-islands-2', 'Graphs',
        '**Number of Islands**: complete the DFS flood fill. What goes in the blank?',
        """
        def num_islands(grid):
            rows, cols = len(grid), len(grid[0])

            def dfs(r, c):
                if r < 0 or c < 0 or ____ or grid[r][c] != "1":
                    return
                grid[r][c] = "0"          # mark visited
                dfs(r + 1, c)
                dfs(r - 1, c)
                dfs(r, c + 1)
                dfs(r, c - 1)

            count = 0
            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] == "1":
                        dfs(r, c)
                        count += 1
            return count
        """,
        'r >= rows or c >= cols',
        ['r > rows or c > cols', 'r >= cols or c >= rows', 'r >= rows and c >= cols'],
        """
        Setting a visited land cell to `"0"` makes the same cell fail the `!= "1"` check next time, so each cell is processed once. Every time the outer loop finds a `"1"` that's still unvisited, it's a new island: flood-fill it with `dfs(r, c)` and count it.
        """,
        test="""
        grid = [list("11000"), list("11000"), list("00100"), list("00011")]
        assert num_islands(grid) == 3
        assert num_islands([list("111"), list("010"), list("111")]) == 1
        assert num_islands([list("000")]) == 0
        """),
    complete('fill-valid-parens', 'Stack',
        '**Valid Parentheses**: complete the stack solution. What goes in the blank?',
        """
        def is_valid(s):
            pairs = {")": "(", "]": "[", "}": "{"}
            stack = []
            for ch in s:
                if ch in pairs:
                    if not stack or stack.pop() != pairs[ch]:
                        return False
                else:
                    stack.append(ch)
            return ____
        """,
        'not stack',
        ['True', 'len(stack) > 0', 'stack'],
        """
        Openers are pushed (`append`). A closer must match the most recent unmatched opener, which is the top of the stack (`pop`). If the stack is empty at that moment, or the top doesn't match, the string is invalid. At the end, leftover openers mean invalid: valid only if `not stack`.
        """,
        test="""
        assert is_valid("()[]{}") is True
        assert is_valid("([{}])") is True
        assert is_valid("(]") is False
        assert is_valid("(((") is False
        assert is_valid("]") is False
        assert is_valid("") is True
        """),
    complete('fill-valid-parens-2', 'Stack',
        '**Valid Parentheses**: complete the stack solution. What goes in the blank?',
        """
        def is_valid(s):
            pairs = {")": "(", "]": "[", "}": "{"}
            stack = []
            for ch in s:
                if ch in pairs:
                    if not stack or stack.pop() != ____:
                        return False
                else:
                    stack.append(ch)
            return not stack
        """,
        'pairs[ch]',
        ['ch', 'pairs[stack[-1]]', 's[0]'],
        """
        Openers are pushed (`append`). A closer must match the most recent unmatched opener, which is the top of the stack (`pop`). If the stack is empty at that moment, or the top doesn't match, the string is invalid. At the end, leftover openers mean invalid: valid only if `not stack`.
        """,
        test="""
        assert is_valid("()[]{}") is True
        assert is_valid("([{}])") is True
        assert is_valid("(]") is False
        assert is_valid("(((") is False
        assert is_valid("]") is False
        assert is_valid("") is True
        """),
    complete('fill-daily-temps', 'Stack',
        '**Daily Temperatures**: complete the monotonic stack. What goes in the blank?',
        """
        def daily_temperatures(temps):
            res = [0] * len(temps)
            stack = []                      # indices with no warmer day found yet
            for i, t in enumerate(temps):
                while stack and temps[stack[-1]] < t:
                    j = stack.pop()
                    res[j] = ____
                stack.append(i)
            return res
        """,
        'i - j',
        ['j - i', 'i', 'temps[i] - temps[j]'],
        """
        The stack holds indices in decreasing-temperature order. If today's `t` is warmer than the temperature at the top (`temps[stack[-1]]`), that earlier day has found its answer: `i - j` days. Keep popping while today's beats the top, then push today's index.
        """,
        test="""
        assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
        assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
        assert daily_temperatures([]) == []
        """),
    complete('fill-daily-temps-2', 'Stack',
        '**Daily Temperatures**: complete the monotonic stack. What goes in the blank?',
        """
        def daily_temperatures(temps):
            res = [0] * len(temps)
            stack = []                      # indices with no warmer day found yet
            for i, t in enumerate(temps):
                while stack and temps[____] < t:
                    j = stack.pop()
                    res[j] = i - j
                stack.append(i)
            return res
        """,
        'stack[-1]',
        ['stack[0]', 'i - 1', 'len(stack)'],
        """
        The stack holds indices in decreasing-temperature order. If today's `t` is warmer than the temperature at the top (`temps[stack[-1]]`), that earlier day has found its answer: `i - j` days. Keep popping while today's beats the top, then push today's index.
        """,
        test="""
        assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
        assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
        assert daily_temperatures([]) == []
        """),
    complete('fill-kth-largest', 'Heaps',
        '**Kth Largest Element**: complete the min-heap solution. What goes in the blank?',
        """
        import heapq

        def find_kth_largest(nums, k):
            heap = []
            for x in nums:
                heapq.heappush(heap, x)
                if len(heap) > k:
                    heapq.heappop(heap)
            return ____
        """,
        'heap[0]',
        ['heap[-1]', 'max(heap)', 'heap[k]'],
        """
        Keep a *min*-heap capped at `k` elements. Whenever it grows past `k`, evict the smallest. What remains are the k largest values, and the smallest of those (the root, `heap[0]`) is the k-th largest.
        """,
        test="""
        assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
        assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
        assert find_kth_largest([1], 1) == 1
        """),
    complete('fill-coin-change', 'Dynamic Programming',
        '**Coin Change**: complete the bottom-up DP. What goes in the blank?',
        """
        def coin_change(coins, amount):
            INF = float("inf")
            dp = [0] + [INF] * amount
            for a in range(1, amount + 1):
                for c in coins:
                    if c <= a:
                        dp[a] = min(dp[a], ____)
            return dp[amount] if dp[amount] != INF else -1
        """,
        'dp[a - c] + 1',
        ['dp[a - c]', 'dp[c] + 1', 'dp[a - 1] + 1'],
        """
        To make amount `a` using coin `c`, you need one coin plus the best way to make `a - c`. Take the minimum over all coins. `dp[0] = 0` (no coins for zero). If the amount stays at infinity it's unreachable, so return `-1`.
        """,
        test="""
        assert coin_change([1, 2, 5], 11) == 3
        assert coin_change([2], 3) == -1
        assert coin_change([1], 0) == 0
        assert coin_change([1, 3, 4], 6) == 2
        """),
    complete('fill-coin-change-2', 'Dynamic Programming',
        '**Coin Change**: complete the bottom-up DP. What goes in the blank?',
        """
        def coin_change(coins, amount):
            INF = float("inf")
            dp = [0] + [INF] * amount
            for a in range(1, amount + 1):
                for c in coins:
                    if ____:
                        dp[a] = min(dp[a], dp[a - c] + 1)
            return dp[amount] if dp[amount] != INF else -1
        """,
        'c <= a',
        ['c < a', 'c >= a', 'c != a'],
        """
        To make amount `a` using coin `c`, you need one coin plus the best way to make `a - c`. Take the minimum over all coins. `dp[0] = 0` (no coins for zero). If the amount stays at infinity it's unreachable, so return `-1`.
        """,
        test="""
        assert coin_change([1, 2, 5], 11) == 3
        assert coin_change([2], 3) == -1
        assert coin_change([1], 0) == 0
        assert coin_change([1, 3, 4], 6) == 2
        """),
    complete('fill-house-robber', 'Dynamic Programming',
        '**House Robber**: complete the rolling DP. What goes in the blank?',
        """
        def rob(nums):
            prev, cur = 0, 0                # best up to i-2, best up to i-1
            for x in nums:
                prev, cur = cur, max(cur, ____)
            return cur
        """,
        'prev + x',
        ['cur + x', 'prev', 'x'],
        """
        For each house choose the better of: skip it (`cur`, the best so far) or rob it (`prev + x`, since the adjacent house is off-limits, take the best from two houses back). The tuple assignment shifts the window forward. `cur` holds the final best.
        """,
        test="""
        assert rob([1, 2, 3, 1]) == 4
        assert rob([2, 7, 9, 3, 1]) == 12
        assert rob([]) == 0
        assert rob([5]) == 5
        """),
    complete('fill-lcs', 'Dynamic Programming',
        '**Longest Common Subsequence**: complete the 2D DP transition. What goes in the blank?',
        """
        def lcs(a, b):
            m, n = len(a), len(b)
            dp = [[0] * (n + 1) for _ in range(m + 1)]
            for i in range(1, m + 1):
                for j in range(1, n + 1):
                    if a[i - 1] == b[j - 1]:
                        dp[i][j] = ____
                    else:
                        dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
            return dp[m][n]
        """,
        'dp[i - 1][j - 1] + 1',
        ['dp[i - 1][j] + 1', 'max(dp[i - 1][j], dp[i][j - 1]) + 1', 'dp[i - 1][j - 1]'],
        """
        `dp[i][j]` is the LCS length of the first `i` chars of `a` and the first `j` chars of `b`. If the last characters match, that character extends the LCS of both shorter prefixes: `dp[i-1][j-1] + 1`. Otherwise drop one character from either string and take the better result: `max(dp[i-1][j], dp[i][j-1])`.
        """,
        test="""
        assert lcs("abcde", "ace") == 3
        assert lcs("abc", "abc") == 3
        assert lcs("abc", "def") == 0
        assert lcs("", "abc") == 0
        assert lcs("AGGTAB", "GXTXAYB") == 4
        assert lcs("a", "aa") == 1
        assert lcs("aa", "a") == 1
        """),
    complete('fill-lcs-2', 'Dynamic Programming',
        '**Longest Common Subsequence**: complete the 2D DP transition. What goes in the blank?',
        """
        def lcs(a, b):
            m, n = len(a), len(b)
            dp = [[0] * (n + 1) for _ in range(m + 1)]
            for i in range(1, m + 1):
                for j in range(1, n + 1):
                    if a[i - 1] == b[j - 1]:
                        dp[i][j] = dp[i - 1][j - 1] + 1
                    else:
                        dp[i][j] = max(____)
            return dp[m][n]
        """,
        'dp[i - 1][j], dp[i][j - 1]',
        ['dp[i - 1][j - 1], 0', 'dp[i - 1][j], dp[i - 1][j]', 'dp[i][j - 1], 0'],
        """
        `dp[i][j]` is the LCS length of the first `i` chars of `a` and the first `j` chars of `b`. If the last characters match, that character extends the LCS of both shorter prefixes: `dp[i-1][j-1] + 1`. Otherwise drop one character from either string and take the better result: `max(dp[i-1][j], dp[i][j-1])`.
        """,
        test="""
        assert lcs("abcde", "ace") == 3
        assert lcs("abc", "abc") == 3
        assert lcs("abc", "def") == 0
        assert lcs("", "abc") == 0
        assert lcs("AGGTAB", "GXTXAYB") == 4
        assert lcs("a", "aa") == 1
        assert lcs("aa", "a") == 1
        """),
    complete('fill-subsets', 'Backtracking',
        '**Subsets**: complete the backtracking. What goes in the blank?',
        """
        def subsets(nums):
            res = []

            def backtrack(start, path):
                res.append(____)
                for i in range(start, len(nums)):
                    path.append(nums[i])
                    backtrack(i + 1, path)
                    path.pop()

            backtrack(0, [])
            return res
        """,
        'path[:]',
        ['path', 'nums[start:]', '[start]'],
        """
        Every partial `path` is itself a subset, so record it at each node of the recursion, as a **copy** (`path[:]`), because `path` keeps mutating. Recursing with `i + 1` ensures each element is used at most once and subsets aren't generated twice in different orders. `pop()` is the un-choose step.
        """,
        test="""
        out = subsets([1, 2, 3])
        assert sorted(map(sorted, out)) == sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
        assert len(out) == 8
        assert subsets([]) == [[]]
        """),
    complete('fill-subsets-2', 'Backtracking',
        '**Subsets**: complete the backtracking. What goes in the blank?',
        """
        def subsets(nums):
            res = []

            def backtrack(start, path):
                res.append(path[:])
                for i in range(start, len(nums)):
                    path.append(nums[i])
                    backtrack(____, path)
                    path.pop()

            backtrack(0, [])
            return res
        """,
        'i + 1',
        ['i', 'start + 1', 'start'],
        """
        Every partial `path` is itself a subset, so record it at each node of the recursion, as a **copy** (`path[:]`), because `path` keeps mutating. Recursing with `i + 1` ensures each element is used at most once and subsets aren't generated twice in different orders. `pop()` is the un-choose step.
        """,
        test="""
        out = subsets([1, 2, 3])
        assert sorted(map(sorted, out)) == sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
        assert len(out) == 8
        assert subsets([]) == [[]]
        """),
    complete('fill-merge-intervals', 'Intervals',
        '**Merge Intervals**: complete the sort-and-sweep. What goes in the blank?',
        """
        def merge(intervals):
            intervals.sort(key=lambda x: x[0])
            out = [intervals[0]]
            for s, e in intervals[1:]:
                if s <= out[-1][1]:
                    out[-1][1] = ____
                else:
                    out.append([s, e])
            return out
        """,
        'max(out[-1][1], e)',
        ['e', 'min(out[-1][1], e)', 'max(out[-1][0], e)'],
        """
        Sort by start so overlapping intervals become neighbors. If the next interval starts at or before the last merged end (`<=`, since touching intervals like `[1,4]` and `[4,5]` count as overlapping), extend the end to the larger of the two ends, because the new interval might be completely inside the old one. Otherwise start a new interval.
        """,
        test="""
        assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
        assert merge([[1, 4], [4, 5]]) == [[1, 5]]
        assert merge([[1, 10], [2, 3]]) == [[1, 10]]
        assert merge([[5, 6], [1, 2]]) == [[1, 2], [5, 6]]
        """),
    complete('fill-merge-intervals-2', 'Intervals',
        '**Merge Intervals**: complete the sort-and-sweep. What goes in the blank?',
        """
        def merge(intervals):
            intervals.sort(key=lambda x: x[0])
            out = [intervals[0]]
            for s, e in intervals[1:]:
                if s ____ out[-1][1]:
                    out[-1][1] = max(out[-1][1], e)
                else:
                    out.append([s, e])
            return out
        """,
        '<=',
        ['<', '>=', '=='],
        """
        Sort by start so overlapping intervals become neighbors. If the next interval starts at or before the last merged end (`<=`, since touching intervals like `[1,4]` and `[4,5]` count as overlapping), extend the end to the larger of the two ends, because the new interval might be completely inside the old one. Otherwise start a new interval.
        """,
        test="""
        assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
        assert merge([[1, 4], [4, 5]]) == [[1, 5]]
        assert merge([[1, 10], [2, 3]]) == [[1, 10]]
        assert merge([[5, 6], [1, 2]]) == [[1, 2], [5, 6]]
        """),
    complete('fill-union-find', 'Union-Find',
        '**Union-Find** with path compression and union by rank: complete the class. What goes in the blank?',
        """
        class UnionFind:
            def __init__(self, n):
                self.parent = list(range(n))
                self.rank = [0] * n

            def find(self, x):
                if self.parent[x] != x:
                    self.parent[x] = self.find(self.parent[x])   # path compression
                return self.parent[x]

            def union(self, a, b):
                ra, rb = self.find(a), self.find(b)
                if ra == rb:
                    return False
                if self.rank[ra] < self.rank[rb]:
                    ra, rb = rb, ra
                self.parent[rb] = ____
                if self.rank[ra] == self.rank[rb]:
                    self.rank[ra] += 1
                return True
        """,
        'ra',
        ['b', 'rb', 'self.rank[ra]'],
        """
        `find` recursively finds the root and re-points every node on the path directly at it (path compression). In `union`, if both have the same root they were already connected, so return `False` (useful for cycle detection, e.g. *Redundant Connection*). Attach the shallower tree (`rb`) under the deeper one (`ra`) and bump the rank only when the two ranks were equal.
        """,
        test="""
        uf = UnionFind(5)
        assert uf.union(0, 1) is True
        assert uf.union(1, 2) is True
        assert uf.union(0, 2) is False
        assert uf.find(0) == uf.find(2)
        assert uf.find(3) != uf.find(0)
        u = UnionFind(6)
        u.union(3, 4)
        u.union(4, 5)
        assert u.find(3) == u.find(5)
        assert u.find(3) != u.find(0)
        u = UnionFind(4)
        u.union(2, 3)
        u.union(0, 1)
        u.union(2, 0)
        assert u.find(1) == u.find(3)
        u = UnionFind(8)
        for x, y in [(2, 3), (0, 1), (2, 0), (4, 5), (6, 7), (4, 6), (4, 2)]:
            u.union(x, y)
        assert u.find(1) == u.find(7)
        """),
    complete('fill-union-find-2', 'Union-Find',
        '**Union-Find** with path compression and union by rank: complete the class. What goes in the blank?',
        """
        class UnionFind:
            def __init__(self, n):
                self.parent = list(range(n))
                self.rank = [0] * n

            def find(self, x):
                if self.parent[x] ____ x:
                    self.parent[x] = self.find(self.parent[x])   # path compression
                return self.parent[x]

            def union(self, a, b):
                ra, rb = self.find(a), self.find(b)
                if ra == rb:
                    return False
                if self.rank[ra] < self.rank[rb]:
                    ra, rb = rb, ra
                self.parent[rb] = ra
                if self.rank[ra] == self.rank[rb]:
                    self.rank[ra] += 1
                return True
        """,
        '!=',
        ['==', '>', '<'],
        """
        `find` recursively finds the root and re-points every node on the path directly at it (path compression). In `union`, if both have the same root they were already connected, so return `False` (useful for cycle detection, e.g. *Redundant Connection*). Attach the shallower tree (`rb`) under the deeper one (`ra`) and bump the rank only when the two ranks were equal.
        """,
        test="""
        uf = UnionFind(5)
        assert uf.union(0, 1) is True
        assert uf.union(1, 2) is True
        assert uf.union(0, 2) is False
        assert uf.find(0) == uf.find(2)
        assert uf.find(3) != uf.find(0)
        u = UnionFind(6)
        u.union(3, 4)
        u.union(4, 5)
        assert u.find(3) == u.find(5)
        assert u.find(3) != u.find(0)
        u = UnionFind(4)
        u.union(2, 3)
        u.union(0, 1)
        u.union(2, 0)
        assert u.find(1) == u.find(3)
        u = UnionFind(8)
        for x, y in [(2, 3), (0, 1), (2, 0), (4, 5), (6, 7), (4, 6), (4, 2)]:
            u.union(x, y)
        assert u.find(1) == u.find(7)
        """),
    complete('fill-dijkstra', 'Graphs',
        "**Dijkstra's shortest paths**: complete the heap-based implementation. What goes in the blank?",
        """
        import heapq

        def dijkstra(graph, src):            # graph[u] = [(v, weight), ...]
            dist = {src: 0}
            heap = [(0, src)]
            while heap:
                d, u = heapq.heappop(heap)
                if d > dist[u]:
                    continue                 # stale heap entry
                for v, w in graph[u]:
                    ____
                    if nd < dist.get(v, float("inf")):
                        dist[v] = nd
                        heapq.heappush(heap, (nd, v))
            return dist
        """,
        'nd = d + w',
        ['nd = w', 'nd = d + 1', 'nd = dist[u] + 1'],
        """
        Python's `heapq` has no decrease-key, so we push duplicates and skip outdated ones: if the popped distance `d` is bigger than the best known `dist[u]`, ignore it. A neighbor's new candidate distance is `d + w`. Nodes not yet reached count as infinitely far, so the first path always wins.
        """,
        test="""
        g = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)], "C": [("D", 1)], "D": []}
        assert dijkstra(g, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}
        """),
    complete('fill-dijkstra-2', 'Graphs',
        "**Dijkstra's shortest paths**: complete the heap-based implementation. What goes in the blank?",
        """
        import heapq

        def dijkstra(graph, src):            # graph[u] = [(v, weight), ...]
            dist = {src: 0}
            heap = [(0, src)]
            while heap:
                d, u = heapq.heappop(heap)
                if d > dist[u]:
                    continue                 # stale heap entry
                for v, w in graph[u]:
                    nd = d + w
                    if nd < dist.get(v, ____):
                        dist[v] = nd
                        heapq.heappush(heap, (nd, v))
            return dist
        """,
        'float("inf")',
        ['0', '-1', 'd'],
        """
        Python's `heapq` has no decrease-key, so we push duplicates and skip outdated ones: if the popped distance `d` is bigger than the best known `dist[u]`, ignore it. A neighbor's new candidate distance is `d + w`. Nodes not yet reached count as infinitely far, so the first path always wins.
        """,
        test="""
        g = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)], "C": [("D", 1)], "D": []}
        assert dijkstra(g, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}
        """),
    complete('fill-course-schedule', 'Graphs',
        "**Course Schedule**: complete Kahn's topological sort. What goes in the blank?",
        """
        from collections import deque

        def can_finish(n, prereqs):
            adj = [[] for _ in range(n)]
            indeg = [0] * n
            for course, pre in prereqs:
                adj[pre].append(course)
                indeg[____] += 1
            q = deque(i for i in range(n) if indeg[i] == 0)
            done = 0
            while q:
                u = q.popleft()
                done += 1
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return done == n
        """,
        'course',
        ['pre', '0', 'n - 1'],
        """
        Kahn's algorithm: each prerequisite edge adds 1 to the course's in-degree. Start with courses that have in-degree 0 (nothing blocking them). Finishing a course unlocks its dependents by decrementing their in-degrees. If every course (`n`) got processed, there was no cycle; otherwise some courses are stuck waiting on each other.
        """,
        test="""
        assert can_finish(2, [[1, 0]]) is True
        assert can_finish(2, [[1, 0], [0, 1]]) is False
        assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True
        assert can_finish(3, []) is True
        """),
    complete('fill-course-schedule-2', 'Graphs',
        "**Course Schedule**: complete Kahn's topological sort. What goes in the blank?",
        """
        from collections import deque

        def can_finish(n, prereqs):
            adj = [[] for _ in range(n)]
            indeg = [0] * n
            for course, pre in prereqs:
                adj[pre].append(course)
                indeg[course] += 1
            q = deque(i for i in range(n) if indeg[i] == ____)
            done = 0
            while q:
                u = q.popleft()
                done += 1
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return done == n
        """,
        '0',
        ['1', 'len(adj[i])', 'n'],
        """
        Kahn's algorithm: each prerequisite edge adds 1 to the course's in-degree. Start with courses that have in-degree 0 (nothing blocking them). Finishing a course unlocks its dependents by decrementing their in-degrees. If every course (`n`) got processed, there was no cycle; otherwise some courses are stuck waiting on each other.
        """,
        test="""
        assert can_finish(2, [[1, 0]]) is True
        assert can_finish(2, [[1, 0], [0, 1]]) is False
        assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True
        assert can_finish(3, []) is True
        """),
    complete('fill-course-schedule-3', 'Graphs',
        "**Course Schedule**: complete Kahn's topological sort. What goes in the blank?",
        """
        from collections import deque

        def can_finish(n, prereqs):
            adj = [[] for _ in range(n)]
            indeg = [0] * n
            for course, pre in prereqs:
                adj[pre].append(course)
                indeg[course] += 1
            q = deque(i for i in range(n) if indeg[i] == 0)
            done = 0
            while q:
                u = q.popleft()
                done += 1
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return done == ____
        """,
        'n',
        ['len(prereqs)', 'len(q)', 'n - 1'],
        """
        Kahn's algorithm: each prerequisite edge adds 1 to the course's in-degree. Start with courses that have in-degree 0 (nothing blocking them). Finishing a course unlocks its dependents by decrementing their in-degrees. If every course (`n`) got processed, there was no cycle; otherwise some courses are stuck waiting on each other.
        """,
        test="""
        assert can_finish(2, [[1, 0]]) is True
        assert can_finish(2, [[1, 0], [0, 1]]) is False
        assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True
        assert can_finish(3, []) is True
        """),
    complete('fill-trie', 'Trie',
        '**Trie**: complete `insert` and `starts_with`. What goes in the blank?',
        """
        class Trie:
            def __init__(self):
                self.root = {}

            def insert(self, word):
                node = self.root
                for ch in word:
                    node = node.____(ch, {})
                node["#"] = True

            def starts_with(self, prefix):
                node = self.root
                for ch in prefix:
                    if ch not in node:
                        return False
                    node = node[ch]
                return True
        """,
        'setdefault',
        ['get', 'pop', 'update'],
        """
        `dict.setdefault(ch, {})` returns the existing child or creates an empty one in a single step. The special key `"#"` marks the end of a complete word (so `search` can tell "app" from a mere prefix of "apple"). If a prefix character has no child, no stored word starts with that prefix: `False`.
        """,
        test="""
        t = Trie()
        t.insert("apple")
        assert t.starts_with("app") is True
        assert t.starts_with("apple") is True
        assert t.starts_with("b") is False
        assert t.starts_with("applesauce") is False
        """),
    complete('fill-trie-2', 'Trie',
        '**Trie**: complete `insert` and `starts_with`. What goes in the blank?',
        """
        class Trie:
            def __init__(self):
                self.root = {}

            def insert(self, word):
                node = self.root
                for ch in word:
                    node = node.setdefault(ch, {})
                node["#"] = True

            def starts_with(self, prefix):
                node = self.root
                for ch in prefix:
                    if ____:
                        return False
                    node = node[ch]
                return True
        """,
        'ch not in node',
        ['ch not in self.root', 'ch in node', '"#" not in node'],
        """
        `dict.setdefault(ch, {})` returns the existing child or creates an empty one in a single step. The special key `"#"` marks the end of a complete word (so `search` can tell "app" from a mere prefix of "apple"). If a prefix character has no child, no stored word starts with that prefix: `False`.
        """,
        test="""
        t = Trie()
        t.insert("apple")
        assert t.starts_with("app") is True
        assert t.starts_with("apple") is True
        assert t.starts_with("b") is False
        assert t.starts_with("applesauce") is False
        """),
    complete('fill-kadane', 'Dynamic Programming',
        "**Maximum Subarray**: complete Kadane's algorithm. What goes in the blank?",
        """
        def max_subarray(nums):
            cur = best = nums[0]
            for x in nums[1:]:
                cur = max(x, ____)
                best = max(best, cur)
            return best
        """,
        'cur + x',
        ['cur * x', 'best + x', 'cur - x'],
        """
        At each element choose: extend the running subarray (`cur + x`) or start fresh at `x` (better when `cur` is negative). `best` tracks the maximum `cur` ever seen.
        """,
        test="""
        assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        assert max_subarray([1]) == 1
        assert max_subarray([-3, -1, -2]) == -1
        assert max_subarray([5, 4, -1, 7, 8]) == 23
        """),
    complete('fill-product-except-self', 'Arrays',
        '**Product of Array Except Self**: complete the prefix/suffix passes. What goes in the blank?',
        """
        def product_except_self(nums):
            n = len(nums)
            res = [1] * n
            prefix = 1
            for i in range(n):
                res[i] = prefix
                prefix *= ____
            suffix = 1
            for i in range(n - 1, -1, -1):
                res[i] *= suffix
                suffix *= nums[i]
            return res
        """,
        'nums[i]',
        ['i', 'res[i]', 'nums[i - 1]'],
        """
        First pass: `res[i]` becomes the product of everything to the left of `i` (`prefix` is updated *after* being stored, so it excludes `nums[i]`). Second pass, right to left: multiply in the product of everything to the right (`suffix`), again updating after use. No division and O(1) extra space.
        """,
        test="""
        assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
        assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
        """),
    complete('fill-product-except-self-2', 'Arrays',
        '**Product of Array Except Self**: complete the prefix/suffix passes. What goes in the blank?',
        """
        def product_except_self(nums):
            n = len(nums)
            res = [1] * n
            prefix = 1
            for i in range(n):
                res[i] = prefix
                prefix *= nums[i]
            suffix = 1
            for i in range(n - 1, -1, -1):
                res[i] *= ____
                suffix *= nums[i]
            return res
        """,
        'suffix',
        ['prefix', 'nums[i]', 'res[i - 1]'],
        """
        First pass: `res[i]` becomes the product of everything to the left of `i` (`prefix` is updated *after* being stored, so it excludes `nums[i]`). Second pass, right to left: multiply in the product of everything to the right (`suffix`), again updating after use. No division and O(1) extra space.
        """,
        test="""
        assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
        assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
        """),
    complete('fill-cycle', 'Linked List',
        "**Linked List Cycle**: complete Floyd's fast/slow pointers. What goes in the blank?",
        """
        def has_cycle(head):
            slow = fast = head
            while fast and fast.next:
                slow = slow.next
                fast = ____
                if slow is fast:
                    return True
            return False
        """,
        'fast.next.next',
        ['fast.next', 'slow.next', 'slow.next.next'],
        """
        Fast moves two nodes per step, so both `fast` and `fast.next` must exist before the double step (otherwise `None.next` crashes). If there's a cycle, the faster pointer eventually catches the slower one inside the loop: `slow is fast`. If the list ends, there's no cycle.
        """,
        test="""
        class N:
            def __init__(self, v):
                self.val, self.next = v, None

        a, b, c = N(1), N(2), N(3)
        a.next, b.next = b, c
        assert has_cycle(a) is False
        c.next = b
        assert has_cycle(a) is True
        assert has_cycle(None) is False
        d, e, f = N(4), N(5), N(6)
        d.next, e.next, f.next = e, f, d
        assert has_cycle(d) is True
        """),
    complete('fill-cycle-2', 'Linked List',
        "**Linked List Cycle**: complete Floyd's fast/slow pointers. What goes in the blank?",
        """
        def has_cycle(head):
            slow = fast = head
            while fast and ____:
                slow = slow.next
                fast = fast.next.next
                if slow is fast:
                    return True
            return False
        """,
        'fast.next',
        ['slow.next', 'fast.next.next', 'fast'],
        """
        Fast moves two nodes per step, so both `fast` and `fast.next` must exist before the double step (otherwise `None.next` crashes). If there's a cycle, the faster pointer eventually catches the slower one inside the loop: `slow is fast`. If the list ends, there's no cycle.
        """,
        test="""
        class N:
            def __init__(self, v):
                self.val, self.next = v, None

        a, b, c = N(1), N(2), N(3)
        a.next, b.next = b, c
        assert has_cycle(a) is False
        c.next = b
        assert has_cycle(a) is True
        assert has_cycle(None) is False
        d, e, f = N(4), N(5), N(6)
        d.next, e.next, f.next = e, f, d
        assert has_cycle(d) is True
        """),
    complete('fill-validate-bst', 'Trees',
        '**Validate Binary Search Tree**: complete the bounds-passing recursion. What goes in the blank?',
        """
        def is_valid_bst(root, lo=float("-inf"), hi=float("inf")):
            if not root:
                return True
            if not (lo < root.val < hi):
                return False
            return (is_valid_bst(root.left, lo, ____) and
                    is_valid_bst(root.right, root.val, hi))
        """,
        'root.val',
        ['hi', 'lo', 'root.left.val'],
        """
        Every node must fall strictly between `lo` and `hi`, bounds inherited from *all* its ancestors, not just its parent. Going left, the current value becomes the new upper bound; going right, it becomes the new lower bound. An empty tree is trivially valid.
        """,
        test="""
        class T:
            def __init__(self, val, left=None, right=None):
                self.val, self.left, self.right = val, left, right

        assert is_valid_bst(T(2, T(1), T(3))) is True
        assert is_valid_bst(T(5, T(1), T(4, T(3), T(6)))) is False
        assert is_valid_bst(T(5, T(4), T(6, T(3), T(7)))) is False
        assert is_valid_bst(None) is True
        assert is_valid_bst(T(5, T(4, None, T(6)), T(7))) is False
        """),
    complete('fill-validate-bst-2', 'Trees',
        '**Validate Binary Search Tree**: complete the bounds-passing recursion. What goes in the blank?',
        """
        def is_valid_bst(root, lo=float("-inf"), hi=float("inf")):
            if not root:
                return True
            if not (lo < root.val < ____):
                return False
            return (is_valid_bst(root.left, lo, root.val) and
                    is_valid_bst(root.right, root.val, hi))
        """,
        'hi',
        ['lo', 'root.val', 'float("inf")'],
        """
        Every node must fall strictly between `lo` and `hi`, bounds inherited from *all* its ancestors, not just its parent. Going left, the current value becomes the new upper bound; going right, it becomes the new lower bound. An empty tree is trivially valid.
        """,
        test="""
        class T:
            def __init__(self, val, left=None, right=None):
                self.val, self.left, self.right = val, left, right

        assert is_valid_bst(T(2, T(1), T(3))) is True
        assert is_valid_bst(T(5, T(1), T(4, T(3), T(6)))) is False
        assert is_valid_bst(T(5, T(4), T(6, T(3), T(7)))) is False
        assert is_valid_bst(None) is True
        assert is_valid_bst(T(5, T(4, None, T(6)), T(7))) is False
        """),
    complete('fill-koko', 'Binary Search',
        '**Koko Eating Bananas**: complete the binary search on the answer. What goes in the blank?',
        """
        def min_eating_speed(piles, h):
            lo, hi = 1, max(piles)
            while lo < hi:
                mid = (lo + hi) // 2
                hours = sum((p + mid - 1) // mid for p in piles)   # ceil(p / mid)
                if hours <= h:
                    hi = ____
                else:
                    lo = mid + 1
            return lo
        """,
        'mid',
        ['mid - 1', 'lo', 'mid + 1'],
        """
        We're looking for the *smallest* speed that finishes in time. If `mid` works, it might be the answer, so keep it: `hi = mid`. If it's too slow, discard it: `lo = mid + 1`. The loop ends when `lo == hi`, the minimal feasible speed.
        """,
        test="""
        assert min_eating_speed([3, 6, 7, 11], 8) == 4
        assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
        assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
        """),
    complete('fill-count-bits', 'Bit Manipulation',
        '**Counting Bits**: complete the DP using bit shifts. What goes in the blank?',
        """
        def count_bits(n):
            dp = [0] * (n + 1)
            for i in range(1, n + 1):
                dp[i] = dp[i ____ 1] + (i & 1)
            return dp
        """,
        '>>',
        ['<<', '-', '&'],
        """
        `i >> 1` drops the last bit of `i` (same as `i // 2`), and we've already computed its popcount. Then add back the dropped bit: `i & 1` is 1 if `i` is odd, 0 if even.
        """,
        test="""
        assert count_bits(5) == [0, 1, 1, 2, 1, 2]
        assert count_bits(0) == [0]
        assert count_bits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]
        """),
    complete('fill-count-bits-2', 'Bit Manipulation',
        '**Counting Bits**: complete the DP using bit shifts. What goes in the blank?',
        """
        def count_bits(n):
            dp = [0] * (n + 1)
            for i in range(1, n + 1):
                dp[i] = dp[i >> 1] + (i & ____)
            return dp
        """,
        '1',
        ['2', '0', 'i - 1'],
        """
        `i >> 1` drops the last bit of `i` (same as `i // 2`), and we've already computed its popcount. Then add back the dropped bit: `i & 1` is 1 if `i` is odd, 0 if even.
        """,
        test="""
        assert count_bits(5) == [0, 1, 1, 2, 1, 2]
        assert count_bits(0) == [0]
        assert count_bits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]
        """),
    complete('fill-fixed-window', 'Sliding Window',
        '**Maximum Average Subarray I**: complete the fixed-size sliding window. What goes in the blank?',
        """
        def find_max_average(nums, k):
            window = sum(nums[:k])
            best = window
            for i in range(k, len(nums)):
                window += nums[i] - nums[____]
                best = max(best, window)
            return best / k
        """,
        'i - k',
        ['i - k + 1', 'i - 1', 'k'],
        """
        Sliding the window one step right adds `nums[i]` and removes the element that just fell off the left edge, which is `k` positions behind: `nums[i - k]`. That keeps each update O(1). Divide the best *sum* by `k` at the end to get the average.
        """,
        test="""
        assert find_max_average([1, 12, -5, -6, 50, 3], 4) == 12.75
        assert find_max_average([5], 1) == 5
        """),
    complete('fill-fixed-window-2', 'Sliding Window',
        '**Maximum Average Subarray I**: complete the fixed-size sliding window. What goes in the blank?',
        """
        def find_max_average(nums, k):
            window = sum(nums[:k])
            best = window
            for i in range(k, len(nums)):
                window += nums[i] - nums[i - k]
                best = max(best, window)
            return ____
        """,
        'best / k',
        ['best / len(nums)', 'best', 'window / k'],
        """
        Sliding the window one step right adds `nums[i]` and removes the element that just fell off the left edge, which is `k` positions behind: `nums[i - k]`. That keeps each update O(1). Divide the best *sum* by `k` at the end to get the average.
        """,
        test="""
        assert find_max_average([1, 12, -5, -6, 50, 3], 4) == 12.75
        assert find_max_average([5], 1) == 5
        """),
    complete('fill-container-water', 'Two Pointers',
        '**Container With Most Water**: complete the two-pointer solution. What goes in the blank?',
        """
        def max_area(height):
            l, r = 0, len(height) - 1
            best = 0
            while l < r:
                best = max(best, (r - l) * ____)
                if height[l] < height[r]:
                    l += 1
                else:
                    r -= 1
            return best
        """,
        'min(height[l], height[r])',
        ['max(height[l], height[r])', 'height[l]', '(height[l] + height[r]) // 2'],
        """
        Water held is limited by the *shorter* wall: `min(height[l], height[r])` times the width `r - l`. Moving the taller wall inward can't increase the area (width shrinks, height is still capped by the short wall), so always move the shorter one.
        """,
        test="""
        assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
        assert max_area([1, 1]) == 1
        assert max_area([4, 3, 2, 1, 4]) == 16
        """),
    complete('fill-container-water-2', 'Two Pointers',
        '**Container With Most Water**: complete the two-pointer solution. What goes in the blank?',
        """
        def max_area(height):
            l, r = 0, len(height) - 1
            best = 0
            while l < r:
                best = max(best, (r - l) * min(height[l], height[r]))
                if height[l] ____ height[r]:
                    l += 1
                else:
                    r -= 1
            return best
        """,
        '<',
        ['>', '==', '>='],
        """
        Water held is limited by the *shorter* wall: `min(height[l], height[r])` times the width `r - l`. Moving the taller wall inward can't increase the area (width shrinks, height is still capped by the short wall), so always move the shorter one.
        """,
        test="""
        assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
        assert max_area([1, 1]) == 1
        assert max_area([4, 3, 2, 1, 4]) == 16
        """),
    complete('fill-fast-power', 'Recursion',
        '**Fast power**: complete the recursive solution that halves the exponent. What goes in the blank?',
        """
        def power(x, n):
            if n == 0:
                return 1
            half = power(x, n // 2)
            if n % 2 == 0:
                return half * ____
            return half * half * x
        """,
        'half',
        ['x', '2', 'n'],
        """
        The base case is `n == 0`. Each call solves the problem for half the exponent once, stores it in `half`, and squares it. That makes O(log n) calls. An odd exponent needs one extra factor of `x`.
        """,
        test="""
        assert power(3, 5) == 243
        assert power(2, 10) == 1024
        assert power(7, 0) == 1
        """),
    complete('fill-merge-sort', 'Sorting',
        '**Merge step**: combine two sorted lists, the heart of merge sort. What goes in the blank?',
        """
        def merge(left, right):
            out, i, j = [], 0, 0
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    out.append(left[i])
                    i += 1
                else:
                    out.append(right[j])
                    j += 1
            return out + ____
        """,
        'left[i:] + right[j:]',
        ['left + right', 'left[j:] + right[i:]', '[]'],
        """
        Each step takes the smaller front item and advances that list's index. When one list runs out, whatever is left in the other is already sorted, so append it. `<=` takes the left item on ties, which keeps the sort stable.
        """,
        test="""
        assert merge([2, 5], [1, 4]) == [1, 2, 4, 5]
        assert merge([], [1]) == [1]
        assert merge([1, 3, 3], [3]) == [1, 3, 3, 3]
        """),
    complete('fill-merge-sort-2', 'Sorting',
        '**Merge step**: combine two sorted lists, the heart of merge sort. What goes in the blank?',
        """
        def merge(left, right):
            out, i, j = [], 0, 0
            while i < len(left) and j < len(right):
                if left[i] ____ right[j]:
                    out.append(left[i])
                    i += 1
                else:
                    out.append(right[j])
                    j += 1
            return out + left[i:] + right[j:]
        """,
        '<=',
        ['>=', '>', '!='],
        """
        Each step takes the smaller front item and advances that list's index. When one list runs out, whatever is left in the other is already sorted, so append it. `<=` takes the left item on ties, which keeps the sort stable.
        """,
        test="""
        assert merge([2, 5], [1, 4]) == [1, 2, 4, 5]
        assert merge([], [1]) == [1]
        assert merge([1, 3, 3], [3]) == [1, 3, 3, 3]
        """),
    complete('fill-grid-bfs', 'Graphs',
        '**Shortest path in a grid**: complete the BFS (0 is open, 1 is a wall). What goes in the blank?',
        """
        from collections import deque

        def shortest_path(grid):
            rows, cols = len(grid), len(grid[0])
            q = deque([(0, 0, 0)])                  # row, col, steps
            seen = {(0, 0)}
            while q:
                r, c, steps = q.popleft()
                if (r, c) == (rows - 1, cols - 1):
                    return steps
                for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and ____:
                        seen.add((nr, nc))
                        q.append((nr, nc, steps + 1))
            return -1
        """,
        '(nr, nc) not in seen',
        ['(r, c) not in seen', '(nr, nc) in seen', '(nr, nc) != (0, 0)'],
        """
        BFS takes the oldest entry first (`popleft`), so cells come out in order of distance and the first arrival at the goal is the shortest. Mark a cell as seen when you add it to the queue, and each neighbor is one step further.
        """,
        test="""
        assert shortest_path([[0, 0], [1, 0]]) == 2
        assert shortest_path([[0, 1], [1, 0]]) == -1
        assert shortest_path([[0]]) == 0
        assert shortest_path([[0, 0, 1], [0, 0, 1], [1, 1, 0]]) == -1
        """),
    complete('fill-jump-game', 'Greedy',
        '**Jump Game**: complete the greedy reachability check. What goes in the blank?',
        """
        def can_jump(nums):
            farthest = 0
            for i, step in enumerate(nums):
                if i > ____:
                    return False
                farthest = max(farthest, i + step)
            return True
        """,
        'farthest',
        ['len(nums)', 'step', 'farthest + 1'],
        """
        `farthest` is the furthest index reachable so far. If the loop arrives at an index beyond it, nothing could have jumped there. Otherwise extend the reach with `i + step`.
        """,
        test="""
        assert can_jump([2, 3, 1, 1, 4]) is True
        assert can_jump([3, 2, 1, 0, 4]) is False
        assert can_jump([0]) is True
        """),
    complete('fill-jump-game-2', 'Greedy',
        '**Jump Game**: complete the greedy reachability check. What goes in the blank?',
        """
        def can_jump(nums):
            farthest = 0
            for i, step in enumerate(nums):
                if i > farthest:
                    return False
                farthest = max(farthest, ____)
            return True
        """,
        'i + step',
        ['step', 'i', 'farthest + step'],
        """
        `farthest` is the furthest index reachable so far. If the loop arrives at an index beyond it, nothing could have jumped there. Otherwise extend the reach with `i + step`.
        """,
        test="""
        assert can_jump([2, 3, 1, 1, 4]) is True
        assert can_jump([3, 2, 1, 0, 4]) is False
        assert can_jump([0]) is True
        """),
]
