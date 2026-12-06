# from collections import defaultdict, deque


# class Solution:
#    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
#        n: int = len(pairs)
#        adj: defaultdict[int, list[int]] = defaultdict(list)
#        q: deque[tuple[list[list[int]], set[tuple[int, int]]]] = deque()
#        for u, v in pairs:
#            adj[u].append(v)
#            q.append(([[u, v]], {(u, v)}))
        
#        while q:
#            path, used = q.popleft()
#            if len(used) == n:
#                return path
#            for neighbor in adj[path[-1][-1]]:
#                q.append((path+[[path[-1][-1], neighbor]], used | {(path[-1][-1], neighbor)}))
#        return []


from collections import defaultdict


class Solution:
    def __init__(self) -> None:
        self.adj: defaultdict[int, list[int]] = defaultdict(list)
        self.indeg: defaultdict[int, int] = defaultdict(int)
        self.outdeg: defaultdict[int, int] = defaultdict(int)
        self.path: list[int] = []

    def _init_graph(self, pairs: list[list[int]]) -> None:
        for u, v in pairs:
            self.adj[u].append(v)
            self.indeg[v] += 1
            self.outdeg[u] += 1

    def _find_start(self, default: int) -> int:
        for node in self.outdeg:
            if self.outdeg[node] == self.indeg[node] + 1:
                return node
        return default

    def _dfs(self, x: int) -> None:
        while self.adj[x]:
            nxt = self.adj[x].pop()
            self._dfs(nxt)
        self.path.append(x)

    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        self._init_graph(pairs)

        start = self._find_start(pairs[0][0])
        self._dfs(start)

        self.path.reverse()
        p = self.path
        return [[p[i], p[i + 1]] for i in range(len(p) - 1)]
