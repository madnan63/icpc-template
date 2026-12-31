# ============================================================
# Longest Common Subsequence (LCS)
# ============================================================
#
# Finds the longest subsequence common to two sequences.
# Elements do not need to be contiguous, but their relative
# order must be preserved in both sequences.
#
# Works with strings and arrays.
#
# Example:
#     a = "ABCDE"
#     b = "ACE"
#
#     LCS = "ACE"
#     Length = 3
#
# Time Complexity:  O(n*m)
# Space Complexity: O(n*m)
#
# ------------------------------------------------------------
# DP State
# ------------------------------------------------------------
#
# dp[i][j]:
#     Length of the longest common subsequence between
#     a[:i] and b[:j].
#
# Base Case:
#     dp[i][0] = 0
#     dp[0][j] = 0
#
#     LCS with an empty sequence is always 0.
#
# ------------------------------------------------------------
# Transitions
# ------------------------------------------------------------
#
# Case 1: Characters match
#
#     if a[i-1] == b[j-1]:
#         dp[i][j] = dp[i-1][j-1] + 1
#
#     Include the matching element and consume both.
#
# Case 2: Characters do not match
#
#     else:
#         dp[i][j] = max(dp[i-1][j], dp[i][j-1])
#
#     Either skip an element from a or skip one from b.
#     Choose whichever gives the maximum length.
#
# Final Answer:
#     dp[n][m]
#
#     DP values are non-decreasing along each row
#     and column.
#
# ------------------------------------------------------------
# Problem Patterns
# ------------------------------------------------------------
#
# 1. Longest Palindromic Subsequence:
#       LCS(a, a[::-1])
#
# 2. Minimum deletions to make a string palindrome:
#       n - LCS(a, a[::-1])
#
# 3. Minimum insertions to make a string palindrome:
#       n - LCS(a, a[::-1])
#
# 4. Shortest Common Supersequence length:
#       n + m - LCS(a, b)
#
# 5. Minimum total deletions to make two strings equal:
#       n + m - 2 * LCS(a, b)
#
# 6. Minimum insertions and deletions to convert a into b:
#       Deletions  = n - LCS(a, b)
#       Insertions = m - LCS(a, b)
#
# 7. Check if a is a subsequence of b:
#       LCS(a, b) == len(a)
#       Two pointers is more efficient for this problem.
#
# 8. LCS of two permutations of the same elements:
#       Map elements of the first permutation to indices.
#       Replace elements of the second permutation with
#       their corresponding indices and find LIS.
#       Time Complexity: O(n log n)
#
# ------------------------------------------------------------
# LCS vs Longest Common Substring
# ------------------------------------------------------------
#
# Subsequence:
#     Skipping elements is allowed.
#
# Substring:
#     Elements must be contiguous.
#     On mismatch, set dp[i][j] = 0.
#     Answer = maximum value anywhere in the DP table.
#
# ============================================================


# ------------------------------------------------------------
# LCS Length Only
# ------------------------------------------------------------

def lcs_length(a, b):
    n, m = len(a), len(b)

    dp = [[0] * (m+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for j in range(1, m+1):

            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1

            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[n][m]


# ------------------------------------------------------------
# LCS with Reconstruction
# ------------------------------------------------------------

def lcs(a, b):
    n, m = len(a), len(b)

    dp = [[0] * (m+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for j in range(1, m+1):

            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1

            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # Reconstruct one valid LCS
    ans = []

    i, j = n, m

    while i > 0 and j > 0:

        # Matching element belongs to an optimal LCS
        if a[i-1] == b[j-1]:
            ans.append(a[i-1])
            i -= 1
            j -= 1

        # Skip element from a
        elif dp[i-1][j] >= dp[i][j-1]:
            i -= 1

        # Skip element from b
        else:
            j -= 1

    ans.reverse()

    return dp[n][m], ans


# ------------------------------------------------------------
# Example Usage
# ------------------------------------------------------------

a = "ABCDE"
b = "ACE"

print(lcs_length(a, b))    # 3

length, seq = lcs(a, b)

print(length)              # 3
print("".join(seq))        # ACE


# Example with arrays

a = [1, 3, 4, 5, 6]
b = [1, 4, 6]

length, seq = lcs(a, b)

print(length)              # 3
print(seq)                 # [1, 4, 6]
