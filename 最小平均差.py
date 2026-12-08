class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n: int = len(nums)
        min_index, min_num = 0, float('inf')
        for i in range(1, n):
            nums[i] += nums[i-1]
        for i in range(n-1):
            tmp: int = abs(nums[i]//(i+1) - (nums[-1]-nums[i])//(n-i-1))
            if tmp < min_num:
                min_num = tmp
                min_index = i
        tmp = nums[-1] // n
        if tmp < min_num:
            min_index = n-1
        return min_index
