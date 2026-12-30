class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = defaultdict(int)
        for char in arr:
            d[char] +=1
        
        cnt =0
        for char in d.keys():
            if d[char]==1:
                cnt+=1
            if cnt==k:
               return char
        return ""