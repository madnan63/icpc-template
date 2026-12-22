# ==================================================
# COORDINATE COMPRESSION
# ==================================================
#
# Time: O(N log N), Space: O(N)
# Indexing: 1-based ranks
#
# PURPOSE:
# Replace large or arbitrary values with small ranks
# while preserving relative ordering and equality.
#
# CAN BE USED FOR:
# - Inversion counting
# - Frequency counting
# - Fenwick Tree / Segment Tree indexing
# - K-th smallest / largest element
# - Counting smaller or greater elements
# - Order-based comparisons (<, >, <=, >=, ==)
# - Sweep line algorithms
#
# CANNOT DIRECTLY BE USED FOR:
# - Addition and subtraction of original values
# - Multiplication and division of original values
# - GCD, LCM, XOR and modulo of original values
# - Calculating actual distances or differences
# - Calculating sums or averages of original values
#
# IMPORTANT:
# - Preserves ordering and equality, NOT magnitudes.
# - Duplicate values receive the same rank.
# - Supports negative values and zero.
# - Compressed ranks start from 1.
# - Original values can be recovered using values[r-1].
# - For arithmetic, use ranks as indices and store
#   the original values when necessary.

def coordinate_compression(a):
    values = sorted(set(a))
    rank = {x: i + 1 for i, x in enumerate(values)}
    compressed = [rank[x] for x in a]

    return compressed, rank, values


# Example:
# a = [100, 50, 200, 50, 10]
# compressed, rank, values = coordinate_compression(a)
#
# compressed = [3, 2, 4, 2, 1]
# rank[100] = 3
# values[3 - 1] = 100
#
# Number of unique values: len(values)
# Original to compressed: rank[x]
# Compressed to original: values[x - 1]

