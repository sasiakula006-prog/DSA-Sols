class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        cnt = defaultdict(int)
        maxi = 0
        ans = -1
        for u,v in edges:
            cnt[u] +=1
            cnt[v] +=1
            if cnt[u] > maxi:
                maxi = cnt[u]
                ans = u
            if cnt[v] > maxi:
                maxi = cnt[v]
                ans = v
        
        return ans

        
        