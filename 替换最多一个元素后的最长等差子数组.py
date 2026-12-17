class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        pre: list[int] = [0] * n
        pre[0] = 1
        k: int = nums[1] - nums[0]
        pre[1] = 2
        ans: int = 2

        for i in range(2, n):
            nk: int = nums[i] - nums[i-1]
            if nk == k:
                pre[i] = pre[i-1] + 1
            else:
                k = nk
                pre[i] = 2
            ans = max(ans, pre[i])

        suf: list[int] = [0] * n
        suf[n-1] = 1
        suf[n-2] = 2
        k = nums[n-1] - nums[n-2]
        for i in range(n-3, -1, -1):
            nk = nums[i+1] - nums[i]
            if nk == k:
                suf[i] = suf[i+1] + 1
            else:
                k = nk
                suf[i] = 2

        for i in range(n):
            if i >= 2:
                ans = max(ans, pre[i-1] + 1)

            if i + 2 < n:
                ans = max(ans, suf[i+1] + 1)

            if 0 < i < n - 1:
                gap: int = nums[i+1] - nums[i-1]
                if gap % 2 == 0:
                    step: int = gap // 2
                    length: int = 3
                    if i >= 2 and nums[i-1] - nums[i-2] == step:
                        length += pre[i-1] - 1
                    if i + 2 < n and nums[i+2] - nums[i+1] == step:
                        length += suf[i+1] - 1
                    ans = max(ans, length)

        return ans
