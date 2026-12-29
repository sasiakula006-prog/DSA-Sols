class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        indeg = [0]*n

        for u,v in edges:
            indeg[v] |= 1<<u
        
        nodes = [((1<<v),indeg[v],score[v]) for v in range(n)]

        dp = [-1]*(1<<n)

        dp[0] = 0
        for s,p in enumerate(dp):
            if p==-1:
                continue
            pos  = s.bit_count() + 1
            for bit,pre,val in nodes:
                if bit&s or pre&s != pre:
                    continue
                a = p+pos*val
                nxt = bit|s
                if dp[nxt] <a:
                    dp[nxt] = a
            
        return dp[-1]
                