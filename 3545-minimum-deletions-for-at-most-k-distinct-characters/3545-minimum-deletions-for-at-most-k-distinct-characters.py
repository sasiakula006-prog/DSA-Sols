class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = defaultdict(int)

        for char in s:
            d[char] += 1

        if k>len(d.keys()):
            return 0

        for _ in range(k):
            a = max(d,key = d.get)
            del d[a]
        
        return sum(d[val] for val in d.keys())
