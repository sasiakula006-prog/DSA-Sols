class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        ans = []
        def dfs(p,u):
            while adj[u]:
                dfs(u,adj[u].pop())
            if p==-1:
                return
            ans.append((p,u))

        n = len(pairs)

        adj = defaultdict(list)
        indg = defaultdict(int)
        outdg = defaultdict(int)
        
        for u,v in pairs:
            adj[u].append(v)
            indg[v]+=1
            outdg[u]+=1
        
        st = -1
        for u in outdg:
            if outdg[u]-indg[u]==1:
                st = u
                break
        if st==-1:
            dfs(-1,pairs[0][0])
        else:
            dfs(-1,u)
        return ans[::-1]