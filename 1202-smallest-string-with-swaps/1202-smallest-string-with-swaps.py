class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = [i for i in range(len(s))]
        size = [1 for _ in range(len(s))]

        def find(u):
            if parent[u] == u:
                return u
            parent[u] = find(parent[u])
            return parent[u]

        def union(u,v):
            pu,pv = find(u),find(v)
            if pu == pv:
                return
            elif size[pu]>size[pv]:
                parent[pu] = parent[pv]
            else:
                parent[pv] = parent[pu]
        
        for u,v in pairs:
            union(u,v)
        
        d = defaultdict(list)

        for u in range(len(s)):
            pu = find(u)
            d[pu].append(u)
        
        ans = ["a"]*len(s)
        for _,l in d.items():
            l0 = l[:]
            l0.sort(key = lambda x: ord(s[x]))
            l.sort()
            for i in range(len(l)):
                ans[l[i]] = s[l0[i]]
        
        return "".join(ans)