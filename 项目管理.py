from collections import defaultdict, deque


class Solution:
    def sortItems(self, _: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        project_by_group, group_of_project = self.project_sort(m, group)

        sorted_by_group = self.sort_within_groups(project_by_group, group_of_project, beforeItems)
        if sorted_by_group is None:
            return []

        group_order = self.sort_between_groups(project_by_group, group_of_project, beforeItems)
        if group_order is None:
            return []

        return self.assemble(group_order, sorted_by_group)

    @staticmethod
    def project_sort(m: int, group: list[int]) -> tuple[defaultdict[int, list[int]], defaultdict[int, int]]:
        project_by_group: defaultdict[int, list[int]] = defaultdict(list)
        group_of_project: defaultdict[int, int] = defaultdict(int)
        j: int = m
        for p, g in enumerate(group):
            if g == -1:
                g = j
                j += 1
            project_by_group[g].append(p)
            group_of_project[p] = g
        return project_by_group, group_of_project

    @staticmethod
    def sort_within_groups(project_by_group: defaultdict[int, list[int]], group_of_project: defaultdict[int, int], before_items: list[list[int]]) -> defaultdict[int, list[int]] | None:
        sorted_by_group: defaultdict[int, list[int]] = defaultdict(list)

        for g, projects in project_by_group.items():
            adj: defaultdict[int, list[int]] = defaultdict(list)
            indeg: defaultdict[int, int] = defaultdict(int)

            for p in projects:
                for pre in before_items[p]:
                    if group_of_project[pre] == g:
                        adj[pre].append(p)
                        indeg[p] += 1

            order: list[int] = []
            q: deque[int] = deque(p for p in projects if indeg[p] == 0)
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)

            if len(order) != len(projects):
                return None

            sorted_by_group[g] = order

        return sorted_by_group

    @staticmethod
    def sort_between_groups(project_by_group: defaultdict[int, list[int]], group_of_project: defaultdict[int, int], before_items: list[list[int]]) -> list[int] | None:
        adj: defaultdict[int, set[int]] = defaultdict(set)
        indeg: defaultdict[int, int] = defaultdict(int, {g: 0 for g in project_by_group})

        for p, pres in enumerate(before_items):
            for pre in pres:
                gp, gpre = group_of_project[p], group_of_project[pre]
                if gpre != gp and gp not in adj[gpre]:
                    adj[gpre].add(gp)
                    indeg[gp] += 1

        order: list[int] = []
        q: deque[int] = deque(g for g in project_by_group if indeg[g] == 0)
        while q:
            u = q.popleft()
            order.append(u)
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)

        if len(order) != len(project_by_group):
            return None

        return order

    @staticmethod
    def assemble(group_order: list[int], sorted_by_group: defaultdict[int, list[int]]) -> list[int]:
        result: list[int] = []
        for g in group_order:
            result.extend(sorted_by_group[g])
        return result
