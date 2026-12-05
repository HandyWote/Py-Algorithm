from collections import deque


table: dict[str, str] = {
    'a': 'b',
    'b': 'c',
    'c': 'd',
    'd': 'e',
    'e': 'f',
    'f': 'g',
    'g': 'h',
    'h': 'i',
    'i': 'j',
    'j': 'k',
    'k': 'l',
    'l': 'm',
    'm': 'n',
    'n': 'o',
    'o': 'p',
    'p': 'q',
    'q': 'r',
    'r': 's',
    's': 't',
    't': 'u',
    'u': 'v',
    'v': 'w',
    'w': 'x',
    'x': 'y',
    'y': 'z',
    'z': 'a'
}

class Solution:
    def resultingString(self, s: str) -> str:
        q: deque[str] = deque()
        for ch in s:
            if q and (q[-1] == table[ch] or table[q[-1]] == ch):
                _ = q.pop()
            else:
                q.append(ch)
        return ''.join(q)
                

if __name__ == "__main__":
    s = Solution()
    print(s.resultingString("abc"))
    print(s.resultingString("adcb"))
    print(s.resultingString("zadb"))
