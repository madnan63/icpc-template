# ==================================================
# INVERSION COUNTING
# ==================================================
#
# Definition:
# An inversion is a pair (i, j) where:
# i < j and a[i] > a[j]
#
# Example:
# a = [3, 1, 4, 2]
# Inversions: (3, 1), (3, 2), (4, 2)
# Answer: 3
#
# CAN BE USED FOR:
# - Counting out-of-order pairs
# - Minimum adjacent swaps required to sort an array
# - Measuring how unsorted an array is
# - Comparing relative order of two permutations
# - Counting smaller elements to the right
# - Counting greater elements to the left
#
# CANNOT DIRECTLY BE USED FOR:
# - Minimum arbitrary swaps required to sort
# - Counting increasing pairs
# - Counting equal pairs
# - Finding the actual inversion pairs
#
# IMPORTANT:
# - Equal elements do NOT form inversions.
# - Maximum inversions: n * (n - 1) // 2
# - Sorted ascending array: 0 inversions
# - Strictly descending array: maximum inversions
# - Traverse the array from right to left.
# - BIT stores frequencies, NOT original values.
# - query(x - 1) counts elements smaller than x.
# - Both functions reset the existing Fenwick Tree.
#
# DEPENDENCIES:
# - Fenwick Tree
# - Coordinate Compression (for large/arbitrary values)
#
# N = Fenwick Tree capacity
# n = array length


#Fenwick Tree and Coordinate compression code are integrated with same template
from fenwick_tree import N, build, query, update
from coordinate_compression import coordinate_compression


# --------------------------------------------------
# WITHOUT COORDINATE COMPRESSION
# --------------------------------------------------
#
# Use when all values are in [1, N].
# Time: O(N + n log N)
# Auxiliary space: O(1), excluding existing BIT

def count_inversions(a):
    if a and (min(a) < 1 or max(a) > N):
        raise ValueError("Values exceed BIT index range")

    build([])

    ans = 0

    for x in reversed(a):
        ans += query(x - 1)
        update(x, 1)

    return ans


# Example:
# count_inversions([5, 3, 2, 4, 1])  # 8


# --------------------------------------------------
# WITH COORDINATE COMPRESSION
# --------------------------------------------------
#
# Use when:
# - Values are very large.
# - Values are negative.
# - Values contain zero.
#
# Number of unique values must not exceed N.
# Time: O(n log n + N + n log N)
# Auxiliary space: O(n), excluding existing BIT

def count_inversions_compressed(a):
    compressed, rank, values = coordinate_compression(a)

    return count_inversions(compressed)


# Example:
# count_inversions_compressed([100, 50, 200, 50, 10])
# Output: 7
