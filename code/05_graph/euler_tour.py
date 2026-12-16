# ==================================================
# EULER TOUR - FLATTEN A ROOTED TREE
# ==================================================
#
# Node indexing: 1-based (same as root_tree.py)
# Euler array indexing: 0-based
# tin[u] = first position of node u in Euler array
# tout[u] = first position AFTER u's subtree (exclusive)
#
# Build: O(N) time, O(N) space
# Subtree size / ancestor check: O(1)
#
# REQUIRES:
# children from root_tree(g, root), in code/05_graph/root_tree.py
#
# IMPORTANT:
# - This is an ENTRY-ONLY Euler Tour: each node appears once.
# - A subtree is contiguous: euler[tin[u]:tout[u]].
# - The tree must already be rooted; pass children, NOT g.
# - If the root changes, rebuild rooting and Euler Tour.


# ==================================================
# BUILD EULER TOUR - O(N)
# ==================================================
# Uses iterative DFS with enter (0) / exit (1) events.
# children must come from root_tree(), or another
# correctly rooted tree with no back-edges.
#
# Returns:
# tin[u]   -> start of u's subtree, inclusive
# tout[u]  -> end of u's subtree, exclusive
# euler[i] -> node visited at DFS position i
#
# tin and tout have length len(children):
# for 1-based nodes, position 0 remains unused.

def euler_tour(children, root=1):
    n = len(children)

    tin = [-1] * n
    tout = [-1] * n
    euler = []

    stack = [(root, 0)]

    while stack:
        u, state = stack.pop()

        if state == 0:
            tin[u] = len(euler)
            euler.append(u)

            # Exit AFTER all children have been visited.
            stack.append((u, 1))

            # Reverse because a stack is LIFO.
            for v in reversed(children[u]):
                stack.append((v, 0))

        else:
            tout[u] = len(euler)

    return tin, tout, euler


# ==================================================
# HELPER: SUBTREE RANGE - O(1)
# ==================================================
# Return the inclusive [l, r] range in the Euler
# array, ready for our Segment/Lazy/Sparse templates.
#
# For Python slicing / prefix sums, instead use
# [tin[u], tout[u]) directly (exclusive end).

def subtree_range(u, tin, tout):
    return tin[u], tout[u] - 1


# ==================================================
# USAGE / APPLICATIONS
# ==================================================
#
# Paste root_tree(), euler_tour(), and the ONE data
# structure needed for a given problem.
#
# All examples below each is a separate use case.
#
# Some of our data structures use the same names
# (build, query). Do not paste multiple versions into
# the same namespace without renaming/aliasing them.
#
# EXAMPLE TREE:
#         1
#        / \
#       2   3
#      / \   \
#     4   5   6
#
# g = [[], [2, 3], [1, 4, 5], [1, 6], [2], [2], [3]]
# value = [0, 10, 20, 30, 40, 50, 60]  # 1-based nodes
#
# parent, depth, children, order = root_tree(g, 1)
# tin, tout, euler = euler_tour(children, 1)
# flat = [value[u] for u in euler]
#
# euler = [1, 2, 4, 5, 3, 6]
# flat  = [10, 20, 40, 50, 30, 60]
#
# For node 2:
# tin[2] = 1, tout[2] = 4
# Its subtree occupies flat[1:4] = [20, 40, 50]
# Its INCLUSIVE interval is [1, 3].


# --------------------------------------------------
# PROBLEM 1: SUBTREE SIZE / ANCESTOR CHECK - O(1)
# --------------------------------------------------
# Number of nodes in u's subtree (including u):
#
# u = 2
# size = tout[u] - tin[u]
# print(size)  # 3
#
# Check whether u is an ancestor of v (including
# the case u == v):
#
# u, v = 2, 5
# is_ancestor = tin[u] <= tin[v] < tout[u]
# print(is_ancestor)  # True

# --------------------------------------------------
# PROBLEM 2: STATIC SUBTREE SUM - PREFIX SUM
# --------------------------------------------------
# No updates. Build O(N), each subtree query O(1).
#
# prefix = [0]
# for x in flat:
#     prefix.append(prefix[-1] + x)
#
# u = 2
# print(prefix[tout[u]] - prefix[tin[u]])  # 110


# --------------------------------------------------
# PROBLEM 3: POINT UPDATES + SUBTREE SUM - FENWICK
# --------------------------------------------------
# Use code/06_data_structures/fenwick_tree.py
#
# The Fenwick template internally uses 1-based
# indices, although build() takes a 0-based list.
# Therefore: Fenwick index for node u = tin[u] + 1.
# Ensure its N capacity is >= number of tree nodes.
#
# build(flat)
#
# u = 2
# print(range_query(tin[u] + 1, tout[u]))  # 110
#
# set_value(tin[4] + 1, 100)  # Node 4: 40 -> 100
# print(range_query(tin[2] + 1, tout[2]))  # 170
#
# Use update(tin[u] + 1, delta) to ADD delta instead.
# Build O(N) with a size-matched Fenwick capacity;
# point updates and subtree sums O(log N).

# --------------------------------------------------
# PROBLEM 4: POINT UPDATES + SUBTREE SUM/MIN/MAX
#            - ITERATIVE SEGMENT TREE
# --------------------------------------------------
# Use code/06_data_structures/Segment_Tree.py
# 0-based indices, inclusive queries.
# Choose combine and IDENTITY BEFORE seg_build().
#
# SUM:
# combine = lambda a, b: a + b
# IDENTITY = 0
# tree, size = seg_build(flat)
# l, r = subtree_range(2, tin, tout)
# print(seg_query(tree, size, l, r))  # 110
# seg_update(tree, size, tin[4], 100)
# print(seg_query(tree, size, l, r))  # 170
#
# MIN (start with a freshly built tree):
# combine = min
# IDENTITY = float('inf')
# tree, size = seg_build(flat)
# l, r = subtree_range(2, tin, tout)
# print(seg_query(tree, size, l, r))  # 20
#
# Also supports MAX, GCD, XOR, AND, OR by changing
# combine and IDENTITY as in Segment_Tree.py.
# Build O(N), each update/query O(log N).


# --------------------------------------------------
# PROBLEM 5: UPDATE AN ENTIRE SUBTREE - LAZY SEG TREE
# --------------------------------------------------
# Use code/06_data_structures/Lazy_Segment_Tree.py
# 0-based indices, inclusive queries/updates.
# Choose MODE = 'SUM', 'MIN', or 'MAX' before build().
#
# MODE = 'SUM'
# build(flat)
# l, r = subtree_range(2, tin, tout)
#
# range_add(l, r, 5)   # Add 5 to nodes 2, 4, 5
# print(query(l, r))   # 125
#
# range_set(l, r, 7)   # Set nodes 2, 4, 5 to 7
# print(query(l, r))   # 21
#
# Build O(N), each update/query O(log N).


# --------------------------------------------------
# PROBLEM 6: STATIC SUBTREE MIN/MAX/GCD - SPARSE TABLE
# --------------------------------------------------
# Use code/06_data_structures/Sparse_Table.py
# 0-based indices, inclusive queries.
# Do NOT update values after building.
#
# combine = min
# build(flat)
# l, r = subtree_range(2, tin, tout)
# print(query(l, r))  # 20
#
# Also supports MAX, GCD, AND, OR (idempotent ops).
# Build O(N log N), each query O(1).


# ==================================================
# IMPORTANT NOTES
# ==================================================
#
# 1. Node IDs are 1-based, but positions in the
#    flattened Euler array are 0-based.
#
# 2. tin[u] is inclusive; tout[u] is EXCLUSIVE.
#    Use tout[u] - 1 for inclusive range queries.
#
# 3. Fenwick is the exception: convert to its 1-based
#    positions [tin[u] + 1, tout[u]].
#
# 4. Flatten NODE VALUES, not node IDs:
#    flat = [value[u] for u in euler].
#
# 5. Subtree queries are contiguous ranges;
#    arbitrary path queries are NOT generally
#    contiguous in this entry-only Euler array.
#
# 6. Euler Tour only maps nodes to positions.
#    Rebuild the backing Fenwick / Segment / Sparse
#    data structure when starting a different tree.
