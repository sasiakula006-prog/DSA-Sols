class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        visible = [0]*n
        cnt = 0
        for i in range(n):
            if lights[i] or cnt:
                visible[i] =1
                cnt = max(cnt-1,lights[i])
        
        cnt = 0
        for i in range(n-1,-1,-1):
            if lights[i] or cnt:
                visible[i] =1
                cnt = max(cnt-1,lights[i])
            
        l,ans = 0,0
        for i in range(n):
            if not visible[i]:
                l +=1
                if (i<n-1 and visible[i+1]) or i==n-1:
                    ans += (l+2)//3
                    l = 0
        
        return ans
        