# TREE ROOTING - O(N) time and memory, 1-based undirected tree.
# Returns parent, depth, children, and BFS order.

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
