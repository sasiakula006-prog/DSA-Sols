class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1,max2 = 0,0
        
        for val in nums:
            if abs(val)>max1:
                max2 = max1
                max1 = abs(val)
            elif abs(val)>max2:
                max2 = abs(val)

        return (10**5)*max1*max2