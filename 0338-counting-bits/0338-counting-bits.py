class Solution:
    # 0 / 1 2 / 3 4 / 5 6 7 8 / 9 10 11 12 13 14 15 16 / 17 18 19
    # 0 / 1 1 / 2 1 / 2 2 3 1 / 2  2  3  2  3  3  4  1 /  2  2  3
    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n+1)
        i = 1
        while 2 ** i <= n:
            ans[2 ** i] = 1
            for j in range(2 ** (i-1)):
                ans[j + 2 ** (i-1)] = ans[j] + 1
            i += 1
        for j in range(2 ** (i-1)):
            if j + 2 ** (i-1) > n:
                break
            ans[j + 2 ** (i-1)] = ans[j] + 1
        return ans
        # j = 1
        # for i in range(1, n+1):
        #     if 
