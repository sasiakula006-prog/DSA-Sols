class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        ans = []

        def dfs(u):
            while adj[u]:
                dfs(adj[u].pop())
            ans.append(u)

        indg = defaultdict(int)
        outdg = defaultdict(int)
        adj = defaultdict(list)

        for u,v in tickets:
            adj[u].append(v)
            indg[v] +=1
            outdg[u] +=1

        for u in adj.keys():
            adj[u].sort(reverse = True)
        
        dfs("JFK")

        return ans[::-1]