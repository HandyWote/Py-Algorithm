class Solution:
    def appealSum(self, s: str) -> int:
        ans: int = 0
        f: int = 0
        last: dict[str, int] = {}
        for i, ch in enumerate(s):
            f += i - last.get(ch, -1)
            ans += f
            last[ch] = i
        return ans