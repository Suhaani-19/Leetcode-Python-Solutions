class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref_end[i]: earliest index in t where s[:i] ends (-1 if impossible)
        pref_end = [-1] * (n + 1)
        pref_end[0] = -1
        pos = 0
        for i in range(1, n + 1):
            while pos < m and t[pos] != s[i - 1]:
                pos += 1
            if pos == m:
                break
            pref_end[i] = pos
            pos += 1

        # Already a subsequence with 0 replacements
        if pref_end[n] != -1:
            return True

        # suff_start[i]: latest index in t where s[i:] starts (-1 if impossible)
        suff_start = [-1] * (n + 1)
        suff_start[n] = m
        pos = m - 1
        for i in range(n - 1, -1, -1):
            while pos >= 0 and t[pos] != s[i]:
                pos -= 1
            if pos < 0:
                break
            suff_start[i] = pos
            pos -= 1

        # Try replacing s[i] at some index k in t strictly between pref_end[i] and suff_start[i + 1]
        for i in range(n):
            p = pref_end[i]
            q = suff_start[i + 1]
            if (i == 0 or p != -1) and q != -1 and p + 1 < q:
                return True

        return False