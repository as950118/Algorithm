class Solution:
    # 0 / 1 2 / 3 4 / 5 6 7 8 / 9 10 11 12 13 14 15 16 / 17 18 19
    # 0 / 1 1 / 2 1 / 2 2 3 1 / 2  2  3  2  3  3  4  1 /  2  2  3
    def countBits(self, n: int) -> list[int]:
        def bit_move(i: int):
            return 1 << i
        ans = [0] * (n+1)
        offset = 1
        for i in range(1, n+1):
            if i == bit_move(offset):
                offset += 1
            ans[i] = ans[i-bit_move(offset-1)] + 1
        return ans
