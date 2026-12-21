class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
     if len(s)==len(t):   
        for i in t:
            if s.count(i)==t.count(i):
                flag=True
            else:
                return False
        return flag
     else:
        return False

        