class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pren,prec = [0]*(1+n),[0]*(1+n)
        for i in range(n):
            pren[i+1] = pren[i] + nums[i]
            prec[i+1] = prec[i] + cost[i]
        
        odp = [-1 for _ in range(n)]
        for j in range(n):
            odp[j] = pren[n]*(prec[n]-prec[j])+k*(prec[n]-prec[j])

        for i in range(n-2,-1,-1):
            ndp = [-1 for _ in range(n)]
            for j in range(i+1):
                ndp[j] = min(odp[j],pren[i+1]*(prec[i+1]-prec[j])+k*(prec[-1]-prec[j])+odp[i+1])
            odp = ndp
        return odp[0]
             
            