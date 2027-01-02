class Solution:
    def secondHighest(self, s: str) -> int:
        max1,max2=-1,-1
        for val in s:
            if val.isdigit():
                num = int(val)
                if num>max1:
                    max2 = max1
                    max1 = num
                elif num!=max1 and num>max2:
                    max2=num
        
        return max2
            