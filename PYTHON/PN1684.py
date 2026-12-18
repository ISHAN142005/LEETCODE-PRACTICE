class Solution(object):
    def countConsistentStrings(self, allowed, words):
        allow=set(allowed)
        result=len(words)
        for w in words:
            for c in w:
                if c not in allow:
                    result-=1
                    break
        return result
