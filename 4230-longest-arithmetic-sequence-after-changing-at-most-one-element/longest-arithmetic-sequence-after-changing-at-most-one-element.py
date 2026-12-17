from typing import List


class Solution:

    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest arithmetic subarray ending at i
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i]: length of longest arithmetic subarray starting at i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # Base answer: extend any existing arithmetic subarray by 1 if possible
        ans = max(left)
        if ans < n:
            ans += 1

        # Try replacing each index i
        for i in range(n):
            # Extend left subarray ending at i - 1 by replacing nums[i]
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Extend right subarray starting at i + 1 by replacing nums[i]
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            # Bridge left and right around i using a single common difference d
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2

                    # Left contribution ending at i - 1 with difference d
                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        l_len = left[i - 1]
                    else:
                        l_len = 1

                    # Right contribution starting at i + 1 with difference d
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        r_len = right[i + 1]
                    else:
                        r_len = 1

                    # l_len elements + replaced nums[i] + r_len elements
                    ans = max(ans, l_len + 1 + r_len)

        return ans