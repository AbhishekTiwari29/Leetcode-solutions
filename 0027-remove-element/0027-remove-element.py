class Solution(object):
    def removeElement(self, nums, val):
        k = 0

        for num in nums:
            if val != num:
                nums[k] = num
                k += 1
        return k