## Overall TC for each ops: O(n)

## initialize n nodes where each node is a componant
## Node:    1  2  3  4  5
## Parent:  1  2  3  4  5
## Size:    1  1  1  1  1


parent = []
size = []


def dsu_init(n):
    global parent, size

    parent = list(range(n + 1))
    size = [1] * (n + 1)


def find(u):
    root = u

    while parent[root] != root:
        root = parent[root]

    while u != root:
        nxt = parent[u]
        parent[u] = root
        u = nxt

    return root


def union(u, v):
    u = find(u)
    v = find(v)

    if u == v:
        return False #cycle detected

    if size[u] < size[v]:
        u, v = v, u

    parent[v] = u
    size[u] += size[v]

    return True

def connected(u,v):
    return find(u)==find(v)

def component_size(u):
    return size[find(u)]

def count_components(n):
    return sum(parent[i]==i for i in range(1,n+1))
