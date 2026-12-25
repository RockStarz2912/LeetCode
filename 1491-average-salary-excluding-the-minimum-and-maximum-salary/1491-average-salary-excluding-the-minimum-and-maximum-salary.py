class Solution:
    def average(self, salary: list[int]) -> float:
        res=[]
        small=min(salary)
        big=max(salary)
        for i in salary:
            if i!=small and i!=big:
                res.append(i)
        return sum(res)/len(res)
        