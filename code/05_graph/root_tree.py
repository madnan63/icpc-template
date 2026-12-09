# TREE ROOTING - O(N) time and memory, 1-based undirected tree.
# Returns parent, depth, children, and BFS order.

# SUBTREE SIZE AND SUM - O(N), 1-based tree.
# Uses children and BFS order from root_tree().


def root_tree(g, root=1):
    n = len(g)
    parent = [0] * n
    depth = [-1] * n
    children = [[] for _ in range(n)]

    order = [root]
    depth[root] = 0

    for u in order:
        for v in g[u]:
            if depth[v] == -1:
                parent[v] = u
                depth[v] = depth[u] + 1
                children[u].append(v)
                order.append(v)

    return parent, depth, children, order


## SUBTREE SIZE 
## 1-based indexing; size[0] is unused.

def subtree_sizes(children, order):
    size = [1] * len(children)

    for u in reversed(order):
        for v in children[u]:
            size[u] += size[v]

    return size


## SUBTREE SUMS 
# Value must be 1-based, with value[0] = 0.

def subtree_sums(value, children, order):
    subsum = value[:]

    for u in reversed(order):
        for v in children[u]:
            subsum[u] += subsum[v]

    return subsum
