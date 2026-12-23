class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        curr = 0
        total = 0

        for i, ch in enumerate(s):
            prev = last.get(ch, -1)
            curr += i - prev
            total += curr
            last[ch] = i

        return total