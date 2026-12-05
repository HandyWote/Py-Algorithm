class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n: int = len(s)
        for i, c in enumerate(s[:n//2 + 1]):
            if c == s[n-i-1]:
                return i
        return -1
