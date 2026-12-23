# TREE DIAMETER - O(N) time and memory, 1-based unweighted tree.
# Returns diameter length (edges) and one diameter path.
# The trick is to use 2-BFS

def tree_diameter(g):
    def bfs(start):
        dist = [-1] * len(g)
        parent = [-1] * len(g)

        q = [start]
        dist[start] = 0

        for u in q:
            for v in g[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    q.append(v)

        farthest = max(q, key=lambda u: dist[u])
        return farthest, dist, parent

    A, _, _ = bfs(1)
    B, dist, parent = bfs(A)

    diameter = dist[B]

    path = []
    u = B
    while u != -1:
        path.append(u)
        u = parent[u]

    path.reverse()
    return diameter, path
