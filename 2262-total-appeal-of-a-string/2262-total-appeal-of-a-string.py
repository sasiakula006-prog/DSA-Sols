class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        char = defaultdict(int)            
        ans = [0]*n
        char[s[0]],ans[0] = 0,1
        for i in range(1,n):
            if s[i] in char:
                ans[i] += (i-char[s[i]])
            else:
                ans[i]+=(i+1)
            ans[i] += ans[i-1]
            char[s[i]] = i
        
        return sum(ans)