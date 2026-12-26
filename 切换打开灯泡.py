class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans: set[int] = set()
        for i in bulbs:
            if i in ans:
                ans.remove(i)
                continue
            ans.add(i)
        return sorted(ans)
