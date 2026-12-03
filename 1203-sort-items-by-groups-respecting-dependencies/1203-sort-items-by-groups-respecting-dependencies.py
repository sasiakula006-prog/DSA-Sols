class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        q = deque()
        d = defaultdict(list)
        indeg = [0]*n

        under = [[] for _ in range(n)]
    
        ing = {}
        ug = defaultdict(set)

        for i in range(n):
            if group[i] !=-1:
                d[group[i]].append(i)
            else:
                group[i] = i+m
                d[i+m].append(i)
            if group[i] not in ing:
                ing[group[i]] = 0

        for i in range(n):
            for u in beforeItems[i]:
                if group[u] == group[i]:
                    under[u].append(i)
                    indeg[i] +=1
                elif group[i] not in ug[group[u]]: 
                    ug[group[u]].add(group[i])
                    ing[group[i]]+=1


        for g,l in d.items():
            for u in l:
                if indeg[u] ==0:
                    q.append(u)
            a = []
            while q:
                u = q.popleft()
                a.append(u)
                for v in under[u]:
                    indeg[v] -=1
                    if indeg[v] == 0:
                        q.append(v)
            if len(l) != len(a):
                return []
            d[g] = a

        for v in ing.keys():
            if ing[v] == 0:
                q.append(v)
        
        ans = []
        while q:
            u = q.popleft()
            for val in d[u]:
                ans.append(val)
            for v in ug[u]:
                ing[v] -=1
                if ing[v] == 0:
                    q.append(v)


        if len(ans) != n:
            return []
        return ans