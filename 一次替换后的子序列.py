class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        s_length: int = len(s)
        t_length: int = len(t)
        if s_length > t_length:
            return False
        pre: list[int] = [t_length] * s_length
        suf: list[int] = [-1] * s_length

        si, ti = 0, 0
        while si < s_length and ti < t_length:
            if s[si] == t[ti]:
                pre[si] = ti
                si += 1
            ti += 1

        if pre[s_length-1] < t_length:
            return True

        si, ti = s_length-1, t_length-1
        while si >= 0 and ti >= 0:
            if s[si] == t[ti]:
                suf[si] = ti
                si -= 1
            ti -= 1

        for i in range(s_length):
            left_end: int = -1 if i == 0 else pre[i - 1]
            right_start: int = t_length if i == s_length-1 else suf[i + 1]
            if right_start - left_end >= 2:
                return True
        return False

