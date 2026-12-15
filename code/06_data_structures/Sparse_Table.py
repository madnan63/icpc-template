# ==================================================
# SPARSE TABLE - STATIC RANGE QUERIES
# ==================================================
#
# Indexing: 0-based
# Range queries: [l, r] inclusive
#
# Build: O(N log N)
# Query: O(1)
# Space: O(N log N)
#
# SUPPORTED OPERATIONS:
# MIN, MAX, GCD, AND, OR
#
# IMPORTANT:
# - The array must remain unchanged.
# - Query operation must be idempotent.
# - Changing combine requires rebuilding.
# - SUM and XOR are NOT supported by this O(1) query.


from math import gcd


# ==================================================
# CONFIGURATION
# ==================================================
# MIN: combine = min
# MAX: combine = max
# GCD: combine = gcd
# AND: combine = lambda a,b: a&b
# OR:  combine = lambda a,b: a|b

combine = min

n = 0
table = []


# ==================================================
# BUILD SPARSE TABLE - O(N log N)
# ==================================================
# table[j][i] stores the combined result
# of 2^j elements starting at index i.
#
# table[0] -> intervals of length 1
# table[1] -> intervals of length 2
# table[2] -> intervals of length 4
# table[3] -> intervals of length 8

def build(values):
    global n, table

    n = len(values)

    if n == 0:
        raise ValueError("Array must not be empty")

    table = [values[:]]

    j = 1

    while (1 << j) <= n:
        prev = table[j - 1]
        half = 1 << (j - 1)
        width = 1 << j

        row = [
            combine(prev[i], prev[i + half])
            for i in range(n - width + 1)
        ]

        table.append(row)
        j += 1


# ==================================================
# RANGE QUERY - O(1)
# ==================================================
# Returns the result of inclusive range [l, r].
#
# Uses two intervals of length 2^k.
# These intervals may overlap.
#
# Overlapping works for MIN, MAX, GCD, AND, OR.

def query(l, r):
    k = (r - l + 1).bit_length() - 1

    return combine(
        table[k][l],
        table[k][r - (1 << k) + 1]
    )


'''
==========================
USAGE
==========================
'''


a = [8, 3, 5, 1, 6]

#Range minimum
combine = min
build(a)

print(query(0, 2))  # 3
print(query(1, 3))  # 1
print(query(2, 4))  # 1

#Range maximum
combine = max
build(a)

print(query(1, 3))  # 5

#Range GCD
combine = gcd

a = [12, 18, 6, 15]

build(a)

print(query(0, 2))  # 6






