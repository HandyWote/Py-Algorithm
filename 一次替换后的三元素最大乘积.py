class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort(key=lambda x: abs(x))
        ans: int = 1
        for i in range(-1, -3, -1):
            ans *= nums[i]
        ans *= 100000
        return abs(ans)

if __name__ == "__main__":
    s = Solution()
    print(s.maxProduct([-5,7,0]))
    print(s.maxProduct([-4,-2,-1,-3]))
    print(s.maxProduct([0,10,0]))
