from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        INF = 10**30

        # dp[i] = min cost to divide nums[0..i-1] with upfront suffix-k charges
        dp = [INF] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            pn_i = pref_nums[i]
            pc_i = pref_cost[i]
            best = INF
            for j in range(i):
                val = (
                    dp[j]
                    + pn_i * (pc_i - pref_cost[j])
                    + k * (total_cost - pref_cost[j])
                )
                if val < best:
                    best = val
            dp[i] = best

        return dp[n]