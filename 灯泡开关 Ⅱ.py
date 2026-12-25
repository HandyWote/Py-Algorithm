class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        mask = (1 << min(6, n)) - 1
        flips = (0b111111 & mask, 0b101010 & mask, 0b010101 & mask, 0b001001 & mask)

        st: set[int] = set()
        for i in range(1 << len(flips)):
            k: int = i.bit_count()
            if k <= presses and (presses - k) % 2 == 0:
                state: int = 0
                for j, flip in enumerate(flips):
                    if i >> j & 1:
                        state ^= flip
                st.add(state)

        return len(st)

# class Solution:
#     def flipLights(self, n: int, presses: int):
#         if presses == 0:
#             return 1
#         if n == 1:
#             return 2
#         elif n == 2:
#             return 3 if presses == 1 else 4
#         return 4 if presses == 1 else 7 if presses == 2 else 8