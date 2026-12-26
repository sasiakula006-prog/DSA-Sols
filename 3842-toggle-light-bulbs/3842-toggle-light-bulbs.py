class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = []
        d = defaultdict(int)
        for v in bulbs:
            d[v]+=1
            d[v]%=2
        
        for v in d.keys():
            if d[v]:
                ans.append(v)
            
        return sorted(ans)