class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        n_jewel=set(jewels)
        count=0
        for s in stones:
            if s in n_jewel:
                count+=1
        return count
        
        