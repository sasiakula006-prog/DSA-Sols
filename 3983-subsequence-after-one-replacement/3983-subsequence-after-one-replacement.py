class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m,n = len(s),len(t)
        '''inf = float('inf')
        pre = [0]*(m+1)
        j = 0
        for i in range(m):
            while j<n and s[i] != t[j]:
                j+=1
            if j==n:
                for k in range(i+1,m+1):
                    pre[k] = inf
                break
            j+=1
            pre[i+1] = j
            
        if pre[m] != inf:
            return True
            
        suf = [-1]*(m+1)
        suf[m] = n
        j = n-1
        for i in range(m-1,-1,-1):
            while j>=0 and s[i] != t[j]:
                j-=1
            if j<0:
                break
            suf[i] = j
            j-=1

        for i in range(m):
            if pre[i] == inf:
                break
            if pre[i]<n and suf[i+1] >= pre[i]+1:
                return True
            if i == m-1 and pre[i]<n:
                return True
        return False'''
        i,j = 0,0
        for char in t:
            if char == s[j]:
                j+=1
            if char == s[i]:
                i+=1
                if i>j:
                    j=i
            elif i==j:
                j+=1
            if j==m:
                return True
        return False     