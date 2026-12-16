class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n==1:
            return 1
        left = [0]*n
        right = [0]*n
        for i in range(1,n):
            if nums[i-1]<=nums[i]:
                left[i] += left[i-1]+1
        
        for i in range(n-2,-1,-1):
            if nums[i+1]>=nums[i]:
                right[i] += right[i+1]+1
            
        ans = 1
        for i in range(1,n-1):
            ans = max(ans,left[i]+right[i]+1)
            if nums[i-1]>nums[i]:
                ans = max(ans,left[i-1]+2)
                if nums[i-1]<=nums[i+1]:
                    ans = max(ans,left[i-1]+3+right[i+1])
            if nums[i+1]<nums[i]:
                ans = max(ans,right[i+1]+2)
                if nums[i-1]<=nums[i+1]:
                    ans = max(ans,left[i-1]+3+right[i+1])
        
        if nums[0]<=nums[1]:
            ans = max(ans,right[0]+1)
        else:
            ans = max(ans,right[1]+2)
        if nums[-1]>=nums[-2]:
            ans = max(ans,left[-1]+1)
        else:
            ans = max(ans,left[-2]+2)
        return ans