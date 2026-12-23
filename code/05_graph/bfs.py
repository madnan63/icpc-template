# BFS - shortest paths in an UNWEIGHTED graph (O(V + E)).
# 1-based nodes: graph[u] = [v1, v2, ...].
# Works for directed or undirected edges.

# dist list act as 'visited'. dist[v] = -1 means unreachable; parent[v] = -1 for the source/unreached.

#Supports Multi-Source-BFS, pass a list of sources as the start parameter

#order: bfs order
#dist: shortest path from the nearest source
#parent: used in bfs_path

#owner: used in MSBFS. Gives the nearest source. 
#when multiple sources are equally close to a node, owner[v] returns whichever source reaches it first.
#basically depends on order


from collections import deque


def bfs(n, graph, sources=1):
    if isinstance(sources, int):
        sources = [sources]

    dist = [-1] * (n + 1)
    parent = [-1] * (n + 1)
    owner = [-1] * (n + 1)
    order = []

    q = deque()

    for s in sources:
        if dist[s] == -1:
            dist[s] = 0
            owner[s] = s
            q.append(s)

    while q:
        u = q.popleft()
        order.append(u)

        for v in graph[u]:
            if dist[v] != -1:
                continue

            dist[v] = dist[u] + 1
            parent[v] = u
            owner[v] = owner[u]
            q.append(v)

    return dist, parent, owner, order


def bfs_path(dist, parent, target):
    if dist[target] == -1:
        return []

    path = []

    while target != -1:
        path.append(target)
        target = parent[target]

    return path[::-1]

# Example (undirected):
# initialize graph like this: graph=[[] for i in range(n+1)]
# graph = [[], [2, 3], [1, 4], [1], [2], []]
# dist, parent, owner, order= bfs(5, graph, 1)
# print(dist[4])                 # 2
# print(bfs_path(dist, parent, 4))  # [1, 2, 4]
# print(dist[5])                 # -1
#
# Note: For non-negative weighted edges, use Dijkstra instead.
