# ==================================================
# WEIGHTED INVERSIONS
# ==================================================
#
# Count only pairs with i < j and a[i] > a[j].
# Equal values share a rank and never contribute.
#
# Weight          Function
# a[i] - a[j]     weighted_difference(a)
# a[i] + a[j]     weighted_sum(a)
# a[i] * a[j]     weighted_product(a)
# j - i           weighted_distance(a)
#
# Use 1-based ranks for BIT indices and original
# values or positions for arithmetic.
#
# n = array length, N = global Fenwick capacity
# Time: O(n log n + N + n log N)
# Space: O(n + N), including the shared BIT
# Each call overwrites the global BIT.
# build([]) resets all N positions on every pass.

from fenwick_tree import N, build, query, update
from coordinate_compression import coordinate_compression


def _weighted_inversion(a, mode):
    compressed, _, values = coordinate_compression(a)
    if len(values) > N:
        raise ValueError("Unique values exceed BIT capacity")

    ans = 0
    indices = range(len(a) - 1, -1, -1)

    # Pass 1: count smaller elements to the right.
    # Add a[i] once per inversion, or subtract i
    # for distance. Products only need pass 2.
    if mode != "product":
        build([])
        for i in indices:
            r = compressed[i]
            cnt = query(r - 1)
            if mode == "distance":
                ans -= i * cnt
            else:
                ans += a[i] * cnt
            update(r, 1)

    # Pass 2: reuse the BIT to sum a[j] or j
    # over the same smaller elements.
    build([])
    for i in indices:
        r = compressed[i]
        total = query(r - 1)

        if mode == "difference":
            ans -= total
        elif mode == "product":
            ans += a[i] * total
        else:
            ans += total

        update(r, i if mode == "distance" else a[i])

    return ans


def weighted_difference(a):
    return _weighted_inversion(a, "difference")


def weighted_sum(a):
    return _weighted_inversion(a, "sum")


def weighted_product(a):
    return _weighted_inversion(a, "product")


def weighted_distance(a):
    return _weighted_inversion(a, "distance")


# Example: [3, 1, 4, 2]
# Inversion pairs by value: (3, 1), (3, 2), (4, 2)
#
# a = [3, 1, 4, 2]
# print(weighted_difference(a))  # 5
# print(weighted_sum(a))         # 15
# print(weighted_product(a))     # 17
# print(weighted_distance(a))    # 5
