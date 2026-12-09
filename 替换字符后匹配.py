class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mapset: set[tuple[str, str]] = {(a, b) for a, b in mappings}
        
        for i in range(len(sub), len(s)+1):
            for x, y in zip(sub, s[i-len(sub): i]):
                if x != y and (x, y) not in mapset:
                    break
            else:
                return True
        return False

if __name__ == "__main__":
    s = Solution()
    print(s.matchReplacement("fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]]))
