class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        count = 1
        idx = 0
        while idx < n:
            if nums[idx] == 0:
                for i in range(idx, n-1):
                    nums[i] = nums[i+1]
                nums[-count] = 0
                n = n - 1
                count = count + 1
            else:
                idx = idx + 1
        