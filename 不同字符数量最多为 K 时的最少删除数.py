class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # from collections import Counter
        # from heapq import heapify, heappop
        # # from pprint import pprint
        # c: Counter[str] = Counter(s)
        # heap: list[int] = list(c.values())
        # heapify(heap)
        # ans: int = 0

        # while len(heap) > k:
        #     ans += heappop(heap)
        #     # pprint(heap)
        # return ans
        cnt: list[int] = [0] * 26
        for i in s:
            cnt[ord(i) - ord('a')] += 1
        cnt.sort()
        return sum(cnt[:-k])

    
if __name__ == "__main__":
    s = Solution()
    print(s.minDeletion('yyyzz', 1))
