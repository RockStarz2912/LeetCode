class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res=""
        i=0
        j=0
        if len(word1)==len(word2):
            
            while i<len(word1) and j<len(word2):
                res+=word1[i]
                res+=word2[i]
                i+=1
                j+=1
        else:
            if len(word1)<len(word2):
                while i<len(word1) and j<len(word1):
                    res+=word1[i]
                    res+=word2[i]
                    i+=1
                    j+=1
                
                res+=word2[i:]
            else:
                while i<len(word2) and j<len(word2):
                    res+=word1[i]
                    res+=word2[i]
                    i+=1
                    j+=1
                
                res+=word1[i:]
        return res
