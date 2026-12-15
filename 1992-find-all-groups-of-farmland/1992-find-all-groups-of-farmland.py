class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ans = []
        m,n = len(land),len(land[0])  
        vis = set()

        def dfs(i,j,r,c):
            if (i,j) in vis:
                return
            vis.add((i,j))
            if (i+1<m and land[i+1][j]) or (j+1<n and land[i][j+1]):
                if i+1<m and land[i+1][j]:
                    dfs(i+1,j,r,c)
                if j+1<n and land[i][j+1]:
                    dfs(i,j+1,r,c)
            else:
                ans.append([r,c,i,j])
        
        for i in range(m):
            for j in range(n):
                if land[i][j] and (i,j) not in vis:
                    dfs(i,j,i,j)

        return ans

