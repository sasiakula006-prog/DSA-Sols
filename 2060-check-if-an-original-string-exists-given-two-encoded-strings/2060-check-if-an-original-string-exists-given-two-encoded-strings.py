class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m,n = len(s1),len(s2)
        dp = {}

        def f(i,j,w,r):
            if i==m and j==n:
                return r==0
            if i==m and (w==1 or r==0):
                return False 
            if j==n and (w==0 or r==0):
                return False
                
            st = (i,j,w,r)
            if st in dp: 
                return dp[st]
            
            if w==0:
                if s2[j].isalpha():
                    if r==0 and s1[i].isalpha():
                        dp[st] = f(i+1,j+1,0,0) if s1[i]==s2[j] else False
                        return dp[st]
                    else:
                        dp[st] = f(i,j+1,0,r-1) if r else f(i,j+1,1,1)
                        return dp[st]
                else:
                    x,k = 0,j
                    while k<n and s2[k].isdigit():
                        x = 10*x + int(s2[k])
                        if (r>=x and f(i,k+1,0,r-x)) or (r<x and f(i,k+1,1,x-r)):
                            dp[st] = True
                            return True
                        k+=1
                    dp[st] = False
                    return False
            else:
                if s1[i].isalpha():
                    if r==0 and s2[j].isalpha():
                        dp[st] = f(i+1,j+1,1,0) if s1[i]==s2[j] else False
                        return dp[st]
                    else:
                        dp[st] = f(i+1,j,1,r-1) if r else f(i+1,j,0,1)
                        return dp[st]
                else:
                    x,k = 0,i
                    while k<m and s1[k].isdigit():
                        x = 10*x + int(s1[k])
                        if (r>=x and f(k+1,j,1,r-x)) or (r<x and f(k+1,j,0,x-r)):
                            dp[st] = True
                            return True
                        k+=1
                    dp[st] = False
                    return False 
            
        
        return f(0,0,0,0)