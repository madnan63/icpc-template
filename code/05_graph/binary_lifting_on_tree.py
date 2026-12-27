# Source: PyRival, Apache-2.0
# https://github.com/cheran-senthil/PyRival/blob/master/pyrival/graphs/binary_lifting_on_tree.py
# Adapted for the individual contest reference, 2026-12-27.
# Added weighted adjacency, cumulative edge sums, path_node and argument guards.
# Refactored jumps and excluded missing ancestors from aggregate combinations.
"""
BINARY LIFTING ON A STATIC TREE
==============================
Build: O(n log n) time and space for constant-size aggregates.
Queries: O(log n), or O(log(k+1)) for a positive k-th ancestor jump.
No recursion or third-party imports.

Input
-----
graph[u] = [v, ...]      for ordinary edges (default)
graph[u] = [(v,w), ...] for weighted=True
Use a connected tree, add both directions and choose the correct root.
For vertices 1..n, leave graph[0] empty and set root=1.
For vertices 0..n-1, the default root is 0.

data is optional. If supplied, data[u] is the NODE value at vertex u.
Use one value per graph slot including any dummy slot at 0.
f must be associative and commutative, e.g. min, max, operator.add, math.gcd.
Rebuild after any change to topology, root, edge weights or node values.

Queries
-------
B.kth_ancestor(u, k)       k edges up, -1 if invalid, u if k == 0
B.lca(u, v)                lowest common ancestor
B.distance(u, v)           edge count
B.weighted_distance(u, v)  sum of edge weights, unit costs when unweighted
B(u, v)                    aggregate NODE values, both endpoints included
path_node(B, u, v, k)      zero-based position from u, -1 if invalid

Example
-------
>>> edges = [(1,2,5), (1,3,3), (2,4,7), (2,5,2)]
>>> g = [[] for _ in range(6)]
>>> for u, v, w in edges:
...     g[u].append((v, w))
...     g[v].append((u, w))
>>> from operator import add
>>> val = [0, 10, 20, 30, 40, 50]
>>> B = binary_lift(g, val, add, root=1, weighted=True)
>>> B.lca(4, 5), B.distance(4, 5), B.weighted_distance(4, 5)
(2, 2, 9)
>>> B(4, 5), B.weighted_distance(4, 3), B.weighted_distance(1, 5)
(110, 15, 7)
>>> B.kth_ancestor(4, 2), B.kth_ancestor(4, 3), path_node(B, 4, 3, 2)
(1, -1, 1)
>>> plain = [[], [2,3], [1,4,5], [1], [2], [2]]
>>> U = binary_lift(plain, root=1)
>>> U.distance(4, 3), U.weighted_distance(4, 3)
(3, 3)
"""


class binary_lift:
    def __init__(self, graph, data=(), f=min,
                 root=0, weighted=False):
        n = len(graph)
        p = [-1] * (n + 1)   # p[-1] = -1
        d = self.depth = [-1] * n
        dist = self.dist = [0] * n
        d[root] = 0
        q = [root]
        for u in q:
            for edge in graph[u]:
                if weighted:
                    v, w = edge
                else:
                    v, w = edge, 1
                if d[v] == -1:
                    p[v] = u
                    d[v] = d[u] + 1
                    dist[v] = dist[u] + w
                    q.append(v)

        self.parent = [p]
        self.data = [data]
        self.f = f
        for _ in range(max(d).bit_length()):
            a = self.data[-1]
            self.data.append([
                f(x, a[v]) if v != -1 else x
                for x, v in zip(a, p)
            ])
            p = [p[v] for v in p]
            self.parent.append(p)

    def kth_ancestor(self, a, k):
        if k < 0 or k > self.depth[a]:
            return -1
        for i in range(k.bit_length()):
            if k >> i & 1:
                a = self.parent[i][a]
        return a

    def lca(self, a, b):
        d = self.depth
        if d[a] < d[b]:
            a, b = b, a
        a = self.kth_ancestor(a, d[a] - d[b])
        if a == b:
            return a
        for row in reversed(self.parent):
            if row[a] != row[b]:
                a, b = row[a], row[b]
        return self.parent[0][a]

    def distance(self, a, b):
        d = self.depth
        c = self.lca(a, b)
        return d[a] + d[b] - 2 * d[c]

    def weighted_distance(self, a, b):
        s = self.dist
        c = self.lca(a, b)
        return s[a] + s[b] - 2 * s[c]

    def __call__(self, a, b):
        if not self.data[0]:
            raise ValueError("Supply node values")
        c = self.lca(a, b)
        ans = self.data[0][c]
        for x in (a, b):
            k = self.depth[x] - self.depth[c]
            for i in range(k.bit_length()):
                if k >> i & 1:
                    part = self.data[i][x]
                    ans = self.f(ans, part)
                    x = self.parent[i][x]
        return ans


def path_node(B, a, b, k):
    c = B.lca(a, b)
    up = B.depth[a] - B.depth[c]
    length = up + B.depth[b] - B.depth[c]
    if not 0 <= k <= length:
        return -1
    if k <= up:
        return B.kth_ancestor(a, k)
    return B.kth_ancestor(b, length - k)
