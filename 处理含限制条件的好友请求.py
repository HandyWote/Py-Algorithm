class DSU:
    def __init__(self, n: int) -> None:
        self.parents: list[int] = [i for i in range(n)]
        self.size: list[int] = [1] * n

    def find_root(self, x: int) -> int:
        p: list[int] = self.parents
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x
    
    def union(self, x: int, y: int) -> None:
        xr, yr = self.find_root(x), self.find_root(y)
        if xr == yr:
            return
        if self.size[xr] < self.size[yr]:
            xr, yr = yr, xr
        self.parents[yr] = xr
        self.size[xr] += self.size[yr]

    def is_connected(self, x: int, y: int) -> bool:
        return self.find_root(x) == self.find_root(y)

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        dsu: DSU = DSU(n)
        ans: list[bool] = []
        for s, e in requests:
            if dsu.is_connected(s, e):
                ans.append(True)
                continue
            sr, er = dsu.find_root(s), dsu.find_root(e)
            ok: bool = True
            for u, v in restrictions:
                ur, vr = dsu.find_root(u), dsu.find_root(v)
                if (ur == sr and vr == er) or (ur == er and vr == sr):
                    ok = False
                    break
            if ok:
                dsu.union(s, e)
                ans.append(True)
            else:
                ans.append(False)
        return ans
