# ==================
# GRID GRAPH 
# ==================
#
# Converts a 2D grid into an implicit 1D graph.
# Neighbors are generated on demand instead of
# constructing and storing an adjacency list.
#
# Grid coordinates: 0-based
# Graph node IDs:   1-based
#
# SUPPORTED OPERATIONS:
#
# to_id(r, c)      -> Coordinates to node ID
# to_coord(u)      -> Node ID to coordinates
# is_open(r, c)    -> Check bounds and obstacles
# graph[u]         -> List of valid neighbors
#
# SUPPORTED FEATURES:
#
# - 4-directional movement
# - 8-directional movement
# - Custom movement directions
# - Multiple blocked cell values
# - Custom movement conditions
# - Weighted and unweighted edges
#
# COMPLEXITY:
#
# R = number of rows
# C = number of columns
# D = number of movement directions
#
# to_id() / to_coord(): O(1)
# is_open():            O(1) expected
# graph[u]:             O(D)
#
# With 4 or 8 directions, graph[u] is O(1).
# BFS / DFS: O(R * C) time and space.
#
# IMPORTANT:
# - Grid must be non-empty and rectangular.
# - Node IDs range from 1 to R * C.
# - Blocked cells still have node IDs.
# - Do not use blocked cells as starting nodes.
# - Use unweighted mode for BFS and DFS.
# - Use weighted mode for Dijkstra.


class GridGraph:

    # --------------------------------------------------
    # INITIALIZATION
    # --------------------------------------------------
    #
    # grid:
    #     List of strings or 2D list.
    #
    # blocked:
    #     Iterable of impassable cell values.
    #     "#"      -> '#' is blocked
    #     "#*"     -> '#' and '*' are blocked
    #     [0, -1] -> 0 and -1 are blocked
    #     []      -> Nothing is blocked
    #
    # diagonal:
    #     False -> 4-directional movement
    #     True  -> 8-directional movement
    #
    # dirs:
    #     graph = GridGraph(grid,dirs=[(0, 1), (1, 0)])
    #     Custom list of (dr, dc) movements.
    #     Overrides the diagonal parameter.
    #
    # can_move:
    #     Optional function for movement restrictions.
    #     Arguments: (grid, r, c, nr, nc)
    #     Returns True or False.
    #
    # weight:
    #     Optional function for edge weights.
    #     Arguments: (grid, r, c, nr, nc)
    #     Returns the cost of moving to (nr, nc).

    def __init__(self, grid, blocked="#", diagonal=False,
                 dirs=None, can_move=None, weight=None):

        self.grid = grid

        self.rows = len(grid)
        self.cols = len(grid[0])

        # Total number of nodes, including blocked cells.
        self.n = self.rows * self.cols

        self.blocked = set(blocked)
        self.can_move = can_move
        self.weight = weight

        if dirs is None:

            # Right, Left, Down, Up
            dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

            if diagonal:
                dirs += [(1, 1), (1, -1),
                         (-1, 1), (-1, -1)]

        self.dirs = tuple(dirs)


    # --------------------------------------------------
    # COORDINATES TO NODE ID - O(1)
    # --------------------------------------------------
    #
    # Converts 0-based coordinates into a 1-based ID.
    #
    # Example for a 3 x 4 grid:
    #
    # Coordinates:          Node IDs:
    #
    # (0,0) (0,1) ...       1  2  3  4
    # (1,0) (1,1) ...       5  6  7  8
    # (2,0) (2,1) ...       9 10 11 12
    #
    # to_id(1, 2) -> 7
    #
    # Formula: row * number_of_columns + col + 1
    #
    # No problem-specific modification is required.

    def to_id(self, r, c):
        return r * self.cols + c + 1


    # --------------------------------------------------
    # NODE ID TO COORDINATES - O(1)
    # --------------------------------------------------
    #
    # Reverses to_id().
    #
    # row = (u - 1) // cols
    # col = (u - 1) % cols
    #
    # divmod(a, b) returns (a // b, a % b).
    #
    # Example for a grid with 4 columns:
    # to_coord(7) -> (1, 2)
    #
    # No problem-specific modification is required.

    def to_coord(self, u):
        return divmod(u - 1, self.cols)


    # --------------------------------------------------
    # VALID CELL CHECK - O(1) EXPECTED
    # --------------------------------------------------
    #
    # Returns True if:
    # 1. Coordinates are within grid boundaries.
    # 2. Cell is not blocked.
    #
    # This does NOT check additional movement conditions.

    def is_open(self, r, c):

        return (0 <= r < self.rows
                and 0 <= c < self.cols
                and self.grid[r][c] not in self.blocked)


    # --------------------------------------------------
    # GET NEIGHBORS - O(D)
    # --------------------------------------------------
    #
    # Python automatically calls __getitem__(u)
    # when graph[u] is accessed.
    #
    # Example:
    # graph[5] -> graph.__getitem__(5)
    #
    # Steps:
    # 1. Convert node ID to grid coordinates.
    # 2. Check all allowed movement directions.
    # 3. Check boundaries and blocked cells.
    # 4. Check additional movement conditions.
    # 5. Convert valid neighbors back into node IDs.
    #
    # Unweighted mode:
    # graph[u] -> [v1, v2, v3, ...]
    #
    # Weighted mode:
    # graph[u] -> [(v1, w1), (v2, w2), ...]
    #
    # A fresh list is generated each time.
    # No complete adjacency list is stored.

    def __getitem__(self, u):

        if not 1 <= u <= self.n:
            return []

        r, c = self.to_coord(u)

        neighbors = []

        if not self.is_open(r, c):
            return neighbors

        for dr, dc in self.dirs:

            nr, nc = r + dr, c + dc

            # Check boundaries and obstacles.
            if not self.is_open(nr, nc):
                continue

            # Check problem-specific movement rules.
            if self.can_move is not None:
                if not self.can_move(self.grid, r, c, nr, nc):
                    continue

            v = self.to_id(nr, nc)

            # Unweighted graph.
            if self.weight is None:
                neighbors.append(v)

            # Weighted graph.
            else:
                w = self.weight(self.grid, r, c, nr, nc)
                neighbors.append((v, w))

        return neighbors

    # --------------------------------------------------
    # COUNT BLOCKED CELLS - O(R * C)
    # --------------------------------------------------
    #
    # Returns the total number of blocked cells.
    #
    # Useful for DSU-based connected component counting.
    # Each blocked cell remains an isolated component.
    #
    # Open components = Total components - Blocked cells

    def count_blocked(self):
        return sum(
            cell in self.blocked
            for row in self.grid
            for cell in row
        )

      
# ==================================================
# CUSTOMIZATION
# ==================================================


# --------------------------------------------------
# MULTIPLE BLOCKED VALUES
# --------------------------------------------------
#
# graph = GridGraph(grid, blocked="#*")
#
# For numerical grids:
# graph = GridGraph(grid, blocked=[0, -1])
#
# No obstacles:
# graph = GridGraph(grid, blocked=[])


# --------------------------------------------------
# MOVEMENT DIRECTIONS
# --------------------------------------------------
#
# Four directions (default):
# graph = GridGraph(grid)
#
# Eight directions:
# graph = GridGraph(grid, diagonal=True)
#
# Only right and down:
# graph = GridGraph(grid, dirs=[(0, 1), (1, 0)])
#
# Chess knight movement:
#
# dirs = [
#     (2, 1), (2, -1), (-2, 1), (-2, -1),
#     (1, 2), (1, -2), (-1, 2), (-1, -2)
# ]
#
# graph = GridGraph(grid, dirs=dirs)
#
# IMPORTANT:
# Diagonal movement checks the destination only.
# It does not automatically prevent corner cutting.
# Add a custom movement condition if required.


# --------------------------------------------------
# CUSTOM MOVEMENT CONDITIONS
# --------------------------------------------------
#
# Example 1: Only move to equal values.
#
# def can_move(grid, r, c, nr, nc):
#     return grid[r][c] == grid[nr][nc]
#
# graph = GridGraph(grid, can_move=can_move)
#
#
# Example 2: Move uphill only.
#
# def can_move(grid, r, c, nr, nc):
#     return grid[nr][nc] > grid[r][c]
#
#
# Example 3: Height difference at most 2.
#
# def can_move(grid, r, c, nr, nc):
#     return abs(grid[nr][nc] - grid[r][c]) <= 2
#
# IMPORTANT:
# Directional restrictions may create a directed graph.
# Movement from u to v does not necessarily mean
# movement from v to u is possible.


# ==================================================
# APPLICATIONS / PROBLEM PATTERNS
# ==================================================


# --------------------------------------------------
# PROBLEM 1: SHORTEST PATH IN AN UNWEIGHTED GRID
# --------------------------------------------------
#
# Uses the regular bfs() and bfs_path() functions.
#
# grid = [
#     "S..",
#     ".#.",
#     "..E"
# ]
#
# graph = GridGraph(grid)
#
# start = graph.to_id(0, 0)
# target = graph.to_id(2, 2)
#
# dist, parent, owner, order = bfs(graph.n, graph, start)
#
# print(dist[target])  # 4
#
# Reconstruct path as node IDs:
# path = bfs_path(dist, parent, target)
#
# Convert path into grid coordinates:
# path = [graph.to_coord(u) for u in path]
#
# print(path)
# [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
#
# Complexity: O(R * C).


# --------------------------------------------------
# PROBLEM 2: MULTI-SOURCE BFS ON A GRID
# --------------------------------------------------
#
# Find the shortest distance from the nearest source.
#
# grid = [
#     "S..",
#     ".#.",
#     "..S"
# ]
#
# graph = GridGraph(grid)
#
# sources = []
#
# for r in range(graph.rows):
#     for c in range(graph.cols):
#         if grid[r][c] == "S":
#             sources.append(graph.to_id(r, c))
#
# dist, parent, owner, order = bfs(graph.n, graph, sources)
#
# Distance of cell (0, 2) from nearest source:
#
# u = graph.to_id(0, 2)
# print(dist[u])  # 2
#
# Find coordinates of the nearest source:
#
# if owner[u] != -1:
#     print(graph.to_coord(owner[u]))
#
# Complexity: O(R * C).


# --------------------------------------------------
# PROBLEM 3: DFS ON A GRID
# --------------------------------------------------
#
# Uses the regular dfs() function.
#
# graph = GridGraph(grid)
#
# start = graph.to_id(0, 0)
#
# order, parent, depth = dfs(graph.n, graph, start)
#
# Convert traversal order into coordinates:
#
# order = [graph.to_coord(u) for u in order]
#
# Number of reachable cells:
#
# print(len(order))
#
# Complexity: O(R * C).


# --------------------------------------------------
# PROBLEM 4: SHORTEST PATH IN A WEIGHTED GRID
# --------------------------------------------------
#
# Each cell represents the cost of entering that cell.
#
# grid = [
#     [1, 5],
#     [2, 3]
# ]
#
# def weight(grid, r, c, nr, nc):
#     return grid[nr][nc]
#
# graph = GridGraph(grid, blocked=[], weight=weight)
#
# start = graph.to_id(0, 0)
# target = graph.to_id(1, 1)
#
# dist, parent = dijkstra(graph.n, graph, start)
#
# print(dist[target])  # 5
#
# Path: (0, 0) -> (1, 0) -> (1, 1)
# Cost: 2 + 3 = 5
#
# The starting cell's cost is not included.
#
# IMPORTANT:
# - Dijkstra requires non-negative edge weights.
# - Do not pass a weighted GridGraph to regular BFS.
#
# Complexity: O(R * C * log(R * C)).

# --------------------------------------------------
# PROBLEM 5: COUNT CONNECTED ROOMS USING DSU
# --------------------------------------------------
#
# Works for undirected, unweighted grid graphs.
#
# grid = [
#     "..#",
#     "###",
#     "#.."
# ]
#
# graph = GridGraph(grid)
#
# dsu_init(graph.n)
#
# for u in range(1, graph.n + 1):
#     for v in graph[u]:
#         if u < v:
#             union(u, v)
#
# rooms = count_components(graph.n) - graph.count_blocked()
#
# print(rooms)  # 2
#
# IMPORTANT:
# - u < v prevents processing undirected edges twice.
# - Blocked cells remain isolated DSU components.
# - Subtract them to count only accessible rooms.
#
# Complexity: O(R * C * alpha(R * C)).


# ==================================================
# LIMITATIONS / IMPORTANT NOTES
# ==================================================
#
# 1. Blocked cells still have node IDs and are treated
#    as isolated vertices by graph algorithms.
#
#    When counting connected components, exclude
#    blocked cells from the component count.
#
# 2. Algorithms requiring a complete list of edges
#    may need additional conversion.
#
# 3. Problems involving additional states (keys,
#    remaining health, time, direction, etc.) may
#    require an expanded node representation.
#
# 4. For a simple grid problem with strict time
#    limits, dedicated grid BFS may be faster due
#    to lower function-call and conversion overhead.
#
# 5. The GridGraph does not copy the original grid.
#    Changes to grid values affect future neighbors.
