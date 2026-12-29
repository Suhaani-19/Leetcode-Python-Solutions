from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # prereq[v] is a bitmask of all u such that u -> v exists
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        NEG_INF = -10**18
        dp = [NEG_INF] * size
        dp[0] = 0

        for mask in range(size):
            cur_profit = dp[mask]
            if cur_profit == NEG_INF:
                continue

            pos = mask.bit_count() + 1  # 1-based position for the next node
            for v in range(n):
                bit = 1 << v
                if (mask & bit) == 0 and (mask & prereq[v]) == prereq[v]:
                    nxt = mask | bit
                    cand = cur_profit + score[v] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand

        return dp[size - 1]