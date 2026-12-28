class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n, i + v + 1)
                diff[left] += 1
                diff[right] -= 1

        ans = 0
        cov = 0
        dark = 0

        for i in range(n):
            cov += diff[i]
            if cov == 0:
                dark += 1
            else:
                ans += (dark + 2) // 3
                dark = 0

        ans += (dark + 2) // 3
        return ans