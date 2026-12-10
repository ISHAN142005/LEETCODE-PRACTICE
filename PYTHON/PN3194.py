class Solution(object):
    def minimumAverage(self, nums):
        nums.sort()
        right=len(nums)-1
        left=0
        m_avg=float('inf')
        while left<right:
            avg=(nums[left]+nums[right])/2.0
            m_avg=min(m_avg,avg)
            left+=1
            right-=1
        return m_avg
        