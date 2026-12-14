from functools import cache
class Solution:
    def count(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        
        @cache
        def dfs(i: int, j: int) -> int:
            if i == m or j < 0 or j == n or grid[i][j] == 0:
                return 0
            return min(dfs(i+1, j), dfs(i + 1, j+1), dfs(i + 1, j-1)) + 1

        return sum(max(dfs(i, j) - 1, 0) for i in range(m) for j in range(n))

    def countPyramids(self, grid: list[list[int]]) -> int:
        return self.count(grid) + self.count(grid[::-1])
