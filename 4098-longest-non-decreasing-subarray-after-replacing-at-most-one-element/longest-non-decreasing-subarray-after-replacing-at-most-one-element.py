from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        pref = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1

        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        ans = max(max(pref), max(suff))

        for i in range(n):
            left = pref[i - 1] if i > 0 else 0
            right = suff[i + 1] if i + 1 < n else 0

            # Extend either side by replacing nums[i]
            ans = max(ans, left + 1, right + 1)

            # Bridge left and right subarrays if compatible
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left + 1 + right)

        return ans