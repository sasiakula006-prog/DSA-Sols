class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        d = {nums[i]:i for i in range(n)}

        for u,v in operations:
            nums[d[u]] = v
            d[v] = d[u]
            
        return nums
        