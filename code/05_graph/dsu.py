## initialize n nodes where each node is a componant
## Node:    1  2  3  4  5
## Parent:  1  2  3  4  5
## Size:    1  1  1  1  1


parent = []
size = []


# Initialization: O(n)
def dsu_init(n):
    global parent, size

    parent = list(range(n + 1))
    size = [1] * (n + 1)

# TC: O(1)
def find(u):
    root = u

    while parent[root] != root:
        root = parent[root]

    while u != root:
        nxt = parent[u]
        parent[u] = root
        u = nxt

    return root

# TC: O(1)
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

# TC: O(1)
def connected(u,v):
    return find(u)==find(v)
    
# TC: O(1)
def component_size(u):
    return size[find(u)]
    
# TC: O(N)
def count_components(n):
    return sum(parent[i]==i for i in range(1,n+1))
    
# TC: O(N)
#from collections import defaultdict 
def get_components(n):
    components = defaultdict(list)

    for u in range(1, n + 1):
        components[find(u)].append(u)
        
    return components
