class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        allowed = {(old, new) for old, new in mappings}

        for start in range(n - m + 1):
            matched = True
            for offset in range(m):
                src = sub[offset]
                tgt = s[start + offset]
                if src != tgt and (src, tgt) not in allowed:
                    matched = False
                    break
            if matched:
                return True

        return False