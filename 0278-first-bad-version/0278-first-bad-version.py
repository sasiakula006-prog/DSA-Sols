# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo,hi,ans = 1,n,n

        while lo<=hi:
            m = (lo+hi)//2
            if isBadVersion(m):
                ans = m
                hi = m-1
            else:
                lo = m+1
        
        return ans