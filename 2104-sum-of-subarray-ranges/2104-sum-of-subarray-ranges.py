class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        s = []
        res = [0 for _ in range(n)]

        for i in range(n):
            while s and nums[s[-1]]>nums[i]:
                s.pop()
            j = s[-1] if s else -1
            res[i] = (i-j)*nums[i] + res[j]
            s.append(i)
        
        st = []
        resl =  [0 for _ in range(n)]
        for i in range(n):
            while st and nums[st[-1]]<nums[i]:
                st.pop()
            j = st[-1] if st else -1
            resl[i] = (i-j)*nums[i] + resl[j]
            st.append(i)

        return sum(resl) - sum(res)
