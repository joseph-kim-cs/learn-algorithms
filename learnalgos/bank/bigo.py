from ._helpers import bigo

STD = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)", "O(2ⁿ)"]
TIME_Q = "What is the time complexity?"

QUESTIONS = [
    bigo("bigo-single-loop", "Loops", TIME_Q,
         """
         def total(nums):
             s = 0
             for x in nums:
                 s += x
             return s
         """,
         STD, "O(n)",
         "One pass over `n` elements with constant work per element is O(n)."),
    bigo("bigo-nested-loops", "Loops", TIME_Q,
         """
         def count_pairs(nums):
             n = len(nums)
             count = 0
             for i in range(n):
                 for j in range(n):
                     if nums[i] + nums[j] == 0:
                         count += 1
             return count
         """,
         STD, "O(n²)",
         "The inner loop runs `n` times for each of the `n` outer iterations: n × n = n²."),
    bigo("bigo-triangular", "Loops", TIME_Q,
         """
         def has_duplicate(nums):
             n = len(nums)
             for i in range(n):
                 for j in range(i + 1, n):
                     if nums[i] == nums[j]:
                         return True
             return False
         """,
         STD, "O(n²)",
         """
         The inner loop runs n-1, n-2, ..., 1, 0 times, totalling n(n-1)/2 comparisons. Constants and lower-order terms drop, leaving O(n²). Being "half of n²" doesn't change the class.

         A hash set does this in O(n) time (trading O(n) space).
         """),
    bigo("bigo-halving-loop", "Loops", TIME_Q,
         """
         def count_steps(n):
             steps = 0
             i = 1
             while i < n:
                 i *= 2
                 steps += 1
             return steps
         """,
         STD, "O(log n)",
         "`i` doubles each time: 1, 2, 4, 8, ... It reaches `n` after log₂(n) iterations. Anything that repeatedly halves or doubles is logarithmic."),
    bigo("bigo-n-log-n-loop", "Loops", TIME_Q,
         """
         def work(n):
             for i in range(n):
                 j = 1
                 while j < n:
                     j *= 2
         """,
         STD, "O(n log n)",
         "The outer loop runs `n` times. Each iteration the inner loop doubles `j` up to `n`: log n steps. Multiply: n · log n."),
    bigo("bigo-sequential", "Loops", TIME_Q,
         """
         def work(nums):
             for x in nums:
                 print(x)
             for x in nums:
                 print(x * 2)
         """,
         STD, "O(n)",
         "Sequential loops *add*: n + n = 2n, which is O(n). Only nested loops multiply."),
    bigo("bigo-sqrt", "Loops", TIME_Q,
         """
         def is_prime(n):
             if n < 2:
                 return False
             i = 2
             while i * i <= n:
                 if n % i == 0:
                     return False
                 i += 1
             return True
         """,
         ["O(1)", "O(log n)", "O(√n)", "O(n)", "O(n²)"], "O(√n)",
         "The loop stops when `i² > n`, i.e. after about √n iterations. This trial-division bound is why you only test divisors up to √n."),
    bigo("bigo-halving-sum", "Loops", TIME_Q,
         """
         def work(n):
             i = n
             while i >= 1:
                 for _ in range(i):
                     pass
                 i //= 2
         """,
         STD, "O(n)",
         """
         The inner loop runs n, then n/2, then n/4, ... times. That's a geometric series: n + n/2 + n/4 + ... < 2n. So the total is O(n), not O(n log n) as the nested-loop shape might suggest.

         The same math explains why building a heap is O(n).
         """),
    bigo("bigo-binary-search", "Searching", TIME_Q,
         """
         def search(nums, target):
             lo, hi = 0, len(nums) - 1
             while lo <= hi:
                 mid = (lo + hi) // 2
                 if nums[mid] == target:
                     return mid
                 if nums[mid] < target:
                     lo = mid + 1
                 else:
                     hi = mid - 1
             return -1
         """,
         STD, "O(log n)",
         "Each iteration halves the remaining range, so at most log₂(n) + 1 iterations. Space is O(1)."),
    bigo("bigo-fib-naive", "Recursion", TIME_Q,
         """
         def fib(n):
             if n <= 1:
                 return n
             return fib(n - 1) + fib(n - 2)
         """,
         STD, "O(2ⁿ)",
         """
         Each call spawns two more, and the depth is about n, so the call tree has roughly 2ⁿ nodes. (The tight bound is φⁿ ≈ 1.618ⁿ, but O(2ⁿ) is the standard answer.)

         The subproblems overlap massively, which is the signal to use memoization.
         """),
    bigo("bigo-fib-memo", "Recursion", "What is the time complexity of this memoized version?",
         """
         def fib(n, memo={}):
             if n <= 1:
                 return n
             if n not in memo:
                 memo[n] = fib(n - 1) + fib(n - 2)
             return memo[n]
         """,
         STD, "O(n)",
         "Each value from 0 to n is computed once and then looked up in O(1). That's n subproblems with O(1) work each: O(n) time. Space is O(n) for the memo plus O(n) recursion depth."),
    bigo("bigo-merge-sort", "Recurrences", "What does the recurrence T(n) = 2T(n/2) + O(n) solve to? (merge sort)",
         None, STD, "O(n log n)",
         """
         Two half-size subproblems plus linear merge work. There are log n levels in the recursion tree, and every level does O(n) total work: n log n.

         Master theorem case 2: a=2, b=2, f(n)=n = n^(log_b a).
         """),
    bigo("bigo-binary-recurrence", "Recurrences", "What does T(n) = T(n/2) + O(1) solve to? (binary search)",
         None, STD, "O(log n)",
         "One half-size subproblem plus constant work: log n levels × O(1) each."),
    bigo("bigo-tree-recurrence", "Recurrences", "What does T(n) = 2T(n/2) + O(1) solve to?",
         None, STD, "O(n)",
         """
         Two half-size subproblems with only constant work at each node. The recursion tree has about 2n nodes in total, each doing O(1) work: O(n). (Master theorem case 1.)

         This is the cost of a plain tree traversal like computing the height of a balanced tree.
         """),
    bigo("bigo-linear-recurrence", "Recurrences", "What does T(n) = T(n-1) + O(n) solve to?",
         None, STD, "O(n²)",
         "Unrolling gives n + (n-1) + ... + 1 = n(n+1)/2 = O(n²). This is quicksort's worst case, or repeatedly scanning to find a max in selection sort."),
    bigo("bigo-heapify", "Heaps", "How long does `heapq.heapify(nums)` take on n items?",
         None, STD, "O(n)",
         """
         Building a heap bottom-up is O(n), not O(n log n). Most nodes are near the leaves and sift down only a level or two: the total cost is the series n/2·1 + n/4·2 + n/8·3 + ... = O(n).

         Pushing n items one at a time *is* O(n log n).
         """),
    bigo("bigo-heap-pushes", "Heaps", TIME_Q,
         """
         import heapq

         def top_k(nums, k):
             heap = []
             for x in nums:
                 heapq.heappush(heap, x)
                 if len(heap) > k:
                     heapq.heappop(heap)
             return heap
         """,
         ["O(n)", "O(n log k)", "O(n log n)", "O(k log n)", "O(n²)"], "O(n log k)",
         "The heap never exceeds k+1 elements, so each push/pop costs O(log k). Doing that for n items: O(n log k). That's better than sorting (O(n log n)) when k is small. Space: O(k)."),
    bigo("bigo-list-pop0", "Data Structures", "What is the time complexity of draining a Python list this way?",
         """
         def drain(items):
             while items:
                 items.pop(0)
         """,
         STD, "O(n²)",
         "`list.pop(0)` shifts every remaining element left: O(n) per call, times n calls. Use `collections.deque.popleft()` (O(1)) to make it O(n)."),
    bigo("bigo-string-concat", "Data Structures", "In Java (immutable strings), what is the time complexity of building a string this way?",
         """
         String s = "";
         for (int i = 0; i < n; i++) {
             s = s + "x";
         }
         """,
         STD, "O(n²)",
         "Every `+` allocates a new string and copies all existing characters: 1 + 2 + ... + n = O(n²). A `StringBuilder` (or `''.join(parts)` in Python) is O(n)."),
    bigo("bigo-sort-then-scan", "Sorting", TIME_Q,
         """
         def has_duplicate(nums):
             nums = sorted(nums)
             for i in range(1, len(nums)):
                 if nums[i] == nums[i - 1]:
                     return True
             return False
         """,
         STD, "O(n log n)",
         "Sorting is O(n log n); the scan afterwards is O(n). The sum is dominated by the sort. (A set would give O(n) time at the cost of O(n) space.)"),
    bigo("bigo-sort-in-loop", "Sorting", TIME_Q,
         """
         def work(arr):
             for _ in range(len(arr)):
                 sorted(arr)
         """,
         ["O(n log n)", "O(n²)", "O(n² log n)", "O(n³)", "O(2ⁿ)"], "O(n² log n)",
         "Each `sorted` call is O(n log n) and it runs n times: n · n log n = O(n² log n)."),
    bigo("bigo-dfs-space", "Space Complexity", "What is the space complexity (call stack) of recursive DFS on a binary tree of height h?",
         None, ["O(1)", "O(log n) always", "O(h)", "O(n) always", "O(n²)"], "O(h)",
         "The recursion stack holds one frame per level on the current root-to-node path: O(h). For a balanced tree h = log n; for a skewed tree h = n."),
    bigo("bigo-bfs-space", "Space Complexity", "What is the worst-case space complexity of BFS on a graph with V vertices and E edges?",
         None, ["O(1)", "O(log V)", "O(V)", "O(E²)", "O(V·E)"], "O(V)",
         "The queue plus the visited set hold at most every vertex once: O(V). (Storing the adjacency list itself is O(V + E), but that's the input.)"),
    bigo("bigo-graph-traversal", "Graphs", "What is the time complexity of BFS/DFS on a graph stored as an adjacency list?",
         None, ["O(V)", "O(E)", "O(V + E)", "O(V · E)", "O(V²) always"], "O(V + E)",
         "Every vertex is enqueued/visited once (V) and every edge is examined once (or twice if undirected): O(V + E). With an adjacency *matrix*, finding neighbors costs O(V) per vertex, so O(V²)."),
    bigo("bigo-dijkstra", "Graphs", "What is the time complexity of Dijkstra's algorithm with a binary heap?",
         None, ["O(V + E)", "O((V + E) log V)", "O(V·E)", "O(V³)", "O(E²)"], "O((V + E) log V)",
         "Each edge relaxation may push onto the heap (O(log V)), and each vertex is popped. Total: O((V + E) log V), often written O(E log V) for connected graphs."),
    bigo("bigo-subsets", "Backtracking", "What is the time complexity of generating every subset of n elements and copying each into the result?",
         """
         def subsets(nums):
             res = []
             def bt(i, path):
                 if i == len(nums):
                     res.append(path[:])
                     return
                 bt(i + 1, path)
                 path.append(nums[i])
                 bt(i + 1, path)
                 path.pop()
             bt(0, [])
             return res
         """,
         ["O(n²)", "O(2ⁿ)", "O(n · 2ⁿ)", "O(n!)", "O(n · n!)"], "O(n · 2ⁿ)",
         "There are 2ⁿ subsets and each copy costs up to O(n). Just counting them is Θ(2ⁿ); output-sensitive total work is O(n · 2ⁿ)."),
    bigo("bigo-permutations", "Backtracking", "How many results (and roughly how much total work) does generating all permutations of n distinct items take?",
         None, ["O(n²)", "O(2ⁿ)", "O(n · 2ⁿ)", "O(n!) results, O(n · n!) work", "O(nⁿ)"], "O(n!) results, O(n · n!) work",
         "There are n! orderings (n choices, then n-1, ...). Copying each result costs O(n), giving O(n · n!) total. Factorial growth means n beyond ~10 is impractical."),
    bigo("bigo-dp-grid", "Dynamic Programming", TIME_Q + " (m rows, n columns)",
         """
         def unique_paths(m, n):
             dp = [[1] * n for _ in range(m)]
             for i in range(1, m):
                 for j in range(1, n):
                     dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
             return dp[m - 1][n - 1]
         """,
         ["O(m + n)", "O(m · n)", "O(m · n²)", "O(2^(m+n))", "O(log(m · n))"], "O(m · n)",
         "The table has m·n cells, each filled with O(1) work. Space is also O(m·n), but since each row depends only on the previous one, it can be reduced to O(n)."),
    bigo("bigo-lcs", "Dynamic Programming", "What is the time complexity of the standard Longest Common Subsequence DP for strings of lengths m and n?",
         None, ["O(m + n)", "O(max(m, n))", "O(m · n)", "O(2^m)", "O(m · n · min(m, n))"], "O(m · n)",
         "One table cell per pair (i, j), each computed in O(1) from three neighbors."),
    bigo("bigo-dynamic-array", "Data Structures", "What is the amortized cost of `list.append` in Python?",
         None, ["O(1)", "O(log n)", "O(n)", "O(n log n)"], "O(1)",
         "The array occasionally doubles (copying n items) but that cost is spread across the n cheap appends before it. Total for n appends is O(n), so O(1) amortized each. A single append can still cost O(n) in the worst case."),
    bigo("bigo-two-vars", "Loops", TIME_Q,
         """
         def work(a, b):
             for x in a:
                 for y in b:
                     print(x, y)
         """,
         ["O(a)", "O(a + b)", "O(a · b)", "O(max(a, b))", "O(a²)"], "O(a · b)",
         "When two inputs have different sizes, keep them as separate variables. Nested loops multiply: O(len(a) · len(b)). Don't collapse to O(n²) unless they are the same size."),
    bigo("bigo-trie-insert", "Trie", "What is the time complexity of inserting one word of length L into a trie?",
         None, ["O(1)", "O(L)", "O(L²)", "O(N) where N = words stored", "O(L log N)"], "O(L)",
         "One node hop per character, independent of how many words are already stored."),
    bigo("bigo-quickselect", "Sorting", "What is the average-case time complexity of Quickselect (finding the k-th smallest element)?",
         None, ["O(log n)", "O(n)", "O(n log n)", "O(n²)"], "O(n)",
         "Each partition step costs O(n) but only recurses into ONE side: n + n/2 + n/4 + ... = O(n) on average. The worst case is O(n²) with unlucky pivots (fixed by random pivots or median-of-medians)."),
    bigo("bigo-floyd-warshall", "Graphs", "What is the time complexity of Floyd-Warshall (all-pairs shortest paths)?",
         None, ["O(V²)", "O(V² log V)", "O(V³)", "O(V · E log V)", "O(2^V)"], "O(V³)",
         "Three nested loops over vertices (k, i, j), with O(1) work in the middle. Fine for V up to a few hundred."),
    bigo("bigo-hash-loop", "Hash Tables", TIME_Q + " (average case)",
         """
         def two_sum(nums, target):
             seen = {}
             for i, x in enumerate(nums):
                 if target - x in seen:
                     return [seen[target - x], i]
                 seen[x] = i
         """,
         STD, "O(n)",
         "One pass, with average O(1) dictionary lookups and inserts. Space is O(n) for `seen`. Compare with the brute-force nested loop: O(n²) time, O(1) space."),
]
