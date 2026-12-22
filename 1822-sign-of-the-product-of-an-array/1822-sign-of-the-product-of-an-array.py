class Solution:
    def arraySign(self, nums: list[int]) -> int:
        add=1
        for i in nums:
            add=add*i
        if add>0:
            return 1
        elif add<0:
            return -1
        else:
            return 0
        