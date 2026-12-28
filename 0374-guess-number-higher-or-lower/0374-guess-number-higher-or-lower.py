# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    left = 0
    right = 2**31 - 1
    def guessNumber(self, n: int) -> int:
        g = guess(n)
        if g == 0:
            return n
        if g == -1:
            self.right = n
        elif g == 1:
            self.left = n
        n = self.left + (self.right - self.left) // 2
        return self.guessNumber(n)
