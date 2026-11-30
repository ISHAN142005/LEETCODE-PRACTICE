class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        cc=0
        maxc=0
        for i in nums:
            if i==1:
                cc+=1
                if cc>maxc:
                    maxc+=1
            else:
                cc=0
        return maxc
     
        