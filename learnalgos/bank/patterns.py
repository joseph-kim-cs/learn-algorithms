"""Pattern recognition: the core LeetCode patterns, as multiple choice."""
from ._helpers import mcq

QUESTIONS = [
    mcq('fc-two-sum', 'Hash Maps',
        """
        **Two Sum**: return indices of two numbers that add up to `target`. What's the optimal approach?
        """,
        'One pass with a hash map, looking up `target - x` before storing `x`',
        ['Sort the array, then run two pointers and return their new positions',
         'Two nested loops that test every pair of indices for the sum',
         'One pass with a set, storing `target - x` and returning the value'],
        """
        One pass with a hash map from value to index: look up `target - x` before inserting `x`. O(n) time, O(n) space.

        ```
        seen = {}
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen[target - x], i]
            seen[x] = i
        ```
        Check *before* inserting so an element can't pair with itself. If the array were sorted, two pointers would do it in O(1) space.
        """),
    mcq('fc-group-anagrams', 'Hash Maps',
        """
        **Group Anagrams**: how do you bucket words that are anagrams of each other?
        """,
        "Key a dict of lists by each word's sorted letters",
        ["Key a dict of lists by each word's length and first letter",
         'Compare every pair of words and merge the ones that match',
         "Key a dict of lists by the sum of each word's character codes"],
        """
        Use a canonical key per word (sorted letters, or a 26-count tuple) in a dict of lists.

        Sorted-letters key costs O(k log k) per word of length k; a count-tuple key costs O(k). Total O(n · k).

        ```
        groups = defaultdict(list)
        for w in words:
            groups[tuple(sorted(w))].append(w)
        ```
        Note lists aren't hashable, so use a tuple or string as the key.
        """),
    mcq('fc-product-except-self', 'Arrays',
        """
        **Product of Array Except Self** without division: what's the trick?
        """,
        'Multiply a left-to-right prefix product by a right-to-left suffix product',
        ['Multiply all the values, then divide the total by each element',
         'For each index, loop over the array and multiply the other values',
         'Sort the values, then multiply running products from the largest down'],
        """
        Prefix products from the left, then multiply by suffix products from the right. O(n) time, O(1) extra space beyond the output.

        `res[i]` = (product of everything left of i) × (product of everything right of i).

        Pass 1: `res[i] = prefix; prefix *= nums[i]`. Pass 2 (right to left): `res[i] *= suffix; suffix *= nums[i]`.
        """),
    mcq('fc-move-zeroes', 'Two Pointers',
        """
        **Move Zeroes** in place, keeping the order of the non-zeros. Technique?
        """,
        'A read pointer scans, and a write pointer marks the next non-zero slot',
        ['Sort the array so that all of the zeros end up after the other values',
         'Pointers at both ends swap zeros with whatever sits at the right end',
         'Delete each zero with `pop` as you find it and append it at the end'],
        """
        Two pointers: a `write` index for the next non-zero slot, and a `read` index scanning the array.

        ```
        w = 0
        for r in range(len(nums)):
            if nums[r] != 0:
                nums[w], nums[r] = nums[r], nums[w]
                w += 1
        ```
        O(n) time, O(1) space. The same read/write-pointer pattern solves *Remove Duplicates from Sorted Array* and *Remove Element*.
        """),
    mcq('fc-is-subsequence', 'Two Pointers',
        """
        **Is Subsequence**: is `s` a subsequence of `t`? Technique?
        """,
        'Scan `t` once, advancing a pointer in `s` on each matching character',
        ['Sort both strings, then check that `s` is a prefix of the sorted `t`',
         "Put `t`'s characters in a set and check that every `s` character is in it",
         'Slide a window of length `len(s)` over `t`, looking for an exact match'],
        """
        Walk `t` with one pointer; advance a second pointer in `s` whenever characters match. Success if the `s` pointer reaches the end.

        O(|t|) time, O(1) space. Greedy matching is optimal because taking the earliest match never hurts.
        """),
    mcq('fc-container-water', 'Two Pointers',
        """
        **Container With Most Water**: what's the O(n) approach?
        """,
        'Start at both ends and move the pointer at the shorter line inward',
        ['Start at both ends and move the pointer at the taller line inward',
         'Start at both ends and always move both pointers inward together',
         'Fix the tallest line and try pairing it with every other line'],
        """
        Two pointers at both ends; always move the pointer at the SHORTER line inward.

        Area = width × min(height). Moving the taller line can never help (width shrinks and the min stays capped by the shorter line), so only moving the shorter one can possibly improve the result. Track the max area seen. O(n) time, O(1) space.
        """),
    mcq('fc-three-sum', 'Two Pointers',
        """
        **3Sum**: find all unique triplets that sum to 0. Outline the O(n²) solution.
        """,
        'Sort, fix one number, then two-pointer the rest, skipping duplicates',
        ['Sort, fix two numbers, then binary search for the third without skipping',
         'Use three nested loops and keep the unique triplets in a set',
         'Put all values in a set, then slide a window of size three across it'],
        """
        Sort; fix the first number `a`; use two pointers on the rest to find pairs summing to `-a`; skip duplicates.

        Sorting costs O(n log n); for each index `i` the two-pointer sweep is O(n), so O(n²) total. Skip repeated values for `i` and for the left pointer after finding a triplet, or you'll emit duplicates.

        Same skeleton works for *4Sum* (extra outer loop → O(n³)).
        """),
    mcq('fc-fixed-window', 'Sliding Window',
        """
        **Maximum Average Subarray I** (fixed window of size k): how to get O(n)?
        """,
        'Keep a running sum: add the entering element, subtract the leaving one',
        ['Recompute the sum of all k elements each time the window moves',
         'Sort the array, then take the sum of the last k elements',
         'Keep a running maximum and multiply it by k at each position'],
        """
        Keep a running sum; add the entering element and subtract the leaving element as the window slides.

        `window += nums[i] - nums[i - k]`. Recomputing each window's sum from scratch would be O(n·k).
        """),
    mcq('fc-longest-substring', 'Sliding Window',
        """
        **Longest Substring Without Repeating Characters**: outline the O(n) solution.
        """,
        'Grow a window, and on a repeat jump `left` past its last index',
        ['Grow a window, and on a repeat reset `left` back to the start',
         'Grow a window, and on a repeat shrink `right` back to `left`',
         'Count each letter once and return the number of distinct characters'],
        """
        Variable window with a map of char → last index. When `s[right]` was seen inside the window, jump `left` to just past that index.

        ```
        last, left, best = {}, 0, 0
        for right, ch in enumerate(s):
            if ch in last and last[ch] >= left:
                left = last[ch] + 1
            last[ch] = right
            best = max(best, right - left + 1)
        ```
        """),
    mcq('fc-max-ones-k', 'Sliding Window',
        """
        **Max Consecutive Ones III**: longest subarray of 1s after flipping at most k zeros. Approach?
        """,
        'Grow a window, shrinking from the left while it holds more than k zeros',
        ['Flip the first k zeros, then count the longest run of ones',
         'Sort the array so the ones are together, then add k to their count',
         'Grow a window, restarting it from empty whenever it meets a zero'],
        """
        Variable window that allows at most k zeros; shrink from the left when the zero count exceeds k.

        Equivalent phrasing: longest subarray containing at most k zeros. Expand `right`, count zeros, `while zeros > k: shrink left`. O(n).
        """),
    mcq('fc-prefix-pivot', 'Prefix Sum',
        """
        **Find Pivot Index** (left sum equals right sum): how to check each index in O(1)?
        """,
        'Check `left_sum == total - left_sum - nums[i]` while scanning',
        ['Check `left_sum == total - left_sum` while scanning the array',
         'Sum both sides again from scratch at every index you try',
         'Sort the array and compare the two halves around the middle'],
        """
        Precompute the total; at each index, `left_sum == total - left_sum - nums[i]`.

        Maintain `left_sum` as you scan. No prefix array needed, so O(n) time and O(1) space.
        """),
    mcq('fc-subarray-sum-k', 'Prefix Sum',
        """
        **Subarray Sum Equals K** (with negatives): how do you count subarrays in O(n)?
        """,
        'Keep running prefix sums in a hash map and count `prefix - k`',
        ['Grow and shrink a sliding window until its sum equals `k`',
         'Sort the values, then use two pointers that move inward',
         'Keep a running sum and reset it to zero whenever it exceeds `k`'],
        """
        Running prefix sum + hash map counting prior prefix sums: add `count[prefix - k]` to the answer at each step.

        A subarray ending here sums to k iff some earlier prefix equals `prefix - k`. Seed the map with `{0: 1}` for subarrays starting at index 0. Sliding window fails here because negatives break monotonicity.
        """),
    mcq('fc-valid-parens', 'Stack',
        """
        **Valid Parentheses**: how do you check brackets are balanced and correctly nested?
        """,
        'Push openers; each closer must match the popped top, and end empty',
        ['Count openers and closers and check that the two totals are equal',
         'Push openers; each closer pops the top without comparing the type',
         'Compare the first and last characters, then move both ends inward'],
        """
        Push openers onto a stack; on a closer, the stack top must be its matching opener. At the end the stack must be empty.

        O(n) time, O(n) space. Edge cases: closer with an empty stack, and leftover openers at the end.
        """),
    mcq('fc-daily-temps', 'Stack',
        """
        **Daily Temperatures**: days until a warmer temperature. What structure gives O(n)?
        """,
        'A decreasing stack of indices, popped when a warmer day arrives',
        ['A min-heap of all temperatures, popped once for every new day',
         'A queue of indices, popped from the front on each new day',
         'A sorted list of temperatures, binary searched for each day'],
        """
        A monotonic (decreasing) stack of indices; pop while the current temp is higher, recording `i - j`.

        ```
        for i, t in enumerate(temps):
            while stack and temps[stack[-1]] < t:
                j = stack.pop()
                res[j] = i - j
            stack.append(i)
        ```
        Each index is pushed and popped once: O(n).
        """),
    mcq('fc-reverse-list', 'Linked List',
        """
        **Reverse Linked List**: iterative approach?
        """,
        'Save `cur.next`, point `cur.next` at `prev`, then advance both',
        ['Point `cur.next` at `prev`, save `cur.next`, then advance both',
         'Swap the values of the head and tail nodes, then move inward',
         'Set `head.next` to `None` and return the last node you visit'],
        """
        Three pointers: `prev`, `cur`, `nxt`. Save `nxt`, point `cur.next` to `prev`, advance both.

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
    mcq('fc-fast-slow', 'Linked List',
        """
        **Middle of the Linked List** / **Linked List Cycle**: shared technique?
        """,
        'Fast and slow pointers, moving two steps and one step',
        ['Two pointers that start at the two ends and move inward',
         'A stack that records every node so you can walk back',
         "A hash map from each node's value to its position"],
        """
        Fast & slow pointers: slow moves 1 step, fast moves 2.

        Middle: when fast reaches the end, slow is at the middle. Cycle: if fast ever equals slow there is a cycle (fast laps slow); if fast hits `None` there isn't. O(n) time, O(1) space.

        To find the cycle *start*: after they meet, reset one pointer to head and move both 1 step at a time; they meet at the cycle entrance.
        """),
    mcq('fc-merge-lists', 'Linked List',
        """
        **Merge Two Sorted Lists**: what simplifies the pointer handling?
        """,
        'Start from a dummy head and append the smaller node each step',
        ['Copy both lists into one array, sort it, and rebuild the list',
         'Link the end of the first list to the head of the second one',
         'Alternate one node from each list without comparing values'],
        """
        A dummy head node; a `tail` pointer appends the smaller of the two heads each step; attach the leftover at the end.

        The dummy node removes the special case of an empty result list. O(m + n) time, O(1) extra space.
        """),
    mcq('fc-max-depth', 'Trees',
        """
        **Maximum Depth of Binary Tree**: recursive definition?
        """,
        'Return 0 for an empty node, else 1 plus the larger child depth',
        ['Return 1 for an empty node, else 1 plus both child depths',
         'Return 0 for a leaf node, else the smaller of the child depths',
         'Count every node in the tree and take log base 2 of that'],
        """
        `depth(node) = 0 if node is None else 1 + max(depth(left), depth(right))`.

        O(n) time, O(h) stack. BFS by levels also works: count how many levels there are.
        """),
    mcq('fc-level-order', 'Trees',
        """
        **Binary Tree Level Order Traversal**: how do you separate the levels?
        """,
        'In each BFS round, process exactly `len(queue)` nodes',
        ['In each BFS round, process nodes until the queue is empty',
         'Run an in-order DFS and start a new list at each leaf',
         'Use a stack and start a new list each time you pop'],
        """
        BFS with a queue; in each outer iteration process exactly `len(queue)` nodes (one level).

        Snapshot the level size *before* the inner loop, because children get appended during it. Variations (right side view, zigzag) all tweak what you record per level.
        """),
    mcq('fc-validate-bst', 'Trees',
        """
        **Validate Binary Search Tree**: which check is correct?
        """,
        'Pass `(low, high)` bounds down that every node must satisfy',
        ['Check that each node is larger than its left and smaller than its right child',
         'Check that a level order traversal visits the values in order',
         'Check that the root is the median of all the values in the tree'],
        """
        Only comparing a node with its immediate children is wrong. Pass down (low, high) bounds that every node must satisfy.

        Going left tightens `high` to the parent's value; going right tightens `low`. Alternatively, an in-order traversal must be strictly increasing. O(n).
        """),
    mcq('fc-lca', 'Trees',
        """
        **Lowest Common Ancestor**: recursing from the root, which node is the answer (when neither `p` nor `q` contains the other)?
        """,
        'The node where the two searches come back from different sides',
        ['The first node whose value lies closest to the average of both',
         'The deepest leaf that is reachable from either of the two nodes',
         'The root, since every node in the tree descends from it'],
        """
        If the current node is `p` or `q`, return it. Recurse both sides; if both return non-null, the current node is the LCA; otherwise return whichever side is non-null.

        For a *BST* it's simpler: walk down; if both values are smaller go left, if both larger go right, otherwise this node is the split point. O(h).
        """),
    mcq('fc-num-islands', 'Graphs',
        """
        **Number of Islands**: standard solution?
        """,
        'Flood-fill from each unvisited land cell and count the starts',
        ['Count every land cell that has at least one water neighbor',
         'Count the rows that contain land and add the columns that do',
         'Run one BFS from the top-left cell and count the levels'],
        """
        Scan the grid; on each unvisited '1', run DFS/BFS to mark the whole island, and increment the count. O(m·n).

        Mark visited by mutating the grid ('1' → '0') or by using a set. Watch bounds checks on all four neighbors.
        """),
    mcq('fc-rotting-oranges', 'Graphs',
        """
        **Rotting Oranges**: why BFS and what do you enqueue first?
        """,
        'BFS starting with every rotten orange in the queue at once',
        ['DFS from the first rotten orange, then from each of the others',
         'BFS from each fresh orange separately, keeping the largest distance',
         'Sort the rotten oranges by position and simulate them in order'],
        """
        Multi-source BFS: enqueue ALL initially rotten oranges; each BFS level is one minute.

        Count fresh oranges up front; decrement as they rot. If any fresh remain after the BFS, return -1. Otherwise the answer is the number of levels processed (minus the last empty one).
        """),
    mcq('fc-course-schedule', 'Graphs',
        """
        **Course Schedule**: how do you decide whether all courses can be finished?
        """,
        'Check that the prerequisite graph has no directed cycle',
        ['Check that the prerequisite graph is connected as one piece',
         'Check that there are fewer prerequisites than there are courses',
         'Check that every course has at least one prerequisite listed'],
        """
        Detect a cycle in the directed graph: Kahn's algorithm (BFS on in-degree 0 nodes) or DFS with a 'visiting' state.

        Kahn's: compute in-degrees, queue nodes with 0, pop and decrement neighbors' in-degrees, queue new zeros. If the number processed equals the number of courses, there was no cycle. O(V + E).
        """),
    mcq('fc-clone-graph', 'Graphs',
        """
        **Clone Graph**: how do you avoid infinite loops and duplicate copies?
        """,
        'Keep a map from each original node to its copy',
        ['Keep a set of node values that have been seen',
         'Keep a counter and stop after copying n nodes',
         'Keep a stack of copies and pop when a cycle appears'],
        """
        A hash map from original node to its clone, checked before creating a node; DFS/BFS to copy neighbors.

        The map serves as both the `visited` set and the lookup for already-created clones.
        """),
    mcq('fc-kth-largest', 'Heaps',
        """
        **Kth Largest Element**: which method runs in O(n log k)?
        """,
        'Keep a min-heap of size k and read its root',
        ['Keep a max-heap of size k and read its root',
         'Keep a min-heap of all n values and pop k times',
         'Keep the first k values and sort them at the end'],
        """
        Min-heap of size k: O(n log k). Quickselect: O(n) average, O(n²) worst.

        Push each number; when size exceeds k, pop the smallest. The heap root is the answer. Sorting is O(n log n) and simplest.
        """),
    mcq('fc-top-k-frequent', 'Heaps',
        """
        **Top K Frequent Elements**: which approach runs in O(n)?
        """,
        'Count with a hash map, then bucket the values by frequency',
        ['Count with a hash map, then sort all the values themselves',
         'Sort the input, then return the first k distinct values',
         'Keep a max-heap of size k keyed on the values themselves'],
        """
        Count with a hash map, then bucket sort by frequency (index = count), or use a heap of size k for O(n log k).

        Frequencies are at most n, so an array of n+1 buckets works: walk from the highest bucket down until you've collected k elements. O(n).
        """),
    mcq('fc-binary-search-template', 'Binary Search',
        """
        Which binary search loop is correct when `[lo, hi]` is inclusive and `mid` has just been ruled out?
        """,
        '`while lo <= hi`, then `lo = mid + 1` or `hi = mid - 1`',
        ['`while lo <= hi`, then `lo = mid` or `hi = mid`',
         '`while lo < hi`, then `lo = mid` or `hi = mid - 1`',
         '`while lo != hi`, then `lo = mid + 1` or `hi = mid - 1`'],
        """
        `while lo <= hi`, `mid = lo + (hi - lo) // 2`, then `lo = mid + 1` or `hi = mid - 1`. Return -1 (or `lo`) when it ends.

        Pitfalls: infinite loops from `lo = mid` or `hi = mid` with the wrong loop condition, and integer overflow in languages with fixed-width ints (`(lo + hi)` can overflow, which is why `lo + (hi - lo) // 2` is used).

        For "first true" searches use `while lo < hi` with `hi = mid`, `lo = mid + 1`, and return `lo`.
        """),
    mcq('fc-rotated-search', 'Binary Search',
        """
        **Search in Rotated Sorted Array**: how do you choose which half to search?
        """,
        'Find the sorted half, and go there only if the target is in its range',
        ['Always go toward the half that holds the smaller middle value',
         'Sort the array again first, then run an ordinary binary search',
         'Compare the target with `mid` and move as in a sorted array'],
        """
        At `mid`, at least one half is sorted. Check whether the target lies in the sorted half's range; if so go there, otherwise go the other way.

        If `nums[lo] <= nums[mid]` the left half is sorted: target in `[nums[lo], nums[mid])` → search left, else right. O(log n) (assuming distinct values).
        """),
    mcq('fc-koko', 'Binary Search',
        """
        **Koko Eating Bananas**: what is the approach?
        """,
        'Binary search the eating speed, testing each speed for feasibility',
        ['Binary search the sorted piles for the one equal to the hours',
         'Try the largest pile size and subtract one until it fails',
         'Divide the total bananas by the hours and round it down'],
        """
        Binary search on the answer: speeds from 1 to `max(piles)`, feasibility check is `sum(ceil(p / speed)) <= h`.

        Feasibility is monotonic in speed. O(n log max(piles)).
        """),
    mcq('fc-climbing-stairs', 'Dynamic Programming',
        """
        **Climbing Stairs** (1 or 2 steps at a time): what is the recurrence?
        """,
        '`ways[n] = ways[n-1] + ways[n-2]`, keeping two values',
        ['`ways[n] = ways[n-1] * ways[n-2]`, keeping two values',
         '`ways[n] = 2 * ways[n-1]`, keeping one value',
         '`ways[n] = ways[n-1] + n`, keeping one value'],
        """
        `ways[n] = ways[n-1] + ways[n-2]`. Only the last two values are needed: O(n) time, O(1) space.

        It's Fibonacci in disguise. Whenever a DP state depends only on the previous few states, roll variables instead of keeping the whole array.
        """),
    mcq('fc-house-robber', 'Dynamic Programming',
        """
        **House Robber**: what's the recurrence?
        """,
        '`best[i] = max(best[i-1], best[i-2] + nums[i])`',
        ['`best[i] = max(best[i-1], best[i-1] + nums[i])`',
         '`best[i] = max(best[i-2], best[i-3] + nums[i])`',
         '`best[i] = best[i-2] + max(nums[i], nums[i-1])`'],
        """
        `best[i] = max(best[i-1], best[i-2] + nums[i])`: skip this house or rob it plus the best from two back.

        Keep two variables: `prev` and `cur`. O(n) time, O(1) space. *House Robber II* (circular) = max of two runs: exclude the first house or exclude the last.
        """),
    mcq('fc-coin-change', 'Dynamic Programming',
        """
        **Coin Change** (fewest coins for amount `a`): what is the transition?
        """,
        '`dp[a] = min(dp[a - c] + 1)` over every coin `c <= a`',
        ['`dp[a] = sum(dp[a - c] + 1)` over every coin `c <= a`',
         '`dp[a] = dp[a - max_coin] + 1` using the largest coin',
         '`dp[a] = min(dp[a - 1] + c)` over every coin `c <= a`'],
        """
        `dp[a] = min(dp[a - c] + 1)` over coins `c <= a`; `dp[0] = 0`; unreachable = infinity. O(amount × #coins).

        Greedy fails for arbitrary coin sets (e.g. {1,3,4} for 6), which is why this needs DP. For *counting ways* (Coin Change II), loop coins on the outside to avoid counting permutations.
        """),
    mcq('fc-lcs', 'Dynamic Programming',
        """
        **Longest Common Subsequence**: what is `dp[i][j]` when the two characters match, and when they differ?
        """,
        '`dp[i-1][j-1] + 1`, else `max(dp[i-1][j], dp[i][j-1])`',
        ['`dp[i-1][j] + 1`, else `dp[i-1][j-1]`',
         '`dp[i-1][j-1] + 1`, else `0`',
         '`max(dp[i-1][j], dp[i][j-1]) + 1`, else `dp[i-1][j-1]`'],
        """
        `dp[i][j]` = LCS of the first i chars of A and the first j of B. If they match: `dp[i-1][j-1] + 1`; else `max(dp[i-1][j], dp[i][j-1])`.

        O(m·n) time and space (O(min(m,n)) space if you only keep the previous row). Edit Distance is the sibling: match → `dp[i-1][j-1]`, else 1 + min(insert, delete, replace).
        """),
    mcq('fc-edit-distance', 'Dynamic Programming',
        """
        **Edit Distance**: what is `dp[i][j]` when the characters differ?
        """,
        '1 plus the minimum of delete, insert and replace',
        ['1 plus the maximum of delete, insert and replace',
         'The minimum of delete, insert and replace, adding nothing',
         '2 plus the diagonal cell, one delete and one insert'],
        """
        `dp[i][j] = 1 + min(dp[i-1][j] (delete), dp[i][j-1] (insert), dp[i-1][j-1] (replace))`.

        Base cases: `dp[i][0] = i` and `dp[0][j] = j`. If the characters match, `dp[i][j] = dp[i-1][j-1]`. O(m·n).
        """),
    mcq('fc-unique-paths', 'Dynamic Programming',
        """
        **Unique Paths** (move only right or down): what is the recurrence?
        """,
        '`dp[i][j] = dp[i-1][j] + dp[i][j-1]`',
        ['`dp[i][j] = dp[i-1][j-1] + 1`',
         '`dp[i][j] = max(dp[i-1][j], dp[i][j-1])`',
         '`dp[i][j] = dp[i-1][j] * dp[i][j-1]`'],
        """
        `dp[i][j] = dp[i-1][j] + dp[i][j-1]`. Closed form: C(m+n-2, m-1).

        Every path is a sequence of (m-1) downs and (n-1) rights, and you choose where the downs go. The DP can be compressed to one row.
        """),
    mcq('fc-kadane-card', 'Dynamic Programming',
        """
        **Maximum Subarray**: which is Kadane's update for each value `x`?
        """,
        '`cur = max(x, cur + x)`, then `best = max(best, cur)`',
        ['`cur = max(0, cur) * x`, then `best = max(best, cur)`',
         '`cur = cur + x`, then `best = max(best, x)`',
         '`cur = min(x, cur + x)`, then `best = max(best, cur)`'],
        """
        `cur = max(x, cur + x)`; `best = max(best, cur)`. O(n) time, O(1) space.

        Intuition: a negative running sum can only hurt the next subarray, so drop it and restart at `x`.
        """),
    mcq('fc-subsets', 'Backtracking',
        """
        **Subsets**: which backtracking shape is correct?
        """,
        'Record `path`, then pick `i` from `start` and recurse with `i + 1`',
        ['Record `path`, then pick `i` from 0 and recurse with `i`',
         'Record `path` only at the end, then recurse with `start + 1`',
         'Record `path`, then pick `i` from `start` and recurse with `start`'],
        """
        `backtrack(start, path)`: record `path`, then for `i` from `start`, append `nums[i]`, recurse with `i + 1`, pop.

        Passing `start` prevents reusing earlier elements and generating the same set in a different order. Record `path[:]` (a copy!). With duplicates in the input: sort, and skip `nums[i] == nums[i-1]` at the same depth.
        """),
    mcq('fc-permutations', 'Backtracking',
        """
        **Permutations**: how do you choose the next element?
        """,
        'A `used` array, trying every unused element at each depth',
        ['A `start` index, trying only the elements after the last pick',
         'A sorted copy, trying only the neighbors of the last pick',
         'A queue, moving the front element to the back exactly once'],
        """
        A `used` boolean array (or swap elements in place); at each depth try every unused element.

        Unlike subsets, order matters so the loop starts at 0 every time. There are n! results, O(n · n!) total work.
        """),
    mcq('fc-word-search', 'Backtracking',
        """
        **Word Search** in a grid: how do you avoid reusing a cell?
        """,
        'Mark the cell before recursing, then restore it afterwards',
        ['Mark the cell before recursing, and leave it marked for good',
         'Keep no marks, since a path cannot return to the same cell',
         'Mark the cell only after the whole word has been found'],
        """
        DFS from each cell; mark the current cell (e.g. set to '#') before recursing into its 4 neighbors and restore it after.

        That mark/restore is the choose/un-choose step. Worst case O(m·n·3^L) for word length L, since after the first letter there are at most 3 unvisited neighbors.
        """),
    mcq('fc-single-number', 'Bit Manipulation',
        """
        **Single Number**: every element appears twice except one. O(1) space solution?
        """,
        'XOR all the values together so that pairs cancel out',
        ['AND all the values together so that only one survives',
         "Put values in a set and return the set's smallest member",
         'Add all the values and divide the total by the count'],
        """
        XOR everything: `a ^ a = 0` and `a ^ 0 = a`, so pairs cancel and the singleton remains.

        XOR is commutative and associative, so order doesn't matter. O(n) time, O(1) space.
        """),
    mcq('fc-counting-bits', 'Bit Manipulation',
        """
        **Counting Bits**: which recurrence gives the number of 1 bits in `i`?
        """,
        '`dp[i] = dp[i >> 1] + (i & 1)`',
        ['`dp[i] = dp[i >> 1] + (i & 2)`',
         '`dp[i] = dp[i - 1] + (i & 1)`',
         '`dp[i] = dp[i << 1] + (i & 1)`'],
        """
        `dp[i] = dp[i >> 1] + (i & 1)`: the count for i is the count for i with the last bit removed, plus that last bit.

        Alternative: `dp[i] = dp[i & (i - 1)] + 1` (clearing the lowest set bit removes exactly one 1).
        """),
    mcq('fc-merge-intervals', 'Intervals',
        """
        **Merge Intervals**: algorithm?
        """,
        'Sort by start, then extend or append in a single pass',
        ['Sort by end, then drop any interval that overlaps another',
         'Sort by length, then keep the longest interval of each group',
         'Compare every pair and merge until nothing else overlaps'],
        """
        Sort by start; keep a result list; if the next start <= last end, merge by extending the last end to `max(last_end, end)`; else append.

        O(n log n) for the sort, O(n) for the pass.
        """),
    mcq('fc-non-overlapping', 'Intervals',
        """
        **Non-overlapping Intervals** (min removals) / **Minimum Arrows to Burst Balloons**: greedy rule?
        """,
        'Sort by end time and keep each interval that starts after the last',
        ['Sort by start time and keep each interval that starts after the last',
         'Sort by length and keep the shortest intervals that fit together',
         'Remove the interval with the most overlaps until none remain'],
        """
        Sort by END time; keep an interval if it starts at or after the last kept end, otherwise it's an overlap to remove.

        Finishing earliest leaves the most room for future intervals. Removals = total − max number of non-overlapping intervals (interval scheduling).
        """),
    mcq('fc-trie', 'Trie',
        """
        **Implement Trie**: what does each node hold?
        """,
        'A map of children per node, plus an end-of-word flag',
        ['A left and a right child per node, ordered by letter',
         'A sorted list of whole words held at the root node',
         'A hash set of every prefix, with no tree structure'],
        """
        Each node has a map of char → child and an `is_end` flag. `insert`, `search`, `startsWith` all walk one node per character: O(L).

        `search(w)` requires the final node to have `is_end` true; `startsWith(p)` only requires the path to exist. Use a dict per node in Python, or a 26-array in Java/C++.
        """),
    mcq('fc-jump-game', 'Greedy',
        """
        **Jump Game**: can you reach the last index? Greedy rule?
        """,
        'Track the farthest reachable index and fail if you pass it',
        ['Always take the longest jump available from where you stand',
         'Always take a single step and fail as soon as you meet a zero',
         'Fail whenever the array contains a zero before the last index'],
        """
        Track `farthest` reachable index while scanning. If the current index exceeds `farthest`, return False.

        `farthest = max(farthest, i + nums[i])`. O(n) time, O(1) space. For *Jump Game II* (min jumps), think BFS levels: jump when you hit the current level's end.
        """),
    mcq('fc-union-find', 'Union-Find',
        """
        **Union-Find**: which two optimizations make operations nearly O(1)?
        """,
        'Path compression and union by size or rank',
        ['Path sorting and union by node value',
         'Path caching and union by insertion order',
         'Path reversal and union by random choice'],
        """
        Path compression (in `find`) and union by rank/size. Together: ~O(α(n)) per operation.

        ```
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        ```
        Useful for *Number of Provinces*, *Redundant Connection*, Kruskal's MST, and dynamic connectivity.
        """),
    mcq('fc-dijkstra', 'Graphs',
        """
        **Dijkstra's algorithm**: what does each step do?
        """,
        'Pop the closest node from a min-heap, then relax its neighbors',
        ['Pop the oldest node from a queue, then relax its neighbors',
         'Pop the newest node from a stack, then relax its neighbors',
         'Pop the farthest node from a max-heap, then relax its neighbors'],
        """
        Min-heap of `(dist, node)`. Pop the smallest; skip stale entries; relax each neighbor, pushing improved distances. O((V+E) log V).

        Requires non-negative weights. The `if d > dist[u]: continue` check discards outdated heap entries (lazy deletion), since Python's heap has no decrease-key.
        """),
    mcq('fc-find-peak', 'Binary Search',
        """
        **Find Peak Element**: how can binary search work on an unsorted array?
        """,
        'Go toward the larger neighbor, since a peak must lie that way',
        ['Go toward the smaller neighbor, since a peak must lie that way',
         'Always go left, since the first peak is the only one there is',
         'It cannot, so you have to scan every element from the start'],
        """
        Compare `nums[mid]` with `nums[mid+1]`: if increasing, a peak lies to the right; otherwise a peak lies at mid or to the left.

        Because the ends are treated as -∞, walking uphill must eventually hit a peak. `while lo < hi`, `lo = mid + 1` or `hi = mid`. O(log n).
        """),
    mcq('fc-big-o', 'Big-O',
        """
        How do the costs of loops combine?
        """,
        'Sequential loops add, and nested loops multiply',
        ['Sequential loops multiply, and nested loops add',
         'Both add, so only the longest single loop counts',
         'Both multiply, so every extra loop adds a factor of n'],
        """
        Sequential loops add (keep the biggest term). Nested loops multiply.

        O(n) followed by O(n) is O(n). An O(n) loop containing an O(m) loop is O(n·m). Then drop constants and smaller terms.
        """),
    mcq('fc-recursion', 'Recursion',
        """
        What two parts does every recursive function need?
        """,
        'A base case and a step that moves toward it',
        ['A loop counter and a condition that stops it',
         'A global cache and a key for every call',
         'A stack object and a queue of pending calls'],
        """
        A base case that answers directly, and a recursive step that moves toward the base case.

        Time is (number of calls) × (work per call). Space includes one stack frame for each call in the deepest chain.
        """),
    mcq('fc-merge-sort', 'Sorting',
        """
        **Merge sort**: what are its costs?
        """,
        'O(n log n) time and O(n) extra space',
        ['O(n log n) time and O(1) extra space',
         'O(n²) time and O(1) extra space',
         'O(n) time and O(n) extra space'],
        """
        Split in half, sort each half recursively, merge the two sorted halves. O(n log n) time, O(n) extra space.

        There are log n levels of splitting and each level does O(n) merging. Taking from the left on ties keeps it stable.
        """),
]
