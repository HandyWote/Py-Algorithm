
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d: dict[int, int] = {n: i for i, n in enumerate(nums)}
        for old, new in operations:
            index: int = d[old]
            nums[index] = new
            _ = d.pop(old)
            d[new] = index
        return nums

