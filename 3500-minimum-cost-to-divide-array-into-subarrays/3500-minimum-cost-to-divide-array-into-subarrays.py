class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pren,prec = [0]*(1+n),[0]*(1+n)
        for i in range(n):
            pren[i+1] = pren[i] + nums[i]
            prec[i+1] = prec[i] + cost[i]
        
        dp = [[-1 for _ in range(n)] for _ in range(n)]

        '''def f(i,j):
            if i==n-1:
                return pren[n]*(prec[n]-prec[j])+k*(prec[n]-prec[j])
            
            if dp[i][j] != -1:
                return dp[i][j]
            dp[i][j] = min(f(i+1,j),pren[i+1]*(prec[i+1]-prec[j])+k*(prec[-1]-prec[j])+f(i+1,i+1))
            return dp[i][j]'''
        
        for j in range(n):
            dp[-1][j] = pren[n]*(prec[n]-prec[j])+k*(prec[n]-prec[j])

        for i in range(n-2,-1,-1):
            for j in range(i+1):
                dp[i][j] = min(dp[i+1][j],pren[i+1]*(prec[i+1]-prec[j])+k*(prec[-1]-prec[j])+dp[i+1][i+1])
        return dp[0][0]
             
            