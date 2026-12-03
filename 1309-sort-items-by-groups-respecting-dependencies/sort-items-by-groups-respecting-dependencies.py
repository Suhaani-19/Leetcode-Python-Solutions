from collections import defaultdict, deque


class Solution:

    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Step 1: Give each ungrouped item (-1) its own unique group ID
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        # Step 2: Build item graph and group graph
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(set)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                # Item dependency: prev must come before curr
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Cross-group dependency: group[prev] must come before group[curr]
                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_graph[prev_group]:
                    group_graph[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(
            num_nodes: int, adj: dict, indegree: list[int]
        ) -> list[int]:
            queue = deque([i for i in range(num_nodes) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == num_nodes else []

        # Step 3: Sort items and sort groups
        sorted_items = topo_sort(n, item_graph, item_indegree)
        if not sorted_items:
            return []

        sorted_groups = topo_sort(total_groups, group_graph, group_indegree)
        if not sorted_groups:
            return []

        # Step 4: Bucket sorted items by group and combine in sorted group order
        items_by_group = defaultdict(list)
        for item in sorted_items:
            items_by_group[group[item]].append(item)

        result = []
        for grp in sorted_groups:
            result.extend(items_by_group[grp])

        return result