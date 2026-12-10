class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        d = {s:i for i,s in enumerate(nums)}

        for u,v in operations:
            nums[d[u]] = v
            d[v] = d[u]

        return nums
        