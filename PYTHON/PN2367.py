class Solution(object):
    def arithmeticTriplets(self, nums, diff):
        n_set=set(nums)
        count=0
        for num in nums:
            if num+diff in n_set and num+2*diff in n_set:
                count+=1
        return count 
        