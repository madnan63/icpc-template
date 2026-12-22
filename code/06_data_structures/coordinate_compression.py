# COORDINATE COMPRESSION
# Time: O(N log N), Space: O(N)
# 1-based ranks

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
#
# Preserves ordering and equality,
# but not numerical differences.
