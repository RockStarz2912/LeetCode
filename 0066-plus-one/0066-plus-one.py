class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n=int("".join(map(str, digits)))
        n=n+1
        digits=[]
        s=str(n)
        for d in s:
            number=int(d)
            digits.append(number)
        return digits


        