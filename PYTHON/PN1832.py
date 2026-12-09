class Solution(object):
    def checkIfPangram(self, sentence):
        alp="abcdefghijklmnopqrstuvwxyz"
        for i in alp:
            if i not in sentence:
                return False
        return True 
            
       
        