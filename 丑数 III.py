from math import lcm
from bisect import bisect_left
class Solution:
    def __init__(self) -> None:
        self.a = 0
        self.b = 0
        self.c = 0
        self.n = 0
        self.lcm_ab = 0
        self.lcm_ac = 0
        self.lcm_bc = 0
        self.lcm_abc = 0
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        self.a: int = a
        self.b: int = b
        self.c: int = c
        self.n: int = n
        self.lcm_ab: int = lcm(a, b)
        self.lcm_ac: int = lcm(a, c)
        self.lcm_bc: int = lcm(b, c)
        self.lcm_abc: int = lcm(self.lcm_ab, c)

        right: int = min(min(a, b, c) * n, 2_000_000_000)
        return bisect_left(range(right), True, key=self.check)


    def check(self, x: int) -> bool:
        return x // self.a + x // self.b + x // self.c - x // self.lcm_ab - x // self.lcm_ac - x // self.lcm_bc + x // self.lcm_abc >= self.n

if __name__ == '__main__':
    s = Solution()
    print(s.nthUglyNumber(3, 2, 3, 5))
    print(s.nthUglyNumber(4, 2, 3, 4))
    print(s.nthUglyNumber(5, 2, 11, 13))
