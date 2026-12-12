class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Track the two largest absolute values in a single pass
        max1 = 0
        max2 = 0
        for x in nums:
            val = abs(x)
            if val >= max1:
                max2 = max1
                max1 = val
            elif val > max2:
                max2 = val
        return 100_000 * max1 * max2