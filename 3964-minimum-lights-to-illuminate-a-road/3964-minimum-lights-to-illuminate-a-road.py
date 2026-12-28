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
            
        cnt,ans = 0,0
        for i in range(n):
            if not visible[i]:
                cnt +=1
                if (i<n-1 and visible[i+1]) or i==n-1:
                    ans += (cnt+2)//3
                    cnt = 0
        
        return ans
        