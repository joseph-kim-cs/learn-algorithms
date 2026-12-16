from ._helpers import card

QUESTIONS = [
    card("fc-two-sum", "Hash Maps",
         "**Two Sum**: return indices of two numbers that add up to `target`. What's the optimal approach?",
         "One pass with a hash map from value to index: look up `target - x` before inserting `x`. O(n) time, O(n) space.",
         """
         ```
         seen = {}
         for i, x in enumerate(nums):
             if target - x in seen:
                 return [seen[target - x], i]
             seen[x] = i
         ```
         Check *before* inserting so an element can't pair with itself. If the array were sorted, two pointers would do it in O(1) space.
         """),
    card("fc-group-anagrams", "Hash Maps",
         "**Group Anagrams**: how do you bucket words that are anagrams of each other?",
         "Use a canonical key per word (sorted letters, or a 26-count tuple) in a dict of lists.",
         """
         Sorted-letters key costs O(k log k) per word of length k; a count-tuple key costs O(k). Total O(n · k).

         ```
         groups = defaultdict(list)
         for w in words:
             groups[tuple(sorted(w))].append(w)
         ```
         Note lists aren't hashable, so use a tuple or string as the key.
         """),
    card("fc-product-except-self", "Arrays",
         "**Product of Array Except Self** without division: what's the trick?",
         "Prefix products from the left, then multiply by suffix products from the right. O(n) time, O(1) extra space beyond the output.",
         """
         `res[i]` = (product of everything left of i) × (product of everything right of i).

         Pass 1: `res[i] = prefix; prefix *= nums[i]`. Pass 2 (right to left): `res[i] *= suffix; suffix *= nums[i]`.
         """),
    card("fc-move-zeroes", "Two Pointers",
         "**Move Zeroes** in place, keeping the order of the non-zeros. Technique?",
         "Two pointers: a `write` index for the next non-zero slot, and a `read` index scanning the array.",
         """
         ```
         w = 0
         for r in range(len(nums)):
             if nums[r] != 0:
                 nums[w], nums[r] = nums[r], nums[w]
                 w += 1
         ```
         O(n) time, O(1) space. The same read/write-pointer pattern solves *Remove Duplicates from Sorted Array* and *Remove Element*.
         """),
    card("fc-is-subsequence", "Two Pointers",
         "**Is Subsequence**: is `s` a subsequence of `t`? Technique?",
         "Walk `t` with one pointer; advance a second pointer in `s` whenever characters match. Success if the `s` pointer reaches the end.",
         "O(|t|) time, O(1) space. Greedy matching is optimal because taking the earliest match never hurts."),
    card("fc-container-water", "Two Pointers",
         "**Container With Most Water**: what's the O(n) approach and why is it correct?",
         "Two pointers at both ends; always move the pointer at the SHORTER line inward.",
         """
         Area = width × min(height). Moving the taller line can never help (width shrinks and the min stays capped by the shorter line), so only moving the shorter one can possibly improve the result. Track the max area seen. O(n) time, O(1) space.
         """),
    card("fc-three-sum", "Two Pointers",
         "**3Sum**: find all unique triplets that sum to 0. Outline the O(n²) solution.",
         "Sort; fix the first number `a`; use two pointers on the rest to find pairs summing to `-a`; skip duplicates.",
         """
         Sorting costs O(n log n); for each index `i` the two-pointer sweep is O(n), so O(n²) total. Skip repeated values for `i` and for the left pointer after finding a triplet, or you'll emit duplicates.

         Same skeleton works for *4Sum* (extra outer loop → O(n³)).
         """),
    card("fc-fixed-window", "Sliding Window",
         "**Maximum Average Subarray I** (fixed window of size k): how to get O(n)?",
         "Keep a running sum; add the entering element and subtract the leaving element as the window slides.",
         "`window += nums[i] - nums[i - k]`. Recomputing each window's sum from scratch would be O(n·k)."),
    card("fc-longest-substring", "Sliding Window",
         "**Longest Substring Without Repeating Characters**: outline the O(n) solution.",
         "Variable window with a map of char → last index. When `s[right]` was seen inside the window, jump `left` to just past that index.",
         """
         ```
         last, left, best = {}, 0, 0
         for right, ch in enumerate(s):
             if ch in last and last[ch] >= left:
                 left = last[ch] + 1
             last[ch] = right
             best = max(best, right - left + 1)
         ```
         """),
    card("fc-max-ones-k", "Sliding Window",
         "**Max Consecutive Ones III**: longest subarray of 1s after flipping at most k zeros. Approach?",
         "Variable window that allows at most k zeros; shrink from the left when the zero count exceeds k.",
         "Equivalent phrasing: longest subarray containing at most k zeros. Expand `right`, count zeros, `while zeros > k: shrink left`. O(n)."),
    card("fc-prefix-pivot", "Prefix Sum",
         "**Find Pivot Index** (left sum equals right sum): how to check each index in O(1)?",
         "Precompute the total; at each index, `left_sum == total - left_sum - nums[i]`.",
         "Maintain `left_sum` as you scan. No prefix array needed, so O(n) time and O(1) space."),
    card("fc-subarray-sum-k", "Prefix Sum",
         "**Subarray Sum Equals K** (with negatives): how do you count subarrays in O(n)?",
         "Running prefix sum + hash map counting prior prefix sums: add `count[prefix - k]` to the answer at each step.",
         """
         A subarray ending here sums to k iff some earlier prefix equals `prefix - k`. Seed the map with `{0: 1}` for subarrays starting at index 0. Sliding window fails here because negatives break monotonicity.
         """),
    card("fc-valid-parens", "Stack",
         "**Valid Parentheses**: how do you check brackets are balanced and correctly nested?",
         "Push openers onto a stack; on a closer, the stack top must be its matching opener. At the end the stack must be empty.",
         "O(n) time, O(n) space. Edge cases: closer with an empty stack, and leftover openers at the end."),
    card("fc-daily-temps", "Stack",
         "**Daily Temperatures**: days until a warmer temperature. What structure gives O(n)?",
         "A monotonic (decreasing) stack of indices; pop while the current temp is higher, recording `i - j`.",
         """
         ```
         for i, t in enumerate(temps):
             while stack and temps[stack[-1]] < t:
                 j = stack.pop()
                 res[j] = i - j
             stack.append(i)
         ```
         Each index is pushed and popped once: O(n).
         """),
    card("fc-reverse-list", "Linked List",
         "**Reverse Linked List**: iterative approach?",
         "Three pointers: `prev`, `cur`, `nxt`. Save `nxt`, point `cur.next` to `prev`, advance both.",
         """
         ```
         prev, cur = None, head
         while cur:
             nxt = cur.next
             cur.next = prev
             prev, cur = cur, nxt
         return prev
         ```
         O(n) time, O(1) space. Recursive version is O(n) stack.
         """),
    card("fc-fast-slow", "Linked List",
         "**Middle of the Linked List** / **Linked List Cycle**: shared technique?",
         "Fast & slow pointers: slow moves 1 step, fast moves 2.",
         """
         Middle: when fast reaches the end, slow is at the middle. Cycle: if fast ever equals slow there is a cycle (fast laps slow); if fast hits `None` there isn't. O(n) time, O(1) space.

         To find the cycle *start*: after they meet, reset one pointer to head and move both 1 step at a time; they meet at the cycle entrance.
         """),
    card("fc-merge-lists", "Linked List",
         "**Merge Two Sorted Lists**: what simplifies the pointer handling?",
         "A dummy head node; a `tail` pointer appends the smaller of the two heads each step; attach the leftover at the end.",
         "The dummy node removes the special case of an empty result list. O(m + n) time, O(1) extra space."),
    card("fc-max-depth", "Trees",
         "**Maximum Depth of Binary Tree**: recursive definition?",
         "`depth(node) = 0 if node is None else 1 + max(depth(left), depth(right))`.",
         "O(n) time, O(h) stack. BFS by levels also works: count how many levels there are."),
    card("fc-level-order", "Trees",
         "**Binary Tree Level Order Traversal**: how do you separate the levels?",
         "BFS with a queue; in each outer iteration process exactly `len(queue)` nodes (one level).",
         "Snapshot the level size *before* the inner loop, because children get appended during it. Variations (right side view, zigzag) all tweak what you record per level."),
    card("fc-validate-bst", "Trees",
         "**Validate Binary Search Tree**: what's the common mistake and the fix?",
         "Only comparing a node with its immediate children is wrong. Pass down (low, high) bounds that every node must satisfy.",
         """
         Going left tightens `high` to the parent's value; going right tightens `low`. Alternatively, an in-order traversal must be strictly increasing. O(n).
         """),
    card("fc-lca", "Trees",
         "**Lowest Common Ancestor** of two nodes in a binary tree: recursive idea?",
         "If the current node is `p` or `q`, return it. Recurse both sides; if both return non-null, the current node is the LCA; otherwise return whichever side is non-null.",
         "For a *BST* it's simpler: walk down; if both values are smaller go left, if both larger go right, otherwise this node is the split point. O(h)."),
    card("fc-num-islands", "Graphs",
         "**Number of Islands**: standard solution?",
         "Scan the grid; on each unvisited '1', run DFS/BFS to mark the whole island, and increment the count. O(m·n).",
         "Mark visited by mutating the grid ('1' → '0') or by using a set. Watch bounds checks on all four neighbors."),
    card("fc-rotting-oranges", "Graphs",
         "**Rotting Oranges**: why BFS and what do you enqueue first?",
         "Multi-source BFS: enqueue ALL initially rotten oranges; each BFS level is one minute.",
         "Count fresh oranges up front; decrement as they rot. If any fresh remain after the BFS, return -1. Otherwise the answer is the number of levels processed (minus the last empty one)."),
    card("fc-course-schedule", "Graphs",
         "**Course Schedule**: can all courses be finished given prerequisites?",
         "Detect a cycle in the directed graph: Kahn's algorithm (BFS on in-degree 0 nodes) or DFS with a 'visiting' state.",
         """
         Kahn's: compute in-degrees, queue nodes with 0, pop and decrement neighbors' in-degrees, queue new zeros. If the number processed equals the number of courses, there was no cycle. O(V + E).
         """),
    card("fc-clone-graph", "Graphs",
         "**Clone Graph**: how do you avoid infinite loops and duplicate nodes?",
         "A hash map from original node to its clone, checked before creating a node; DFS/BFS to copy neighbors.",
         "The map serves as both the `visited` set and the lookup for already-created clones."),
    card("fc-kth-largest", "Heaps",
         "**Kth Largest Element in an Array**: options and complexities?",
         "Min-heap of size k: O(n log k). Quickselect: O(n) average, O(n²) worst.",
         "Push each number; when size exceeds k, pop the smallest. The heap root is the answer. Sorting is O(n log n) and simplest."),
    card("fc-top-k-frequent", "Heaps",
         "**Top K Frequent Elements**: how do you beat O(n log n)?",
         "Count with a hash map, then bucket sort by frequency (index = count), or use a heap of size k for O(n log k).",
         "Frequencies are at most n, so an array of n+1 buckets works: walk from the highest bucket down until you've collected k elements. O(n)."),
    card("fc-binary-search-template", "Binary Search",
         "What's a reliable template for binary search, and the classic pitfalls?",
         "`while lo <= hi`, `mid = lo + (hi - lo) // 2`, then `lo = mid + 1` or `hi = mid - 1`. Return -1 (or `lo`) when it ends.",
         """
         Pitfalls: infinite loops from `lo = mid` or `hi = mid` with the wrong loop condition, and integer overflow in languages with fixed-width ints (`(lo + hi)` can overflow, which is why `lo + (hi - lo) // 2` is used).

         For "first true" searches use `while lo < hi` with `hi = mid`, `lo = mid + 1`, and return `lo`.
         """),
    card("fc-rotated-search", "Binary Search",
         "**Search in Rotated Sorted Array**: how do you decide which half to go to?",
         "At `mid`, at least one half is sorted. Check whether the target lies in the sorted half's range; if so go there, otherwise go the other way.",
         "If `nums[lo] <= nums[mid]` the left half is sorted: target in `[nums[lo], nums[mid])` → search left, else right. O(log n) (assuming distinct values)."),
    card("fc-koko", "Binary Search",
         "**Koko Eating Bananas**: what is the pattern name and search space?",
         "Binary search on the answer: speeds from 1 to `max(piles)`, feasibility check is `sum(ceil(p / speed)) <= h`.",
         "Feasibility is monotonic in speed. O(n log max(piles))."),
    card("fc-climbing-stairs", "Dynamic Programming",
         "**Climbing Stairs** (1 or 2 steps): recurrence and space?",
         "`ways[n] = ways[n-1] + ways[n-2]`. Only the last two values are needed: O(n) time, O(1) space.",
         "It's Fibonacci in disguise. Whenever a DP state depends only on the previous few states, roll variables instead of keeping the whole array."),
    card("fc-house-robber", "Dynamic Programming",
         "**House Robber**: what's the recurrence?",
         "`best[i] = max(best[i-1], best[i-2] + nums[i])`: skip this house or rob it plus the best from two back.",
         "Keep two variables: `prev` and `cur`. O(n) time, O(1) space. *House Robber II* (circular) = max of two runs: exclude the first house or exclude the last."),
    card("fc-coin-change", "Dynamic Programming",
         "**Coin Change** (fewest coins for amount): state and transition?",
         "`dp[a] = min(dp[a - c] + 1)` over coins `c <= a`; `dp[0] = 0`; unreachable = infinity. O(amount × #coins).",
         "Greedy fails for arbitrary coin sets (e.g. {1,3,4} for 6), which is why this needs DP. For *counting ways* (Coin Change II), loop coins on the outside to avoid counting permutations."),
    card("fc-lcs", "Dynamic Programming",
         "**Longest Common Subsequence**: define the DP.",
         "`dp[i][j]` = LCS of the first i chars of A and the first j of B. If they match: `dp[i-1][j-1] + 1`; else `max(dp[i-1][j], dp[i][j-1])`.",
         "O(m·n) time and space (O(min(m,n)) space if you only keep the previous row). Edit Distance is the sibling: match → `dp[i-1][j-1]`, else 1 + min(insert, delete, replace)."),
    card("fc-edit-distance", "Dynamic Programming",
         "**Edit Distance**: transition when characters differ?",
         "`dp[i][j] = 1 + min(dp[i-1][j] (delete), dp[i][j-1] (insert), dp[i-1][j-1] (replace))`.",
         "Base cases: `dp[i][0] = i` and `dp[0][j] = j`. If the characters match, `dp[i][j] = dp[i-1][j-1]`. O(m·n)."),
    card("fc-unique-paths", "Dynamic Programming",
         "**Unique Paths** (m×n grid, move right/down): recurrence and a math shortcut?",
         "`dp[i][j] = dp[i-1][j] + dp[i][j-1]`. Closed form: C(m+n-2, m-1).",
         "Every path is a sequence of (m-1) downs and (n-1) rights, and you choose where the downs go. The DP can be compressed to one row."),
    card("fc-kadane-card", "Dynamic Programming",
         "**Maximum Subarray**: Kadane's recurrence?",
         "`cur = max(x, cur + x)`; `best = max(best, cur)`. O(n) time, O(1) space.",
         "Intuition: a negative running sum can only hurt the next subarray, so drop it and restart at `x`."),
    card("fc-subsets", "Backtracking",
         "**Subsets** / **Combinations**: shape of the backtracking code?",
         "`backtrack(start, path)`: record `path`, then for `i` from `start`, append `nums[i]`, recurse with `i + 1`, pop.",
         "Passing `start` prevents reusing earlier elements and generating the same set in a different order. Record `path[:]` (a copy!). With duplicates in the input: sort, and skip `nums[i] == nums[i-1]` at the same depth."),
    card("fc-permutations", "Backtracking",
         "**Permutations**: how do you track what's already used?",
         "A `used` boolean array (or swap elements in place); at each depth try every unused element.",
         "Unlike subsets, order matters so the loop starts at 0 every time. There are n! results, O(n · n!) total work."),
    card("fc-word-search", "Backtracking",
         "**Word Search** in a grid: how do you avoid reusing a cell?",
         "DFS from each cell; mark the current cell (e.g. set to '#') before recursing into its 4 neighbors and restore it after.",
         "That mark/restore is the choose/un-choose step. Worst case O(m·n·3^L) for word length L, since after the first letter there are at most 3 unvisited neighbors."),
    card("fc-single-number", "Bit Manipulation",
         "**Single Number**: every element appears twice except one. O(1) space solution?",
         "XOR everything: `a ^ a = 0` and `a ^ 0 = a`, so pairs cancel and the singleton remains.",
         "XOR is commutative and associative, so order doesn't matter. O(n) time, O(1) space."),
    card("fc-counting-bits", "Bit Manipulation",
         "**Counting Bits**: popcount for 0..n in O(n) total.",
         "`dp[i] = dp[i >> 1] + (i & 1)`: the count for i is the count for i with the last bit removed, plus that last bit.",
         "Alternative: `dp[i] = dp[i & (i - 1)] + 1` (clearing the lowest set bit removes exactly one 1)."),
    card("fc-merge-intervals", "Intervals",
         "**Merge Intervals**: algorithm?",
         "Sort by start; keep a result list; if the next start <= last end, merge by extending the last end to `max(last_end, end)`; else append.",
         "O(n log n) for the sort, O(n) for the pass."),
    card("fc-non-overlapping", "Intervals",
         "**Non-overlapping Intervals** (min removals) / **Minimum Arrows to Burst Balloons**: greedy rule?",
         "Sort by END time; keep an interval if it starts at or after the last kept end, otherwise it's an overlap to remove.",
         "Finishing earliest leaves the most room for future intervals. Removals = total − max number of non-overlapping intervals (interval scheduling)."),
    card("fc-trie", "Trie",
         "**Implement Trie**: node structure and operations?",
         "Each node has a map of char → child and an `is_end` flag. `insert`, `search`, `startsWith` all walk one node per character: O(L).",
         "`search(w)` requires the final node to have `is_end` true; `startsWith(p)` only requires the path to exist. Use a dict per node in Python, or a 26-array in Java/C++."),
    card("fc-jump-game", "Greedy",
         "**Jump Game**: can you reach the last index? Greedy rule?",
         "Track `farthest` reachable index while scanning. If the current index exceeds `farthest`, return False.",
         "`farthest = max(farthest, i + nums[i])`. O(n) time, O(1) space. For *Jump Game II* (min jumps), think BFS levels: jump when you hit the current level's end."),
    card("fc-union-find", "Union-Find",
         "Union-Find: what are the two optimizations and what do they give you?",
         "Path compression (in `find`) and union by rank/size. Together: ~O(α(n)) per operation.",
         """
         ```
         def find(x):
             if parent[x] != x:
                 parent[x] = find(parent[x])
             return parent[x]
         ```
         Useful for *Number of Provinces*, *Redundant Connection*, Kruskal's MST, and dynamic connectivity.
         """),
    card("fc-dijkstra", "Graphs",
         "**Dijkstra's algorithm** (e.g. Network Delay Time): outline.",
         "Min-heap of `(dist, node)`. Pop the smallest; skip stale entries; relax each neighbor, pushing improved distances. O((V+E) log V).",
         "Requires non-negative weights. The `if d > dist[u]: continue` check discards outdated heap entries (lazy deletion), since Python's heap has no decrease-key."),
    card("fc-find-peak", "Binary Search",
         "**Find Peak Element**: why can binary search work on an unsorted array?",
         "Compare `nums[mid]` with `nums[mid+1]`: if increasing, a peak lies to the right; otherwise a peak lies at mid or to the left.",
         "Because the ends are treated as -∞, walking uphill must eventually hit a peak. `while lo < hi`, `lo = mid + 1` or `hi = mid`. O(log n)."),
    card("fc-big-o", "Big-O",
         "When you analyze a piece of code, how do sequential and nested loops combine?",
         "Sequential loops add (keep the biggest term). Nested loops multiply.",
         "O(n) followed by O(n) is O(n). An O(n) loop containing an O(m) loop is O(n·m). Then drop constants and smaller terms."),
    card("fc-recursion", "Recursion",
         "What two parts does every recursive function need?",
         "A base case that answers directly, and a recursive step that moves toward the base case.",
         "Time is (number of calls) × (work per call). Space includes one stack frame for each call in the deepest chain."),
    card("fc-merge-sort", "Sorting",
         "**Merge sort**: what are the steps and costs?",
         "Split in half, sort each half recursively, merge the two sorted halves. O(n log n) time, O(n) extra space.",
         "There are log n levels of splitting and each level does O(n) merging. Taking from the left on ties keeps it stable."),
]
