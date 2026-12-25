class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        count5=0
        count10=0
        for i in bills:
            if i==5:
                count5+=1
            elif i==10:
                if count5>0:
                    count5-=1
                    count10+=1
                else:
                    return False
            elif i==20:
                
                if count10>=1 and count5>=1:
                    count10-=1
                    count5-=1
                    continue
                elif count5>=3:
                    count5-=3
                    continue
                else:
                    return False
        return True
                
        