class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:

        def f(g):
            m,n = len(grid),len(grid[0])
            dp = [[-1 for _ in range(n)] for _ in range(m)]
            ans = 0
            for j in range(n):
                if g[-1][j]:
                    dp[-1][j] = 0
                
            for i in range(m):
                if g[i][0]:
                    dp[i][0] = 0
                if g[i][-1]:
                    dp[i][-1] = 0
            
            for i in range(m-2,-1,-1):
                for j in range(1,n-1):
                    if g[i][j]:
                        dp[i][j] = min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])+1
                        ans += dp[i][j]
            return ans


        return f(grid)+f(grid[::-1])
        