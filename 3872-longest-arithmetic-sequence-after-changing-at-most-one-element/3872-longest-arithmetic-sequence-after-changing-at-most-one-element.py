class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left,right = [1]*n,[1]*n  
        ld,rd = [float('inf')]*n,[float('inf')]*n
        
        for i in range(1,n):
            ld[i] = nums[i]-nums[i-1]
            if ld[i]==ld[i-1]:
                left[i]+=max(left[i-1],2)
        
        for i in range(n-2,-1,-1):
            rd[i] = nums[i+1]-nums[i]
            if rd[i]==rd[i+1]:
                right[i] += max(right[i+1],2)
        
        ans = 0
        for i in range(1,n-1):
            if ld[i]==rd[i]:
                ans = max(ans,max(left[i],2)+max(right[i],2)-1)
            else:
                ans = max(ans,left[i],right[i],left[i-1]+1,right[i+1]+1)
                if (nums[i+1]-nums[i-1])%2 == 0:
                    a =(nums[i+1]-nums[i-1])//2
                    if (ld[i-1] == rd[i+1] and a == ld[i-1]):
                        ans = max(ans,max(left[i-1],2)+max(right[i+1],2)+1)
                    if a == ld[i-1]:
                        ans = max(ans,max(left[i-1],2)+2)
                    if a == rd[i+1]:
                        ans = max(ans,max(right[i+1],2)+2)

        ans = max(ans,right[1]+1,left[-2]+1,3)
        
        return ans
