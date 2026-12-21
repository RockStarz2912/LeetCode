class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        i = 0
        while i < n // 2:
            z = s[:i+1]
            x = n // len(z)
            if x * z == s:
                return True
            i += 1
        return False