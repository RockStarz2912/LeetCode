class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
       i=0
       res=""
       if s=="":
        res=t
       
       while i<len(t):
        if s.count(t[i])!=t.count(t[i]):
                res=t[i]
        i+=1
       return res