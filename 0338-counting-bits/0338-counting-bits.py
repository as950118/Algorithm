class Solution:
    # 0 / 1 2 / 3 4 / 5 6 7 8 / 9 10 11 12 13 14 15 16 / 17 18 19
    # 0 / 1 1 / 2 1 / 2 2 3 1 / 2  2  3  2  3  3  4  1 /  2  2  3
    def countBits(self, n: int) -> list[int]:
        def bit_move(i: int):
            return 1 << i
        ans = [0] * (n+1)
        i = 1
        while bit_move(i) <= n:
            ans[bit_move(i)] = 1
            for j in range(bit_move(i-1)):
                ans[j + bit_move(i-1)] = ans[j] + 1
            i += 1
        for j in range(bit_move(i-1)):
            if j + bit_move(i-1) > n:
                break
            ans[j + bit_move(i-1)] = ans[j] + 1
        return ans
        # j = 1
        # for i in range(1, n+1):
        #     if 
