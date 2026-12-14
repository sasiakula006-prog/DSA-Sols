class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid),len(grid[0])

        dp_p = [[-1 for _ in range(n)] for _ in range(m)]
        dp_h = [[-1 for _ in range(n)] for _ in range(m)]

        def fp(i,j):
            if not(0<=i<m and 0<=j<n) or grid[i][j] !=1:
                return -1
            if dp_p[i][j] != -1:
                return dp_p[i][j]
            
            dp_p[i][j] = min(fp(i+1,j),fp(i+1,j+1),fp(i+1,j-1))+1
            return dp_p[i][j]

        def fh(i,j):
            if not(0<=i<m and 0<=j<n) or grid[i][j] !=1:
                return -1
            if dp_h[i][j] != -1:
                return dp_h[i][j]
            
            dp_h[i][j] = min(fh(i-1,j),fh(i-1,j+1),fh(i-1,j-1))+1
            return dp_h[i][j]
        
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    ans += (fp(i,j)+fh(i,j))

        return ans
        