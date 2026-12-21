from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_lengths(s: str, idx: int):
            lengths = []
            val = 0
            for k in range(idx, min(idx + 3, len(s))):
                if not s[k].isdigit():
                    break
                val = val * 10 + int(s[k])
                lengths.append((val, k + 1))
            return lengths

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Expand numeric segments on s1
            if i < n1 and s1[i].isdigit():
                for val, ni in parse_lengths(s1, i):
                    if dp(ni, j, diff + val):
                        return True

            # Expand numeric segments on s2
            if j < n2 and s2[j].isdigit():
                for val, nj in parse_lengths(s2, j):
                    if dp(i, nj, diff - val):
                        return True

            # Consume letters against existing diff or directly when aligned
            if diff == 0:
                if i < n1 and j < n2 and s1[i].isalpha() and s2[j].isalpha():
                    return s1[i] == s2[j] and dp(i + 1, j + 1, 0)
            elif diff > 0:
                if j < n2 and s2[j].isalpha():
                    return dp(i, j + 1, diff - 1)
            else:  # diff < 0
                if i < n1 and s1[i].isalpha():
                    return dp(i + 1, j, diff + 1)

            return False

        return dp(0, 0, 0)