from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)

        for start, end in pairs:
            adj[start].append(end)
            out_deg[start] += 1
            in_deg[end] += 1

        # Find the starting node for an Eulerian path if one exists
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        route = []

        def dfs(u: int) -> None:
            while adj[u]:
                v = adj[u].pop()
                dfs(v)
                route.append([u, v])

        dfs(start_node)
        route.reverse()
        return route