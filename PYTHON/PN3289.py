class Solution(object):
    def getSneakyNumbers(self, nums):
        seen=set()
        sneaky=[]
        for num in nums:
            if num in seen:
                sneaky.append(num)
            else:
                seen.add(num)
        return sneaky