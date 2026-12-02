from collections import defaultdict, deque

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        s_list: list[str] = list(s)
        tree: list[list[int]] = self.bfs(pairs)
        for group in tree:
            s_group: list[str] = [s_list[x] for x in group]
            s_group.sort()
            for i, c in enumerate(s_group):
                s_list[group[i]] = c
        return ''.join(s_list)
    
    @staticmethod
    def bfs(pairs: list[list[int]]) -> list[list[int]]:
        parents: defaultdict[int, list[int]] = defaultdict(list)
        for u, v in pairs:
            parents[u].append(v)
            parents[v].append(u)
        seen: set[int] = set()
        ans: list[list[int]] = []
        for start in parents:
            if start in seen:
                continue
            que: deque[int] = deque([start])
            seen.add(start)
            comp: list[int] = []
            while que:
                node: int = que.popleft()
                comp.append(node)
                for neighbor in parents[node]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        que.append(neighbor)
            comp.sort()
            ans.append(comp)
        return ans
