class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        pref = 0
        s,n = sum(nums),len(nums) 
        diff = (s//n)+1
        ans = -1
        for i in range(n-1):
            pref += nums[i]
            p,a = (pref)//(i+1), (s-pref)//(n-i-1)
            if p-a ==0:
                return i
            if diff>abs(p-a):
                diff = abs(p-a)
                ans = i
        if diff>s//n:
            return n-1
        return ans