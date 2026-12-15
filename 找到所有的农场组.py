class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ans: list[list[int]] = []
        m, n = len(land), len(land[0])
        
        def dfs(i: int, j: int, nodes: list[int]) -> None:
            if not (0 <= i < m and 0 <= j < n) or land[i][j] == 0:
                return
            
            land[i][j] = 0
            nodes[2] = i if i > nodes[2] else nodes[2]
            nodes[3] = j if j > nodes[3] else nodes[3]

            dfs(i, j+1, nodes)
            dfs(i+1, j, nodes)
        
        for i, row in enumerate(land):
            for j, num in enumerate(row):
                if num == 0:
                    continue
                nodes: list[int] = [i, j, i, j]
                dfs(i, j, nodes)
                ans.append(nodes)

        return ans

if __name__ == "__main__":
    s = Solution()
    print(s.findFarmland([[1,0,0],[0,1,1],[0,1,1]]))