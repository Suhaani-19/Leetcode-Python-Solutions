class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_directed(step_r: int) -> int:
            dp = [[0] * n for _ in range(m)]
            total = 0

            start_r = m - 1 if step_r == 1 else 0
            end_r = -1 if step_r == 1 else m

            for r in range(start_r, end_r, -step_r):
                for c in range(n):
                    if grid[r][c] == 0:
                        continue

                    next_r = r + step_r
                    if 0 <= next_r < m:
                        left = dp[next_r][c - 1] if c - 1 >= 0 else 0
                        mid = dp[next_r][c]
                        right = dp[next_r][c + 1] if c + 1 < n else 0
                        dp[r][c] = 1 + min(left, mid, right)
                    else:
                        dp[r][c] = 1

                    # Height >= 2 has more than 1 cell
                    if dp[r][c] >= 2:
                        total += dp[r][c] - 1

            return total

        # step_r = +1 looks downward (normal pyramids)
        # step_r = -1 looks upward (inverse pyramids)
        return count_directed(1) + count_directed(-1)