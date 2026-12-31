from bisect import bisect_left, bisect_right

# ============================================================
# Longest Increasing Subsequence (LIS)
# ============================================================
#
# Finds the longest strictly increasing subsequence of an array.
# Elements do not need to be contiguous, but their original
# relative order must be preserved.
#
# Example:
#   a = [3, 1, 5, 2, 6, 4, 9]
#   LIS = [1, 2, 4, 9]
#   Length = 4
#
# Time Complexity:  O(n log n)
# Space Complexity: O(n)
#
# ------------------------------------------------------------
# Intuition
# ------------------------------------------------------------
#
# Among subsequences of the same length, prefer the one with
# the smallest ending value, as it is easier to extend.
#
# tails[j]:
#     Smallest possible ending value of an increasing
#     subsequence of length j+1.
#
# idx[j]:
#     Original array index of tails[j].
#
# parent[i]:
#     Index of the previous element in the subsequence
#     ending at index i. Used for reconstruction.
#
# IMPORTANT:
#     tails itself is not necessarily a valid subsequence.
#     Its length always gives the correct LIS length.
#
#     Example:
#         a     = [3, 5, 7, 1, 2]
#         tails = [1, 2, 7]
#         LIS   = [3, 5, 7]
#
# ------------------------------------------------------------
# Variations
# ------------------------------------------------------------
#
# Strictly Increasing     : bisect_left
# Non-Decreasing          : bisect_right
# Strictly Decreasing     : bisect_left  on negated values
# Non-Increasing          : bisect_right on negated values
#
# For decreasing variations, use [-x for x in a].
# Negate the reconstructed values again to restore them.
#
# ------------------------------------------------------------
# Problem Patterns
# ------------------------------------------------------------
#
# 1. Minimum deletions to make array strictly increasing:
#       n - LIS
#
# 2. Minimum deletions to make array non-decreasing:
#       n - LNDS
#
# 3. LCS of two permutations of the same elements:
#       Map elements of the first permutation to their indices.
#       Replace elements of the second permutation with
#       their corresponding indices and find LIS.
#
# 4. Longest Bitonic Subsequence:
#       Compute LIS ending at each index and LDS starting
#       at each index.
#       ans = max(LIS[i] + LDS[i] - 1)
#
# 5. Russian Doll Envelopes:
#       Sort pairs by first value ascending and second
#       value descending, then find LIS on second values.
#
# ============================================================


# ------------------------------------------------------------
# LIS Length Only
# ------------------------------------------------------------

def lis_length(a):
    tails = []

    for x in a:
        j = bisect_left(tails, x)

        if j == len(tails):
            tails.append(x)
        else:
            tails[j] = x

    return len(tails)


# ------------------------------------------------------------
# LIS with Reconstruction
# ------------------------------------------------------------

def lis(a):
    n = len(a)

    tails = []
    idx = []
    parent = [-1] * n

    for i in range(n):

        # Find first position where tails[j] >= a[i]
        j = bisect_left(tails, a[i])

        # Connect to a subsequence of length j
        if j > 0:
            parent[i] = idx[j-1]

        # Extend the longest subsequence
        if j == len(tails):
            tails.append(a[i])
            idx.append(i)

        # Improve ending value for length j+1
        else:
            tails[j] = a[i]
            idx[j] = i

    # Reconstruct by following parent pointers
    ans = []
    cur = idx[-1] if idx else -1

    while cur != -1:
        ans.append(a[cur])  # Use cur instead for original indices
        cur = parent[cur]

    ans.reverse()

    return len(tails), ans


# ------------------------------------------------------------
# Example Usage
# ------------------------------------------------------------

a = [3, 1, 5, 2, 6, 4, 9]

print(lis_length(a))    # 4

length, seq = lis(a)

print(length)           # 4
print(seq)              # [1, 2, 4, 9]
