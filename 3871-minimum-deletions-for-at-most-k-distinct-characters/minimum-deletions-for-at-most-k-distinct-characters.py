from collections import Counter


class Solution:

    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        extra = len(freq) - k
        if extra <= 0:
            return 0
        counts = sorted(freq.values())
        return sum(counts[:extra])