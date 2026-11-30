class Solution(object):
    def singleNumber(self, nums):
        result = []
        for num in nums:
            if nums.count(num) == 1:
                return num
        