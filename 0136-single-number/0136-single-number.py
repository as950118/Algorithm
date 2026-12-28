class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        dic = {}
        for num in nums:
            if num in dic:
                dic[num] += 1
            else:
                dic[num] = 1
        for k,v in dic.items():
            if v == 1:
                return k