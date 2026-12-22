class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        j = 0  # next position for a non-zero
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1
        
        