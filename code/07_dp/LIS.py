#TC: nlog(n)

from bisect import bisect_left

def lis(a):
    n = len(a)

    tails = []
    idx = []
    parent = [-1] * n

    for i in range(n):
        j = bisect_left(tails, a[i])

        if j > 0:
            parent[i] = idx[j-1]

        if j == len(tails):
            tails.append(a[i])
            idx.append(i)
        else:
            tails[j] = a[i]
            idx[j] = i

    # Reconstruct LIS
    ans = []
    cur = idx[-1] if idx else -1

    while cur != -1:
        ans.append(a[cur])
        cur = parent[cur]

    ans.reverse()

    return len(tails), ans
