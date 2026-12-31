# ============================================================
# Counting DP
# ============================================================
#
# Count the number of ways to construct a target sum
# using a given collection of positive integers.
#
# Before solving, ask two questions:
#
# 1. Does order matter?
#       Are [2, 3] and [3, 2] different answers?
#
# 2. Is repetition allowed?
#       Can we use [2, 2, 3] if 2 appears only once
#       in the given collection?
#
# ------------------------------------------------------------
# Example
# ------------------------------------------------------------
#
# coins = [2, 3, 5]
# target = 7
#
# Ordered with repetition:
#       2 + 2 + 3
#       2 + 3 + 2
#       3 + 2 + 2
#       2 + 5
#       5 + 2
#       Answer = 5
#
# Unordered with repetition:
#       2 + 2 + 3
#       2 + 5
#       Answer = 2
#
# Unordered without repetition:
#       2 + 5
#       Answer = 1
#
# Ordered without repetition:
#       2 + 5
#       5 + 2
#       Answer = 2
#
# ------------------------------------------------------------
# DP State
# ------------------------------------------------------------
#
# dp[i]:
#     Number of ways to construct sum i.
#
# Base Case:
#     dp[0] = 1
#
#     There is exactly one way to construct sum 0:
#     choose nothing.
#
# Transition:
#     dp[i] += dp[i-coin]
#
# Final Answer:
#     dp[target]
#
# ------------------------------------------------------------
# Loop Order Cheat Sheet
# ------------------------------------------------------------
#
# Outer Loop     Inner Loop       Type
# ------------------------------------------------------------
# Sum            Coins            Ordered, unlimited
# Coins          Sum ascending    Unordered, unlimited
# Coins          Sum descending   Unordered, once
#
# IMPORTANT:
#     All coin values must be positive integers.
#
#     Duplicate denominations are treated as distinct items.
#     If duplicate values represent the same unlimited
#     denomination, use coins = list(set(coins)).
#
#     Remove modulo operations if exact counts are required.
#
# ============================================================

MOD = 10**9 + 7


# ------------------------------------------------------------
# 1. Ordered with Repetition
# ------------------------------------------------------------
#
# Order matters.
# Each coin can be used unlimited times.
#
# Intuition:
#     For every sum, consider every possible last coin.
#
# Applications:
#     Dice Combinations
#     Coin Combinations I
#     Climbing Stairs
#     K-Tree
#
# Time Complexity:  O(n * target)
# Space Complexity: O(target)

def ordered(coins, target):
    dp = [0] * (target + 1)
    dp[0] = 1

    for i in range(1, target + 1):
        for coin in coins:

            if i >= coin:
                dp[i] = (dp[i] + dp[i-coin]) % MOD

    return dp[target]


# ------------------------------------------------------------
# 2. Unordered with Repetition
# ------------------------------------------------------------
#
# Order does not matter.
# Each coin can be used unlimited times.
#
# Intuition:
#     Process one denomination at a time.
#     Once a denomination is processed, we never
#     return to it.
#
#     Iterating forward allows us to reuse results
#     already updated by the current coin.
#
# Applications:
#     Coin Combinations II
#     Counting integer partitions
#     Unbounded Knapsack (counting version)
#
# Time Complexity:  O(n * target)
# Space Complexity: O(target)

def unordered(coins, target):
    dp = [0] * (target + 1)
    dp[0] = 1

    for coin in coins:
        for i in range(coin, target + 1):

            dp[i] = (dp[i] + dp[i-coin]) % MOD

    return dp[target]


# ------------------------------------------------------------
# 3. Unordered without Repetition
# ------------------------------------------------------------
#
# Order does not matter.
# Each item can be used at most once.
#
# Intuition:
#     Iterate backwards so dp[i-coin] has not yet
#     been updated by the current item.
#
#     This prevents using the same item multiple times.
#
# Applications:
#     Count subsets with a given sum
#     0/1 Knapsack (counting version)
#     Equal sum partition counting
#
# Time Complexity:  O(n * target)
# Space Complexity: O(target)

def unordered_once(coins, target):
    dp = [0] * (target + 1)
    dp[0] = 1

    for coin in coins:
        for i in range(target, coin-1, -1):

            dp[i] = (dp[i] + dp[i-coin]) % MOD

    return dp[target]


# ------------------------------------------------------------
# 4. Ordered without Repetition
# ------------------------------------------------------------
#
# Order matters.
# Each item can be used at most once.
#
# Intuition:
#     First count subsets according to their size.
#
#     A subset containing k distinct items can be
#     arranged in k! different ways.
#
# State:
#     dp[k][i] = number of subsets containing exactly
#                k items with sum i.
#
# Final Answer:
#     Sum of dp[k][target] * k! for all k.
#
# IMPORTANT:
#     Assumes items are distinguishable.
#     If equal values are indistinguishable, multiplying
#     by k! may overcount.
#
# Time Complexity:  O(n^2 * target)
# Space Complexity: O(n * target)

def ordered_once(coins, target):
    n = len(coins)

    dp = [[0] * (target + 1) for _ in range(n + 1)]
    dp[0][0] = 1

    for j, coin in enumerate(coins):

        for k in range(j + 1, 0, -1):
            for i in range(target, coin-1, -1):

                dp[k][i] = (
                    dp[k][i] + dp[k-1][i-coin]
                ) % MOD

    ans = 0
    fact = 1

    for k in range(n + 1):

        if k > 0:
            fact = fact * k % MOD

        ans = (ans + dp[k][target] * fact) % MOD

    return ans



# ------------------------------------------------------------
# Example Usage
# ------------------------------------------------------------

coins = [2, 3, 5]
target = 7

print(ordered(coins, target))          # 5
print(unordered(coins, target))        # 2
print(unordered_once(coins, target))   # 1
print(ordered_once(coins, target))     # 2

print(dice(3))                          # 4
print(k_tree(3, 3, 2))                  # 3
