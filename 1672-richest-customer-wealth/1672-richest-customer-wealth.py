class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        x=0
        add=[]
        for i in accounts:
            for j in i:
                x=x+j
            add.append(x)
            x=0
        return max(add)     


        