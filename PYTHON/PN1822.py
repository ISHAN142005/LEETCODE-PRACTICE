class Solution(object):
    def arraySign(self, nums):
        mult=1
        for num in nums:
            mult*=num
        if mult>0:
            return 1
        elif mult<0:
            return -1
        else:
            return 0
        