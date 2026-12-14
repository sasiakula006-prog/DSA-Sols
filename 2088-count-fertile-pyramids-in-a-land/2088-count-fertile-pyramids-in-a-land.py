class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:

        def f(g):
            m,n = len(g),len(g[0])
            odp = [g[-1][j]-1 for j in range(n)]
            ans = 0
            
            for i in range(m-2,-1,-1):
                ndp = [-1]*n
                ndp[0],ndp[-1] = g[i][0]-1,g[i][-1]-1
                for j in range(1,n-1):
                    if g[i][j]:
                        ndp[j] = min(odp[j-1],odp[j],odp[j+1])+1
                        ans += ndp[j]
                odp = ndp
            return ans


        return f(grid)+f(grid[::-1])
        