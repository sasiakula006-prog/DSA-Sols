class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d = defaultdict(set)
        for o,n in mappings:
            d[o].add(n)
        m,n = len(s),len(sub)

        for i in range(m-n+1):
            cnt = 0
            for j in range(n):
                if s[i+j]==sub[j] or s[i+j] in d[sub[j]]:
                    cnt +=1
                else:
                    break
            if cnt == n:
                return True
        return False