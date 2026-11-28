class Solution(object):
    def searchInsert(self, nums, target):
        k = 0

        for num in nums:
            if num < target :
                k += 1
            else:
                break
        return k 