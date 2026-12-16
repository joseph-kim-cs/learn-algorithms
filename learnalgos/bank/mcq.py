from ._helpers import mcq

QUESTIONS = [
    mcq("mcq-binary-search-precondition", "Binary Search",
        "What must be true about the search space for binary search to work?",
        "It is sorted, or more generally a yes/no test over it is monotonic",
        ["It has no duplicate values", "Its length is a power of two", "It is stored in a hash table"],
        """
        Binary search throws away half the candidates each step, which is only valid if comparing against the middle element tells you *which* half the answer lives in. That needs an ordering (sorted data) or, more generally, a monotonic predicate (False...False True...True).

        Duplicates are fine (you just decide whether you want the first or last match), and length doesn't matter.
        """),
    mcq("mcq-bfs-queue", "Graphs",
        "Which data structure drives an iterative breadth-first search?",
        "A queue (FIFO)",
        ["A stack (LIFO)", "A min-heap", "A hash set only"],
        """
        BFS explores nodes in order of distance from the start, so the oldest discovered node must be processed first: that's a FIFO queue. A stack gives you depth-first order. A hash set is still useful for `visited`, but it doesn't order the work.

        In Python use `collections.deque` and `popleft()`.
        """),
    mcq("mcq-shortest-path-unweighted", "Graphs",
        "Which algorithm finds the shortest path (fewest edges) in an unweighted graph?",
        "Breadth-first search",
        ["Depth-first search", "Dijkstra with a max-heap", "Kruskal's algorithm"],
        """
        BFS reaches every node by the fewest possible edges first, so the first time you reach the target is via a shortest path. DFS can find a path, but not necessarily the shortest. Kruskal's builds a minimum spanning tree, which is a different problem.

        Dijkstra also works on unweighted graphs but is overkill: BFS is O(V + E) with no heap.
        """),
    mcq("mcq-dijkstra-negative", "Graphs",
        "Why does Dijkstra's algorithm fail on graphs with negative edge weights?",
        "It finalizes a node's distance when popped, assuming no later path can be shorter, which a negative edge can break",
        ["It can only handle directed graphs", "It requires the graph to be a tree", "Its heap can't store negative numbers"],
        """
        Dijkstra's greedy claim is: the closest unvisited node's distance is final, because any other route to it must go through nodes that are at least as far away, and edges only add cost. A negative edge later on can make a longer-looking route cheaper, so the claim collapses.

        Use **Bellman-Ford** (O(V·E), also detects negative cycles) when negative weights are possible.
        """),
    mcq("mcq-toposort-dag", "Graphs",
        "A topological ordering of a graph exists if and only if the graph is...",
        "A directed acyclic graph (DAG)",
        ["Undirected and connected", "A binary tree", "Bipartite"],
        """
        A topological order lists every node before the nodes it points to. A cycle makes that impossible (A must come before B must come before A). Any DAG has at least one valid order.

        This is exactly the *Course Schedule* problem: can all courses be ordered given prerequisites? Equivalent to "is there no cycle?".
        """),
    mcq("mcq-floyd-cycle", "Linked List",
        "What is the space complexity of Floyd's tortoise-and-hare cycle detection in a linked list?",
        "O(1)",
        ["O(n)", "O(log n)", "O(n²)"],
        """
        Two pointers, one moving one step and one moving two, use constant extra memory. If there is a cycle the fast pointer eventually laps the slow one; if not, fast reaches `None`.

        The alternative, storing visited nodes in a set, is O(n) space.
        """),
    mcq("mcq-stable-sort", "Sorting",
        "Which of these sorting algorithms is stable in its standard form?",
        "Merge sort",
        ["Quicksort", "Heapsort", "Selection sort"],
        """
        A stable sort keeps equal elements in their original relative order. Merge sort is stable if the merge takes from the left half on ties. Standard quicksort, heapsort and selection sort all swap elements across long distances and can reorder equals.

        Python's built-in `sort` (Timsort) is stable, which is why sorting by one key and then another works.
        """),
    mcq("mcq-quicksort-worst", "Sorting",
        "When does quicksort with a first-element pivot hit its O(n²) worst case?",
        "When the input is already sorted",
        ["When all elements are random", "When the array has odd length", "When the input is in a hash table"],
        """
        On sorted input, the first element is always the minimum, so each partition splits into 0 and n-1 elements. Recursion depth becomes n and total work is n + (n-1) + ... = O(n²).

        Random or median-of-three pivots make this extremely unlikely, giving O(n log n) expected time.
        """),
    mcq("mcq-heap-array", "Heaps",
        "In a binary heap stored in a 0-indexed array, where are the children of the node at index i?",
        "2i + 1 and 2i + 2",
        ["i + 1 and i + 2", "i / 2 and i / 2 + 1", "2i and 2i + 1"],
        """
        A binary heap is a complete binary tree stored level by level in an array, so no pointers are needed. Children of `i` are `2i+1` and `2i+2`; the parent is `(i-1)//2`.

        (With 1-indexing the formulas become `2i` and `2i+1`.)
        """),
    mcq("mcq-hash-worst", "Hash Tables",
        "What is the worst-case time for a hash table lookup?",
        "O(n), when many keys collide into the same bucket",
        ["O(1), always", "O(log n)", "O(n log n)"],
        """
        Average lookup is O(1) because a good hash function spreads keys across buckets. If many keys land in one bucket (bad hash, adversarial input), that bucket becomes a list you must scan: O(n).

        In interviews, say "O(1) average, O(n) worst case".
        """),
    mcq("mcq-sliding-window-use", "Sliding Window",
        "Which problem is the classic fit for a variable-size sliding window?",
        "Longest substring without repeating characters",
        ["Find the median of two sorted arrays", "Number of islands in a grid", "Check whether a binary tree is balanced"],
        """
        The sliding-window signal is: a *contiguous* subarray/substring, with a condition you can maintain as the window grows on the right and shrinks on the left. "No repeated characters" fits: expand right; when a duplicate appears, move left until the window is valid again.

        Each pointer moves at most n times, giving O(n).
        """),
    mcq("mcq-union-find-cost", "Union-Find",
        "With path compression and union by rank, each Union-Find operation takes...",
        "Nearly constant amortized time, O(α(n))",
        ["O(n) per operation", "O(log n) worst case exactly", "O(n²) amortized"],
        """
        α(n) is the inverse Ackermann function, which is below 5 for any input size that could fit in the universe. Path compression flattens trees during `find`, and union by rank/size keeps trees shallow.

        It's the engine behind Kruskal's MST, *Number of Provinces*, and "are these connected?" queries.
        """),
    mcq("mcq-kruskal", "Graphs",
        "Kruskal's minimum spanning tree algorithm processes edges in what order, and what does it use to reject cycles?",
        "Sorted by weight ascending; Union-Find",
        ["Sorted by weight descending; a queue", "In input order; DFS from every node", "Sorted by weight ascending; a stack"],
        """
        Kruskal's: sort edges by weight, then add an edge unless its endpoints are already connected (Union-Find `find` gives the same root). Stop after V-1 edges. Cost: O(E log E) for the sort.

        Prim's grows one tree from a start node using a min-heap instead.
        """),
    mcq("mcq-monotonic-stack", "Stack",
        "The 'next greater element' / 'daily temperatures' problems are solved in O(n) using...",
        "A monotonic stack",
        ["Nested loops with early exit", "Binary search on each element", "A max-heap of all elements"],
        """
        Keep a stack of indices whose answer isn't known yet, with values in decreasing order. When a new element is greater than the top, the top has found its answer; pop it and record. Each element is pushed and popped once: O(n).
        """),
    mcq("mcq-coin-change-greedy", "Dynamic Programming",
        "You have coins {1, 3, 4} and want to make 6 with the fewest coins. What does the greedy strategy (largest coin first) produce, versus the optimum?",
        "Greedy uses 3 coins (4+1+1); the optimum is 2 (3+3)",
        ["Both use 2 coins", "Greedy uses 2 coins; the optimum is 3", "Both use 3 coins"],
        """
        Greedy grabs 4, then needs 2 more: 1+1, so 3 coins. But 3+3 uses just 2. Greedy only works when the coin system has special structure (like US coins).

        This is why *Coin Change* needs DP: `dp[a] = min(dp[a - c] + 1)` over all coins `c`.
        """),
    mcq("mcq-memo-topdown", "Dynamic Programming",
        "Which DP style is 'top-down'?",
        "Recursion with memoization (caching results)",
        ["Iterating an array from index 0 upward", "Sorting first, then scanning", "Binary search on the answer"],
        """
        **Top-down** = write the natural recursion, then cache results so each subproblem is solved once (`@lru_cache` in Python). **Bottom-up (tabulation)** = fill a table from the smallest subproblems up, with loops.

        Same complexity in principle; tabulation avoids recursion limits and often allows space optimization.
        """),
    mcq("mcq-bst-inorder", "Trees",
        "What does an in-order traversal of a binary search tree produce?",
        "The keys in sorted ascending order",
        ["The keys in level order", "The keys in reverse insertion order", "Only the leaf nodes"],
        """
        In-order = left subtree, node, right subtree. In a BST everything on the left is smaller and everything on the right is larger, so this visits keys in increasing order.

        That gives two useful tricks: *Kth Smallest Element in a BST* (stop at the kth visit) and *Validate BST* (in-order sequence must be strictly increasing).
        """),
    mcq("mcq-trie-use", "Trie",
        "A trie is the best fit for which task?",
        "Prefix lookups, like autocomplete or 'does any word start with this?'",
        ["Finding the shortest path", "Range sum queries", "Keeping the k largest numbers"],
        """
        A trie stores strings character by character along a path, so every word sharing a prefix shares nodes. Searching a prefix of length L costs O(L), independent of how many words are stored.

        A hash set can answer "is this exact word present?" but can't answer prefix queries without scanning.
        """),
    mcq("mcq-backtracking-pattern", "Backtracking",
        "Which sequence describes the standard backtracking template?",
        "Choose, explore recursively, then un-choose",
        ["Sort, split in half, merge", "Push to a queue, pop, enqueue neighbors", "Compute a table bottom-up"],
        """
        Backtracking builds a candidate step by step. For each option: **choose** it (append), **explore** further (recurse), then **un-choose** (pop) so the next option starts from a clean state. Prune early when a partial candidate can't work.

        Used in *Subsets*, *Permutations*, *Combination Sum*, *N-Queens*, *Word Search*.
        """),
    mcq("mcq-two-pointer-sorted", "Two Pointers",
        "For 'find two numbers in a SORTED array that sum to a target', which approach is O(n) time and O(1) space?",
        "Two pointers moving inward from both ends",
        ["A hash map of seen values", "Binary search for each element", "Sorting first with quicksort"],
        """
        Start with `l = 0`, `r = n-1`. If the sum is too small, move `l` right (bigger value); if too big, move `r` left. Each step discards one element, so it's O(n) with no extra memory.

        A hash map is also O(n) time but costs O(n) space, and it works on unsorted input.
        """),
    mcq("mcq-kadane", "Dynamic Programming",
        "What problem does Kadane's algorithm solve?",
        "Maximum sum of a contiguous subarray",
        ["Longest increasing subsequence", "Minimum spanning tree", "Shortest path with negative weights"],
        """
        At each element, decide: extend the previous subarray or start fresh here. `cur = max(x, cur + x)`; the answer is the best `cur` seen. One pass, O(n) time, O(1) space.
        """),
    mcq("mcq-level-order", "Trees",
        "Which traversal visits a binary tree level by level?",
        "Breadth-first search using a queue",
        ["In-order DFS", "Post-order DFS", "Pre-order DFS"],
        """
        Level order processes all nodes at depth d before depth d+1, which is BFS. To group by level, process exactly `len(queue)` nodes per iteration of the outer loop.
        """),
    mcq("mcq-prim-structure", "Graphs",
        "Which data structure makes Prim's MST algorithm (and Dijkstra) efficient?",
        "A min-priority queue (binary heap)",
        ["A stack", "A plain FIFO queue", "A sorted linked list"],
        """
        Both algorithms repeatedly need 'the cheapest frontier edge/node'. A binary heap gives that in O(log n) per push/pop, yielding O(E log V) total. With a plain list or scan you'd pay O(V) per extraction, or O(V²) overall.
        """),
    mcq("mcq-avl-balance", "Trees",
        "What invariant does an AVL tree maintain?",
        "For every node, the heights of its left and right subtrees differ by at most 1",
        ["Every node has exactly two children", "All leaves are at the same depth", "The root is always the median key"],
        """
        AVL trees repair the invariant with rotations after inserts/deletes, guaranteeing height O(log n) and therefore O(log n) search/insert/delete. Without balancing, a BST fed sorted input degenerates into a linked list (O(n)).
        """),
    mcq("mcq-binary-search-answer", "Binary Search",
        "In *Koko Eating Bananas*, what do you binary search over?",
        "The possible eating speeds (the answer space)",
        ["The indices of the piles array", "The sorted pile sizes", "The number of hours only after sorting"],
        """
        Speeds have a monotonic property: if speed k finishes in time, any faster speed also does. So binary search speeds from 1 to `max(piles)` for the smallest one that works. Each check is O(n), and there are O(log max) checks.

        Pattern name: **binary search on the answer**. It also solves *Capacity to Ship Packages*, *Split Array Largest Sum*, etc.
        """),
    mcq("mcq-bit-trick", "Bit Manipulation",
        "What does `n & (n - 1)` do?",
        "Clears the lowest set bit of n",
        ["Sets the lowest zero bit of n", "Doubles n", "Reverses the bits of n"],
        """
        Subtracting 1 flips the lowest set bit to 0 and all the zeros below it to 1, so ANDing with the original clears exactly that lowest 1.

        Uses: `n & (n-1) == 0` (for n > 0) tests for a power of two, and repeating it until n is 0 counts set bits (Brian Kernighan's algorithm).
        """),
    mcq("mcq-prefix-sum", "Prefix Sum",
        "After O(n) preprocessing, a prefix-sum array lets you answer a 'sum of nums[l..r]' query in...",
        "O(1)",
        ["O(log n)", "O(r - l)", "O(n)"],
        """
        With `prefix[i]` = sum of the first i elements, `sum(nums[l..r]) = prefix[r+1] - prefix[l]`. Two lookups and a subtraction.

        Extend it with a hash map of prefix sums to count subarrays that sum to k (*Subarray Sum Equals K*) in O(n).
        """),
    mcq("mcq-intervals-sort", "Intervals",
        "To merge overlapping intervals, what should you do first?",
        "Sort the intervals by start time",
        ["Sort by interval length", "Put them all in a set", "Build a graph with an edge between every pair"],
        """
        After sorting by start, any interval that overlaps the current merged one must be the next one(s) in order. So one pass suffices: if `start <= last_end`, extend `last_end = max(last_end, end)`; otherwise begin a new interval. Total O(n log n), dominated by the sort.
        """),
    mcq("mcq-topk-stream", "Heaps",
        "To track the k largest numbers in a stream, which heap do you keep?",
        "A min-heap of size k",
        ["A max-heap of size k", "A max-heap containing all numbers", "A sorted array rebuilt on each insert"],
        """
        The min-heap's root is the *smallest of the top k*, i.e. the k-th largest overall. A new number bigger than the root replaces it (`heappushpop`). Each update is O(log k), and memory is O(k).

        Counterintuitive but standard: use the *opposite* heap type so the element you'd evict is on top.
        """),
    mcq("mcq-islands-complexity", "Graphs",
        "You run DFS from every unvisited land cell in an m x n grid, marking cells visited. What is the total time for counting islands?",
        "O(m·n)",
        ["O(m·n·(m+n))", "O(2^(m·n))", "O(m + n)"],
        """
        Each cell is visited at most once by DFS (it gets marked) and the outer loop looks at each cell once. Work per cell is constant (4 neighbors), so the total is O(m·n).

        Space is O(m·n) worst case for the recursion stack (a snake-shaped island).
        """),
    mcq("mcq-cycle-directed", "Graphs",
        "How do you detect a cycle in a *directed* graph with DFS?",
        "Track nodes currently on the recursion stack; reaching one of them again means a cycle",
        ["Any already-visited node means a cycle", "Count edges: a cycle exists if E > V", "Run BFS and check if the queue ever empties"],
        """
        In a directed graph, reaching a previously *finished* node is fine (e.g., a diamond shape). A cycle exists only if you reach a node that is still **in progress** (on the current DFS path). Use three states: unvisited, visiting, done.

        For undirected graphs the rule is different: a visited neighbor that isn't your parent signals a cycle (or use Union-Find).
        """),
    mcq("mcq-multi-source-bfs", "Graphs",
        "*Rotting Oranges* asks how long until every fresh orange rots, given several rotten ones spreading simultaneously. What is the right approach?",
        "Multi-source BFS: start with all rotten oranges in the queue",
        ["DFS from the first rotten orange", "Sort the oranges by position", "Dijkstra from a single random cell"],
        """
        All rotten oranges spread at the same time, so treat them as BFS sources at distance 0. Each BFS level = one minute. The answer is the number of levels needed, or -1 if fresh oranges remain.

        Same trick: *01 Matrix*, *Walls and Gates*.
        """),
    mcq("mcq-lis-optimal", "Dynamic Programming",
        "What is the time complexity of the standard optimal approach to Longest Increasing Subsequence?",
        "O(n log n), using a 'tails' array with binary search",
        ["O(n)", "O(log n)", "O(n³)"],
        """
        The classic DP is O(n²). The faster method keeps `tails[k]` = the smallest possible tail of an increasing subsequence of length k+1. For each number, binary-search the first tail >= it and overwrite (or append if none). The length of `tails` is the answer.

        Note `tails` isn't itself the subsequence, just its length is right.
        """),
    mcq("mcq-deque", "Queue",
        "In Python, why prefer `collections.deque` over a list for a BFS queue?",
        "`popleft()` is O(1), while `list.pop(0)` is O(n)",
        ["Lists can't hold tuples", "deque keeps items sorted", "Lists are limited to 1000 elements"],
        """
        A list is a contiguous array, so removing the first element shifts every other element: O(n). A deque is a doubly-linked block structure with O(1) appends and pops at both ends. Using a list in BFS quietly turns O(V+E) into O(V²)-ish territory.
        """),
    mcq("mcq-greedy-proof", "Greedy",
        "When is a greedy algorithm guaranteed to give an optimal answer?",
        "When you can show that taking the greedy choice never makes the final result worse",
        ["Whenever the input is sorted", "Whenever it passes the sample test cases", "Whenever each step is O(1)"],
        """
        A greedy algorithm never revisits a choice, so each choice has to be provably safe. The usual proof is an **exchange argument**: take any optimal solution, swap in the greedy choice, and show it is no worse.

        If you can find a counterexample, such as coins {1, 3, 4} making 6, use DP instead.
        """),
]
