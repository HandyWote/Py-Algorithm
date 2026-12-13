class Solution:
    def replaceDigits(self, s: str) -> str:
        ans: list[str] = list(s)
        n: int = len(s)
        if n < 2:
            return s
        for i in range(1, n, 2):
            ans[i] = chr(ord(s[i-1]) + int(s[i]))
        return ''.join(ans)


