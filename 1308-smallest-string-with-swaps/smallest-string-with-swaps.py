from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]  # Path compression
                i = parent[i]
            return i

        def union(i: int, j: int) -> None:
            root_i, root_j = find(i), find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        # 1. Group connected indices together
        for a, b in pairs:
            union(a, b)

        # 2. Collect indices and characters per connected component
        comp_indices = defaultdict(list)
        comp_chars = defaultdict(list)
        for i in range(n):
            root = find(i)
            comp_indices[root].append(i)
            comp_chars[root].append(s[i])

        # 3. Sort characters in each component and place at sorted indices
        res = list(s)
        for root in comp_indices:
            comp_indices[root].sort()
            comp_chars[root].sort()
            for idx, ch in zip(comp_indices[root], comp_chars[root]):
                res[idx] = ch

        return "".join(res)