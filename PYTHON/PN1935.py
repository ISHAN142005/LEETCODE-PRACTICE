class Solution(object):
    def canBeTypedWords(self, text, brokenLetters):
        b=set(brokenLetters)
        words=text.split()
        count=len(words)
        for word in words:
            for ch in word:
                if ch in b:
                    count-=1
                    break
        return count