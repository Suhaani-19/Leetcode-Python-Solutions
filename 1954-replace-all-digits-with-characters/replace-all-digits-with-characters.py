class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c: str, x: int) -> str:
            return chr(ord(c) + x)

        chars = list(s)
        for i in range(1, len(chars), 2):
            chars[i] = shift(chars[i - 1], int(chars[i]))

        return "".join(chars)