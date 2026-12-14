class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:

        def f(g):
            m,n = len(g),len(g[0])
            dp = [[g[i][j]-1 for j in range(n)] for i in range(m)]
            ans = 0
            
            for i in range(m-2,-1,-1):
                for j in range(1,n-1):
                    if g[i][j]:
                        dp[i][j] = min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])+1
                        ans += dp[i][j]
            return ans


        return f(grid)+f(grid[::-1])
        