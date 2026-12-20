class Solution(object):
    def findMaxK(self, nums):
        n_set=set(nums)
        result=-1
        for n in n_set:
            if n>0 and -n in n_set:
                result=max(result,n)
        return result