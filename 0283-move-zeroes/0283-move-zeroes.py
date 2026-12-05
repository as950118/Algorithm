class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        m = n
        idx = 0
        while idx < m:
            if nums[idx] == 0:
                for i in range(idx, n-1):
                    nums[i] = nums[i+1]
                nums[-1] = 0
                m = m - 1
            else:
                idx = idx + 1
        