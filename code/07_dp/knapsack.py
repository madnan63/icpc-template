# ============================================================
# Knapsack DP
# ============================================================
#
# Given n items, each having a weight and a value,
# maximize the total value without exceeding capacity W.
#
# Example:
#     weights = [3, 4, 5]
#     values  = [30, 50, 60]
#     W = 8
#
#     Select items with weights 3 and 5.
#     Maximum value = 90
#
# ------------------------------------------------------------
# Types of Knapsack
# ------------------------------------------------------------
#
# 0/1 Knapsack:
#     Each item can be selected at most once.
#
# Unbounded Knapsack:
#     Each item can be selected unlimited times.
#
# Value-Based Knapsack:
#     Minimize weight for each achievable value.
#     Useful when capacity is too large.
#
# ------------------------------------------------------------
# Loop Direction Cheat Sheet
# ------------------------------------------------------------
#
# Descending:
#     Each item can be used at most once.
#
#     for j in range(W, w-1, -1):
#
# Ascending:
#     Each item can be used unlimited times.
#
#     for j in range(w, W+1):
#
# ------------------------------------------------------------
# Transition Cheat Sheet
# ------------------------------------------------------------
#
# Maximize value:
#     dp[j] = max(dp[j], dp[j-w] + v)
#
# Minimize number of items:
#     dp[j] = min(dp[j], dp[j-w] + 1)
#
# Count ways:
#     dp[j] += dp[j-w]
#
# Check possibility:
#     dp[j] |= dp[j-w]
#
# ------------------------------------------------------------
# Initialization
# ------------------------------------------------------------
#
# Maximize value (at most W):
#     dp = [0] * (W+1)
#
# Maximize value (exactly W):
#     dp = [-inf] * (W+1)
#     dp[0] = 0
#
# Minimize cost:
#     dp = [inf] * (W+1)
#     dp[0] = 0
#
# Count ways:
#     dp = [0] * (W+1)
#     dp[0] = 1
#
# Check possibility:
#     dp = [False] * (W+1)
#     dp[0] = True
#
# IMPORTANT:
#     These implementations assume positive integer weights
#     and non-negative integer values.
#
# ============================================================

INF = float('inf')


# ------------------------------------------------------------
# 1. 0/1 Knapsack (2D DP)
# ------------------------------------------------------------
#
# Each item can be selected at most once.
#
# State:
#     dp[i][j] = maximum value using the first i items
#                with capacity j.
#
# Transition:
#     Skip current item:
#         dp[i-1][j]
#
#     Take current item:
#         dp[i-1][j-w] + v
#
# Final Answer:
#     dp[n][W]
#
# Time Complexity:  O(n*W)
# Space Complexity: O(n*W)

def knapsack_2d(weights, values, W):
    n = len(weights)

    dp = [[0] * (W+1) for _ in range(n+1)]

    for i in range(1, n+1):
        w = weights[i-1]
        v = values[i-1]

        for j in range(W+1):

            # Skip current item
            dp[i][j] = dp[i-1][j]

            # Take current item
            if j >= w:
                dp[i][j] = max(
                    dp[i][j],
                    dp[i-1][j-w] + v
                )

    return dp[n][W]


# ------------------------------------------------------------
# 2. 0/1 Knapsack (Space Optimized)
# ------------------------------------------------------------
#
# State:
#     dp[j] = maximum value achievable with capacity j.
#
# Intuition:
#     We only need information from the previous row.
#
#     Iterating backwards ensures dp[j-w] has not yet
#     been updated by the current item.
#
#     Therefore, each item can be selected at most once.
#
# Applications:
#     Budget allocation
#     Maximum value with limited resources
#     Selecting distinct items under constraints
#
# Time Complexity:  O(n*W)
# Space Complexity: O(W)

def knapsack(weights, values, W):
    dp = [0] * (W+1)

    for w, v in zip(weights, values):

        for j in range(W, w-1, -1):
            dp[j] = max(dp[j], dp[j-w] + v)

    return dp[W]


# ------------------------------------------------------------
# 3. Unbounded Knapsack
# ------------------------------------------------------------
#
# Each item can be selected unlimited times.
#
# Intuition:
#     Iterating forward allows dp[j-w] to contain
#     results already updated by the current item.
#
#     Therefore, the same item can be selected again.
#
# Applications:
#     Rod Cutting
#     Unlimited resource selection
#     Maximum profit with unlimited supplies
#
# Time Complexity:  O(n*W)
# Space Complexity: O(W)

def unbounded_knapsack(weights, values, W):
    dp = [0] * (W+1)

    for w, v in zip(weights, values):

        for j in range(w, W+1):
            dp[j] = max(dp[j], dp[j-w] + v)

    return dp[W]


# ------------------------------------------------------------
# 4. Value-Based Knapsack (0/1)
# ------------------------------------------------------------
#
# Useful when W is extremely large but sum(values)
# is relatively small.
#
# Example Constraints:
#     n <= 100
#     W <= 10**9
#     values[i] <= 1000
#
# Normal Knapsack:
#     O(n*W) is too large.
#
# Value-Based Knapsack:
#     O(n*sum(values)) may be feasible.
#
# State:
#     dp[j] = minimum weight required to achieve
#             exactly j total value.
#
# Transition:
#     dp[j] = min(dp[j], dp[j-v] + w)
#
# Final Answer:
#     Largest j such that dp[j] <= W.
#
# Applications:
#     AtCoder DP Contest E - Knapsack 2
#     Large capacity with small item values
#
# Time Complexity:  O(n*sum(values))
# Space Complexity: O(sum(values))

def value_knapsack(weights, values, W):
    total = sum(values)

    dp = [INF] * (total+1)
    dp[0] = 0

    for w, v in zip(weights, values):

        for j in range(total, v-1, -1):
            dp[j] = min(dp[j], dp[j-v] + w)

    for j in range(total, -1, -1):
        if dp[j] <= W:
            return j

    return 0


# ------------------------------------------------------------
# 5. Minimum Coins (Unbounded)
# ------------------------------------------------------------
#
# Find the minimum number of coins required
# to construct an exact target sum.
#
# Each coin can be used unlimited times.
#
# State:
#     dp[j] = minimum coins required to construct sum j.
#
# Base Case:
#     dp[0] = 0
#
# Transition:
#     dp[j] = min(dp[j], dp[j-coin] + 1)
#
# Returns:
#     Minimum number of coins.
#     -1 if constructing the target is impossible.
#
# Applications:
#     CSES Minimizing Coins
#     Minimum operations to reach a target
#     Minimum number of items for an exact sum
#
# Time Complexity:  O(n*target)
# Space Complexity: O(target)

def min_coins(coins, target):
    dp = [INF] * (target+1)
    dp[0] = 0

    for coin in coins:

        for j in range(coin, target+1):
            dp[j] = min(dp[j], dp[j-coin] + 1)

    return dp[target] if dp[target] != INF else -1


# ------------------------------------------------------------
# 6. Exact Weight Knapsack (0/1)
# ------------------------------------------------------------
#
# Maximize total value while using EXACTLY W weight.
#
# Difference from normal Knapsack:
#     Unreachable states must be initialized to -INF.
#
# Returns:
#     Maximum value for exactly W weight.
#     -1 if impossible.
#
# Time Complexity:  O(n*W)
# Space Complexity: O(W)

def exact_knapsack(weights, values, W):
    dp = [-INF] * (W+1)
    dp[0] = 0

    for w, v in zip(weights, values):

        for j in range(W, w-1, -1):
            dp[j] = max(dp[j], dp[j-w] + v)

    return dp[W] if dp[W] != -INF else -1


# ------------------------------------------------------------
# 7. 0/1 Knapsack with Reconstruction
# ------------------------------------------------------------
#
# Returns:
#     Maximum achievable value.
#     Original indices of selected items (0-based).
#
# Intuition:
#     Start from dp[n][W] and move backwards.
#
#     If dp[i][j] != dp[i-1][j]:
#         Current item was selected.
#         Subtract its weight from remaining capacity.
#
#     Otherwise:
#         An optimal solution exists without this item.
#
# Time Complexity:  O(n*W)
# Space Complexity: O(n*W)

def knapsack_reconstruct(weights, values, W):
    n = len(weights)

    dp = [[0] * (W+1) for _ in range(n+1)]

    for i in range(1, n+1):
        w = weights[i-1]
        v = values[i-1]

        for j in range(W+1):

            dp[i][j] = dp[i-1][j]

            if j >= w:
                dp[i][j] = max(
                    dp[i][j],
                    dp[i-1][j-w] + v
                )

    # Reconstruct selected items
    selected = []
    j = W

    for i in range(n, 0, -1):

        if dp[i][j] != dp[i-1][j]:
            selected.append(i-1)
            j -= weights[i-1]

    selected.reverse()

    return dp[n][W], selected


# ============================================================
# Choosing the Correct Algorithm
# ============================================================
#
# Each item at most once:
#     knapsack()
#
# Each item unlimited times:
#     unbounded_knapsack()
#
# Large W but small sum of values:
#     value_knapsack()
#
# Minimum number of coins:
#     min_coins()
#
# Must fill exactly W:
#     exact_knapsack()
#
# Need selected item indices:
#     knapsack_reconstruct()
#
# Need number of ways:
#     Refer to counting_dp.py
#
# Need to check whether a sum is achievable:
#     Subset Sum DP / Bitset
#
# ============================================================


# ------------------------------------------------------------
# Example Usage
# ------------------------------------------------------------

if __name__ == "__main__":

    weights = [3, 4, 5]
    values = [30, 50, 60]
    W = 8

    print(knapsack_2d(weights, values, W))         # 90
    print(knapsack(weights, values, W))            # 90
    print(unbounded_knapsack(weights, values, W))  # 100
    print(value_knapsack(weights, values, W))      # 90
    print(exact_knapsack(weights, values, W))      # 90

    best, selected = knapsack_reconstruct(weights, values, W)

    print(best)        # 90
    print(selected)    # [0, 2]

    coins = [1, 3, 4]

    print(min_coins(coins, 6))   # 2
    print(min_coins([3, 5], 7))  # -1
