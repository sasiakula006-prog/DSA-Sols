class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        ans = []

        def dfs(u):
            while adj[u]:
                dfs(adj[u].pop())
            ans.append(u)

        adj = defaultdict(list)

        for u,v in tickets:
            adj[u].append(v)

        for u in adj.keys():
            adj[u].sort(reverse = True)
        
        dfs("JFK")

        return ans[::-1]