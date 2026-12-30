# ==================================================
# GRID GRAPH | 2D grid to 1-based adjacency list
# ==================================================
#
# Copy DIRS and grid_graph(), then use your usual BFS or DFS.
# Input: a nonempty rectangular grid of strings or lists.
# Output: graph[u] contains the IDs of cells reachable in one move.
#
# Coordinates are 0-based. Node IDs are 1-based.
# Always multiply by m (number of columns).
#
#     (r, c) -> u      u = r * m + c + 1
#     u -> (r, c)      r, c = divmod(u - 1, m)
#
# Example: 2 rows, 3 columns
#     S . #            1 2 3
#     . . E            4 5 6
#
# Blocked cells keep their IDs. They have no edges.
# Only pass open cells as BFS or DFS sources.
# Time and space: O(n * m) for 4 or 8 directions.
# The entire adjacency list is stored in memory.


# --------------------------------------------------
# 1. BUILD THE GRAPH
# --------------------------------------------------

DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def grid_graph(grid, blocked="#", dirs=DIRS):
    n, m = len(grid), len(grid[0])
    graph = [[] for _ in range(n * m + 1)]
    blocked = set(blocked)

    for r in range(n):
        for c in range(m):
            if grid[r][c] in blocked:
                continue

            u = r * m + c + 1

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < n and 0 <= nc < m):
                    continue

                if grid[nr][nc] in blocked:
                    continue

                # Add custom movement rules here.
                # Example: climb at most 1 unit per move.
                # if grid[nr][nc] > grid[r][c] + 1:
                #     continue

                v = nr * m + nc + 1
                graph[u].append(v)

    return graph


# --------------------------------------------------
# 2. SHORTEST PATH | bfs.py
# --------------------------------------------------
#
# grid = ["S.#", "..E"]
# n, m = len(grid), len(grid[0])
# graph = grid_graph(grid)
#
# start = 1                         # (0, 0)
# target = n * m                    # (1, 2)
# dist, parent, owner, order = bfs(n * m, graph, start)
#
# print(dist[target])               # 3, or -1 if unreachable
# path = bfs_path(dist, parent, target)
# print(path)                       # [1, 2, 5, 6]
# print([divmod(u - 1, m) for u in path])
# # [(0, 0), (0, 1), (1, 1), (1, 2)]
#
# DFS on the same graph:
# order, parent, depth = dfs(n * m, graph, start)
# print(len(order))                 # 5 reachable cells


# --------------------------------------------------
# 3. NEAREST SOURCE | multi-source BFS
# --------------------------------------------------
#
# grid = ["S..", ".#.", "..S"]
# n, m = len(grid), len(grid[0])
# graph = grid_graph(grid)
#
# sources = []
# for r in range(n):
#     for c in range(m):
#         if grid[r][c] == "S":
#             sources.append(r * m + c + 1)
#
# dist, parent, owner, order = bfs(n * m, graph, sources)
# print(dist[3], owner[3])          # 2 1
# # Both sources are 2 moves away. Source 1 enters the queue first.


# --------------------------------------------------
# 4. CHANGE THE MOVES OR BLOCKED CELLS
# --------------------------------------------------
#
# graph = grid_graph(grid, blocked="#*")       # block # and *
# graph = grid_graph(grid, blocked=[0, -1])    # numeric grid
# graph = grid_graph(grid, blocked=[])         # no obstacles
#
# right_down = [(0, 1), (1, 0)]
# graph = grid_graph(grid, dirs=right_down)    # directed graph
#
# dirs8 = DIRS + [(1, 1), (1, -1), (-1, 1), (-1, -1)]
# graph = grid_graph(grid, dirs=dirs8)
#
# Diagonals can pass between blocked corners unless you add a check.
# If moves depend on time or keys, a cell may need multiple states.


# --------------------------------------------------
# 5. COUNT ROOMS | DSU, undirected moves only
# --------------------------------------------------
#
# grid = ["..#", "###", "#.."]
# n, m = len(grid), len(grid[0])
# graph = grid_graph(grid)
# dsu_init(n * m)
#
# for u in range(1, n * m + 1):
#     for v in graph[u]:
#         if u < v:
#             union(u, v)
#
# # Each wall is an isolated component. Subtract walls only.
# walls = sum(row.count("#") for row in grid)
# rooms = count_components(n * m) - walls
# print(rooms)                      # 2


# --------------------------------------------------
# 6. COST TO ENTER A CELL | Dijkstra
# --------------------------------------------------
#
# For a grid of nonnegative costs, replace graph[u].append(v)
# inside grid_graph() with the following line:
#
#     graph[u].append((v, grid[nr][nc]))
#
# Use this weighted version only with Dijkstra.
# The starting cell costs 0.
#
# grid = [[1, 5], [2, 3]]
# graph = grid_graph(grid, blocked=[])
# dist, parent = dijkstra(4, graph, 1)
# print(dist[4])                    # 5 via 1 -> 3 -> 4



#For a graph of size more than 3x10**5, use this

DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

def neighbors(u):
    r, c = divmod(u-1, m)

    for dr, dc in DIRS:
        nr, nc = r+dr, c+dc

        if not (0 <= nr < n and 0 <= nc < m):
            continue

        if grid[nr][nc] == '#':
            continue

        yield nr*m + nc + 1


#In BFS code change this >>>>

# Before
for v in graph[u]:

# After
for v in neighbors(u):


# --------------------------------------------------
# COORDINATE CONVERSION
# --------------------------------------------------
#
# n = number of rows
# m = number of columns
# u = node ID (always 1-based)
# r = row, c = column
#
# 0-BASED COORDINATES
# Range: (0, 0) to (n-1, m-1)
#
# Coordinate -> Node ID
# u = r*m + c + 1
#
# Node ID -> Coordinate
# r, c = divmod(u-1, m)
#
# --------------------------------------------------
#
# 1-BASED COORDINATES
# Range: (1, 1) to (n, m)
#
# Coordinate -> Node ID
# u = (r-1)*m + c
#
# Node ID -> Coordinate
# r = (u-1)//m + 1
# c = (u-1)%m + 1
#
# Alternatively:
# r, c = divmod(u-1, m)
# r += 1
# c += 1
#
# IMPORTANT:
# Both formulas produce node IDs from 1 to n*m.
# Keep neighbors() internally 0-based regardless
# of the input/output coordinate convention.
