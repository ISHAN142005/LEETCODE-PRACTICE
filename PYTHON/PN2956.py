class Solution(object):
    def findIntersectionValues(self, nums1, nums2):
        s1=set(nums1)
        s2=set(nums2)
        c1=0
        c2=0
        for n in nums1:
            if n in s2:
                c1+=1
        for n in nums2:
            if n in s1:
                c2+=1
        return [c1,c2]
