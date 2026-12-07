class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        prev = -3
        ans = 0
        cns = 1
        for (i,char) in enumerate(hamsters):
            if char == 'H':
                cns +=1
                if i-prev==2:
                    continue
                elif cns>2:
                    return -1
                else:
                    prev = i
                    ans+=1
            else:
                cns = 0
        if cns==2:
            return -1
        return ans